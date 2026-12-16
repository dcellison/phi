#!/usr/bin/env python3
"""Full-sentence surface-syntax parser for Phi.

This module is deliberately independent of ``validate_examples.py``. The
older validator owns lexical integrity, glosses, citations, and generated
artifacts. This parser owns complete utterance structure: sentence framing,
dependent and complement frames, modifier-first order, predicate shape, and
the three particle slots.

Phi permits verbs to serve as event nouns and adjectives to serve as quality
nouns without changing their lexicon entries. The parser therefore accepts a
sentence when at least one canonical surface parse exists. It does not infer
speaker intent or semantic valency.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace
import json
from pathlib import Path
import re
from typing import Iterable, Iterator, Sequence

import name_forms
import phi_foreign


PROJECT_ROOT = Path(__file__).resolve().parent.parent
VOCABULARY_ROOT = PROJECT_ROOT / "vocabulary"

TOKEN_RE = re.compile(r"[A-Za-z]+|\.")
VALID_TEXT_RE = re.compile(r"[a-z]+(?: [a-z]+)*\.(?: [a-z]+(?: [a-z]+)*\.)*")

CONTENT_POS = frozenset({"noun", "verb", "adjective", "numeral"})
NOMINAL_POS = frozenset(
    {"noun", "verb", "adjective", "pronoun", "interrogative"}
)

COMPLEMENT_PAIRS = {"tha": "tho", "phe": "pho", "sha": "sho", "she": "sho"}
COMPLEMENT_CLOSERS = frozenset(COMPLEMENT_PAIRS.values())
# Both quotation openers: sha for Phi words, she for words that are not Phi.
QUOTE_OPENERS = frozenset({"sha", "she"})
QUOTE_MATRIX_VERBS = frozenset({"haolu", "shemui", "thilou", "hea", "manushi"})

SLOT0_SINGLE = frozenset({"re", "no", "su"})
SLOT0_WORDS = frozenset({"pi", "re", "no", "su", "lu", "he"})
DISCOURSE_MARKERS = frozenset(
    {"phisu", "shekoi", "shelao", "sheno", "shorela", "thelao", "whekai"}
)

COORDINATORS = frozenset({"nela", "thona", "sola"})
ADVERBIAL_RELATORS = frozenset({"lao", "pheo", "phoe", "shai", "lila", "whau"})
CLAUSE_ONLY_RELATORS = frozenset({"lila", "whau"})
# The modal adjectives take their action under `lila` before `nai` (canon,
# *The modal adjectives take their action under `lila`*).
MODAL_ADJECTIVES = frozenset({"ralu", "naseme", "tiale"})
TEMPORAL_NP_RELATORS = frozenset({"pheo", "phoe"})
NOMINAL_RELATORS = frozenset({"lao", "shai"})
# A preposition that may also stand over a clause. The clause comes first,
# as a relator's does, and ends at its own verb.
CLAUSAL_PREPOSITIONS = frozenset({"tei"})
# Faults of a clause that is whole in structure and that canon bars: a
# particle out of its order or place, a barred pairing, a malformed count.
# Words that fail only in these ways are a clause, and are not read again
# as the noun of its event.
CANON_BAR_CODES = frozenset(
    {
        "PHS055",
        "PHS056",
        "PHS100",
        "PHS101",
        "PHS116",
        "PHS117",
        "PHS122",
        "PHS126",
        "PHS133",
        "PHS134",
        "PHS135",
        "PHS136",
        "PHS138",
        "PHS139",
        "PHS140",
    }
)

# The verb opener stands where a tense particle would and claims no time.
VERB_OPENER = "te"

SLOT2_OUTER = frozenset({"me", "li"})
SLOT2_DEIXIS = frozenset({"ha", "ra"})
SLOT2_QUANTITY = frozenset({"lo"})
SLOT2_FOCUS = frozenset({"ko"})
SLOT2_DEGREE = frozenset({"ru", "la", "pe", "mi", "mo"})
SLOT2_NAME = frozenset({"ne", "sa", "ni", "le"})
# The optional object particle opens the direct object phrase and stands at
# its outermost edge, before me or li and before any possessor.
SLOT2_OBJECT = frozenset({"na"})
# The optional subject particle opens the subject phrase, which is the first
# phrase of its clause, and stands at the same outer edge.
SLOT2_SUBJECT = frozenset({"si"})
SLOT2_WORDS = (
    SLOT2_OBJECT
    | SLOT2_SUBJECT
    | SLOT2_OUTER
    | SLOT2_DEIXIS
    | SLOT2_QUANTITY
    | SLOT2_FOCUS
    | SLOT2_DEGREE
    | SLOT2_NAME
    | {"nu"}
)
SLOT2_RANK = {
    **{word: -1 for word in SLOT2_OBJECT},
    **{word: -1 for word in SLOT2_SUBJECT},
    **{word: 0 for word in SLOT2_OUTER},
    **{word: 1 for word in SLOT2_DEIXIS},
    "lo": 2,
    "nu": 2,
    "ko": 3,
    **{word: 4 for word in SLOT2_DEGREE},
}

NUMERAL_DIGITS = frozenset({"mu", "ta", "ri"})
NUMERAL_COEFFICIENTS = frozenset({"ta", "ri"})
NUMERAL_SCALES = {"rei": 4, "lau": 3, "phoi": 2, "shao": 1}

PREDICATIVE_VERBS = frozenset({"nai", "kelu"})

SUBJECT_PRONOUNS = frozenset({"mia", "thia", "shia", "hia"})
ADVISORY_MANNER = "PHL001"
# Registered phrases of a quality noun and its verb, where the first word is
# the object and a Slot 1 stack stands between them.
FIXED_OBJECT_PHRASES = frozenset({("kerui", "loa")})
ADVISORY_ADJUNCT_ORDER = "PHL002"
ADVISORY_QUOTE_PERIOD = "PHL003"
ADVISORY_FRONTED_ADJUNCT = "PHL004"
ADVISORY_PAST_CONDITION = "PHL005"
ADVISORY_INTRANSITIVE_OBJECT = "PHL006"
ADVISORY_REPEATED_WORD = "PHL007"
ADVISORY_DESCRIBER_BEFORE_CLAUSE = "PHL008"
ADVISORY_JOINED_DESCRIBERS = "PHL009"
DEGREE_WORDS = frozenset({"ru", "la", "mi", "mo", "ko"})


@dataclass(frozen=True)
class Token:
    text: str
    index: int
    char_start: int
    char_end: int


@dataclass(frozen=True)
class Diagnostic:
    code: str
    message: str
    token_index: int = 0
    end_token_index: int | None = None

    def render(self, tokens: Sequence[Token]) -> str:
        if not tokens:
            return f"{self.code}: {self.message}"
        index = min(max(self.token_index, 0), len(tokens) - 1)
        token = tokens[index]
        return f"{self.code} at word {token.index + 1} ('{token.text}'): {self.message}"


@dataclass
class SyntaxNode:
    kind: str
    start: int
    end: int
    children: list["SyntaxNode"] = field(default_factory=list)
    value: str | None = None


@dataclass
class ParseResult:
    text: str
    tokens: list[Token]
    tree: SyntaxNode | None
    diagnostics: list[Diagnostic]
    advisories: list[Diagnostic] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.diagnostics


@dataclass(frozen=True)
class ClauseFlags:
    """What a clause inherits from the sentence it stands in.

    A Slot 0 word frames the whole sentence, so the halves of a coordination
    and a main clause after fronted material keep it. A clause after a
    coordinator may share the subject of the clause before it."""

    direct_question: bool = False
    command: bool = False
    wish: bool = False
    shared_subject: bool = False


NO_FLAGS = ClauseFlags()


@dataclass(frozen=True)
class Lexeme:
    word: str
    pos: str
    gloss: str
    slot: int | None = None
    slot1_rank: str | None = None
    temporal: bool = False
    # Whether the entry also has a community sense: a person or a social thing.
    social: bool = False
    # What a verb takes: intransitive, transitive, both, or complement.
    valency: str | None = None
    # A noun whose own examples make it the object of phaelo and never the
    # complement of nai: a feeling or sensation that is felt, not been.
    felt: bool = False


class Lexicon:
    """The syntactic view of the canonical JSON lexicon."""

    def __init__(self, entries: Iterable[Lexeme]):
        self.entries = {entry.word: entry for entry in entries}
        self.words = frozenset(self.entries)
        self.content_words = frozenset(
            word for word, entry in self.entries.items() if entry.pos in CONTENT_POS
        )
        self.by_pos: dict[str, frozenset[str]] = {}
        for pos in {entry.pos for entry in self.entries.values()}:
            self.by_pos[pos] = frozenset(
                word for word, entry in self.entries.items() if entry.pos == pos
            )
        self.slot1_rank = {
            word: entry.slot1_rank
            for word, entry in self.entries.items()
            if entry.slot == 1 and entry.slot1_rank
        }
        self.slot1_words = frozenset(self.slot1_rank)
        self.prepositions = self.by_pos.get("preposition", frozenset())
        self.quantifiers = self.by_pos.get("quantifier", frozenset())
        self.classifiers = self.by_pos.get("classifier", frozenset())
        self.interjections = self.by_pos.get("interjection", frozenset())
        self.interrogatives = self.by_pos.get("interrogative", frozenset())
        self.pronouns = self.by_pos.get("pronoun", frozenset())
        self.temporal_nouns = frozenset(
            word
            for word, entry in self.entries.items()
            if entry.pos == "noun" and entry.temporal
        )
        # Time nouns that name a time and not a person or a social thing:
        # dusk and year, and not child or elder, whose entries also carry a
        # temporal sense for the stage of life.
        self.calendar_nouns = frozenset(
            word for word in self.temporal_nouns if not self.entries[word].social
        )
        self.felt_nouns = frozenset(
            word for word, entry in self.entries.items() if entry.felt
        )

    @classmethod
    def load(cls, root: Path = VOCABULARY_ROOT) -> "Lexicon":
        entries = []
        for path in sorted(root.rglob("*.json")):
            if path.name == "schema.json":
                continue
            data = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(data, dict) or "word" not in data:
                continue
            entries.append(
                Lexeme(
                    word=data["word"],
                    pos=data.get("pos", ""),
                    gloss=data.get("gloss", ""),
                    slot=data.get("slot"),
                    slot1_rank=data.get("slot1_rank"),
                    temporal="temporal" in data.get("semantic_domains", {}),
                    social="community" in data.get("semantic_domains", {}),
                    valency=data.get("valency"),
                    felt=cls._felt_noun(data),
                )
            )
        return cls(entries)

    @staticmethod
    def _felt_noun(data: dict) -> bool:
        """Whether a noun's own examples have it felt with phaelo and never
        predicated with nai (canon, States are worn, sensations are felt)."""
        if data.get("pos") != "noun" or "nature" in data.get("semantic_domains", {}):
            return False
        word = data.get("word", "")
        stack = r"(?: (?:to|so|te|ki|hu|pa|tu|ro|se|ka|hi|ho|ti|ke|po|ku|ma))*"
        felt = been = False
        for example in data.get("examples") or []:
            phi = example.get("phi", "") if isinstance(example, dict) else ""
            if re.search(rf"\b{re.escape(word)}{stack} phaelo\.", phi):
                felt = True
            if re.search(rf"\b{re.escape(word)}{stack} nai\.", phi):
                been = True
        return felt and not been

    def pos(self, word: str) -> str | None:
        entry = self.entries.get(word)
        return entry.pos if entry else None

    def valency(self, word: str) -> str | None:
        entry = self.entries.get(word)
        return entry.valency if entry else None

    def is_nominal(self, word: str) -> bool:
        pos = self.pos(word)
        return pos in NOMINAL_POS

    def name_errors(self, word: str) -> list[str]:
        if word in self.words:
            if word not in self.content_words:
                return ["a current function or interjection form cannot be a name atom"]
            return []
        return name_forms.form_errors(word)


class PhiParser:
    """Parse and validate complete Phi utterance sequences."""

    def __init__(self, lexicon: Lexicon | None = None, *, bare_possessors: bool = False):
        self.bare_possessors = bare_possessors
        self.lexicon = lexicon or Lexicon.load()
        rank_names = ("tense", "aspect", "voice", "evidentiality", "modality", "negation")
        self.rank_order = {rank: index for index, rank in enumerate(rank_names)}
        self.tokens: list[Token] = []
        self.frame_close: dict[int, int] = {}
        self.frame_open: dict[int, int] = {}
        self.name_atoms: set[int] = set()
        self.diagnostics: list[Diagnostic] = []

    def parse(self, text: str, *, allow_fragments: bool = False) -> ParseResult:
        # The quoted words of a she ... sho frame are not Phi and are not
        # read; the frame stays in the sentence as the bare pair she sho.
        original = text
        text, self.foreign_payloads = phi_foreign.strip_payloads(text)
        self.tokens = self._tokenize(text)
        self.frame_close = {}
        self.frame_open = {}
        self.name_atoms = set()
        self.diagnostics = []

        self._validate_surface(text)
        self._validate_words()
        if phi_foreign.has_empty_frame(original):
            self._error("PHS086", "she ... sho holds at least one quoted word")
        self._pair_complement_frames()
        tree = None
        if not self.diagnostics:
            tree = self._parse_sequence(0, len(self.tokens), allow_fragments)
        diagnostics = self._deduplicate(self.diagnostics)
        advisories = (
            self._collect_advisories(tree) if tree is not None and not diagnostics else []
        )
        return ParseResult(original, self.tokens, tree, diagnostics, advisories)

    def _tokenize(self, text: str) -> list[Token]:
        return [
            Token(match.group(0), index, match.start(), match.end())
            for index, match in enumerate(TOKEN_RE.finditer(text))
        ]

    def _validate_surface(self, text: str) -> None:
        if text != text.lower():
            self._error("PHS001", "Phi text uses lowercase letters only")
        if not VALID_TEXT_RE.fullmatch(text):
            self._error(
                "PHS002",
                "use lowercase Phi words, single spaces, and periods as the only punctuation",
            )

    def _validate_words(self) -> None:
        expecting_name = False
        for index, token in enumerate(self.tokens):
            word = token.text
            if word == ".":
                if expecting_name:
                    self._error("PHS004", "a name marker or honorific needs a name atom", index)
                expecting_name = False
                continue
            if expecting_name:
                if word in {"sa", "ni", "le"}:
                    continue
                self.name_atoms.add(index)
                errors = self.lexicon.name_errors(word)
                if errors:
                    self._error(
                        "PHS005",
                        f"invalid name atom '{word}': {'; '.join(errors)}",
                        index,
                    )
                expecting_name = False
                continue
            if word not in self.lexicon.words:
                self._error("PHS003", f"unknown Phi word '{word}'", index)
            if word == "ne" or word in {"sa", "ni", "le"}:
                expecting_name = True
        if expecting_name:
            self._error(
                "PHS004",
                "a name marker or honorific needs a name atom",
                len(self.tokens) - 1,
            )

    def _pair_complement_frames(self) -> None:
        stack: list[int] = []
        for index, token in enumerate(self.tokens):
            word = token.text
            if word in COMPLEMENT_PAIRS:
                stack.append(index)
            elif word in COMPLEMENT_CLOSERS:
                if not stack:
                    self._error("PHS020", f"unmatched complement closer '{word}'", index)
                    continue
                opener_index = stack[-1]
                opener = self.tokens[opener_index].text
                if COMPLEMENT_PAIRS[opener] != word:
                    self._error(
                        "PHS021",
                        f"'{word}' does not close open '{opener}', which needs "
                        f"'{COMPLEMENT_PAIRS[opener]}'",
                        index,
                    )
                    continue
                stack.pop()
                self.frame_close[opener_index] = index
                self.frame_open[index] = opener_index
        for opener_index in stack:
            opener = self.tokens[opener_index].text
            self._error(
                "PHS022",
                f"complement frame '{opener}' needs closer '{COMPLEMENT_PAIRS[opener]}'",
                opener_index,
            )

    def _parse_sequence(
        self, start: int, end: int, allow_fragments: bool
    ) -> SyntaxNode | None:
        ranges = self._root_sentence_ranges(start, end)
        if not ranges:
            self._error("PHS010", "empty utterance sequence", start)
            return None

        children: list[SyntaxNode] = []
        range_index = 0
        while range_index < len(ranges):
            sentence_start, sentence_end = ranges[range_index]
            if self._is_conditional_start(sentence_start, sentence_end):
                if range_index + 1 >= len(ranges):
                    self._error(
                        "PHS031",
                        "a lu condition needs a complete following consequence sentence",
                        sentence_start,
                    )
                    range_index += 1
                    continue
                consequence_start, consequence_end = ranges[range_index + 1]
                condition = self._parse_conditional(
                    sentence_start,
                    sentence_end,
                    consequence_start,
                    consequence_end,
                )
                if condition:
                    children.append(condition)
                range_index += 2
                continue

            utterance = self._parse_utterance(
                sentence_start, sentence_end, allow_fragments=allow_fragments
            )
            if utterance:
                children.append(utterance)
            range_index += 1

        return SyntaxNode("utterance-sequence", start, end, children)

    def _root_sentence_ranges(self, start: int, end: int) -> list[tuple[int, int]]:
        ranges = []
        sentence_start = start
        index = start
        while index < end:
            if index in self.frame_close:
                index = self.frame_close[index] + 1
                continue
            if self.tokens[index].text == ".":
                if sentence_start < index:
                    ranges.append((sentence_start, index))
                else:
                    self._error("PHS011", "empty sentence before period", index)
                sentence_start = index + 1
            index += 1
        if sentence_start < end:
            ranges.append((sentence_start, end))
        return ranges

    def _is_conditional_start(self, start: int, end: int) -> bool:
        words = self._words(start, min(end, start + 3))
        return bool(words and words[0] == "lu")

    def _parse_conditional(
        self,
        start: int,
        end: int,
        consequence_start: int,
        consequence_end: int,
    ) -> SyntaxNode | None:
        index = start
        children = []
        if self._word(index) != "lu":
            self._error("PHS030", "conditional must begin with lu", index)
            return None
        index += 1
        irrealis = False
        if index < end and self._word(index) == "he":
            irrealis = True
            index += 1
        if index < end and self._word(index) in SLOT0_WORDS:
            self._error(
                "PHS032",
                "no additional Slot 0 frame may follow lu or lu he",
                index,
            )
        condition = self._parse_clause(index, end, allow_gap=False)
        consequence = self._parse_utterance(
            consequence_start, consequence_end, allow_fragments=False
        )
        if consequence is not None and consequence.kind in {"vocative", "interjection"}:
            # The condition governs exactly the next sentence, and that
            # sentence is a statement, a question, or a command (canon).
            self._error(
                "PHS031",
                "a lu condition governs the sentence after it; a call or an "
                "interjection stands before the condition, not after it",
                consequence_start,
            )
        if condition:
            children.append(condition)
        if consequence:
            children.append(consequence)
        return SyntaxNode(
            "irrealis-conditional" if irrealis else "realis-conditional",
            start,
            consequence_end,
            children,
        )

    def _parse_utterance(
        self, start: int, end: int, *, allow_fragments: bool
    ) -> SyntaxNode | None:
        if start >= end:
            self._error("PHS010", "empty utterance", start)
            return None

        if end - start == 1 and self._word(start) in self.lexicon.interjections:
            return SyntaxNode("interjection", start, end, value=self._word(start))

        if self._word(start) == "kona":
            if start + 1 >= end:
                self._error("PHS040", "kona needs an addressee", start)
                return None
            if (
                not self._noun_phrase_span(start + 1, end)
                or self._word(start + 1) in self.lexicon.prepositions
            ):
                self._error(
                    "PHS041",
                    "a call with kona is a name or a noun phrase, and ends with "
                    "its period before the sentence begins",
                    start + 1,
                )
            else:
                self._validate_phrase(start + 1, end)
            return SyntaxNode("vocative", start, end)

        if allow_fragments and self._word(start) == "whu":
            checkpoint = len(self.diagnostics)
            relatives, _ = self._validate_relative_clauses(
                start,
                end,
                set(),
                allow_terminal=True,
            )
            if len(self.diagnostics) == checkpoint and relatives:
                relative = relatives[0]
                clause_end = relative.children[0].end if relative.children else start
                remainder_is_head = (
                    clause_end < end and self._valid_nominal_span(clause_end, end)
                )
                if clause_end == end or remainder_is_head:
                    return SyntaxNode("relative-fragment", start, end, relatives)
            del self.diagnostics[checkpoint:]

        if allow_fragments and self._is_licensed_fragment(start, end):
            self._validate_phrase(start, end)
            return SyntaxNode("fragment", start, end)

        return self._parse_clause(start, end, allow_gap=False)

    def _parse_clause(
        self,
        start: int,
        end: int,
        *,
        allow_gap: bool,
        flags: ClauseFlags = NO_FLAGS,
    ) -> SyntaxNode | None:
        if start >= end:
            self._error("PHS050", "clause is empty", start)
            return None

        index, frame_nodes = self._parse_sentence_frame(start, end)
        own = {node.value for node in frame_nodes}
        flags = replace(
            flags,
            direct_question=flags.direct_question or "re" in own,
            command=flags.command or "no" in own,
            wish=flags.wish or "su" in own,
        )
        discourse_node = None
        if index < end and self._word(index) in DISCOURSE_MARKERS:
            discourse_node = SyntaxNode("discourse", index, index + 1, value=self._word(index))
            index += 1
        if (
            discourse_node
            and index + 1 == end
            and self._word(index) in self.lexicon.interjections
        ):
            return SyntaxNode(
                "clause",
                start,
                end,
                [
                    *frame_nodes,
                    discourse_node,
                    SyntaxNode(
                        "interjection",
                        index,
                        end,
                        value=self._word(index),
                    ),
                ],
            )
        if index < end and self._word(index) in COORDINATORS:
            self._error(
                "PHS054",
                f"coordinator '{self._word(index)}' must stand between equal constituents",
                index,
            )
            return SyntaxNode("invalid-clause", start, end)
        if self._word(end - 1) in COORDINATORS:
            self._error(
                "PHS054",
                f"coordinator '{self._word(end - 1)}' needs an equal constituent after it",
                end - 1,
            )
            return SyntaxNode("invalid-clause", start, end)
        for late in range(index, end):
            if self._inside_frame(late, index, end):
                continue
            word = self._word(late)
            if word in SLOT0_WORDS:
                self._error(
                    "PHS052",
                    f"Slot 0 word '{word}' must open its sentence",
                    late,
                )
            if word == "kona" and late not in self.name_atoms:
                self._error(
                    "PHS041",
                    "a call with kona is an utterance of its own, and ends with "
                    "its period before the sentence begins",
                    late,
                )
            if word in DISCOURSE_MARKERS:
                self._error(
                    "PHS053",
                    f"discourse marker '{word}' must follow Slot 0 and precede sentence content",
                    late,
                )

        coordinate, pending = self._try_clause_coordination(
            index, end, allow_gap, flags
        )
        if coordinate is not None:
            children = [*frame_nodes]
            if discourse_node:
                children.append(discourse_node)
            children.append(coordinate)
            return SyntaxNode("clause", start, end, children)

        checkpoint = len(self.diagnostics)
        adverbial = self._try_adverbial_clause(index, end, allow_gap, flags)
        if adverbial is not None:
            self._prefer_split_diagnostics(checkpoint, pending)
            children = [*frame_nodes]
            if discourse_node:
                children.append(discourse_node)
            children.append(adverbial)
            return SyntaxNode("clause", start, end, children)

        core = self._parse_core_clause(
            index,
            end,
            allow_gap=allow_gap,
            direct_question=flags.direct_question,
            command=flags.command,
            wish=flags.wish,
            shared_subject=flags.shared_subject,
        )
        self._prefer_split_diagnostics(checkpoint, pending)
        if core is None:
            return None
        children = [*frame_nodes]
        if discourse_node:
            children.append(discourse_node)
        children.append(core)
        return SyntaxNode("clause", start, end, children)

    def _parse_sentence_frame(
        self, start: int, end: int
    ) -> tuple[int, list[SyntaxNode]]:
        index = start
        nodes = []
        if self._word(index) == "pi":
            nodes.append(SyntaxNode("politeness", index, index + 1, value="pi"))
            index += 1
            if index < end and self._word(index) in {"re", "no"}:
                nodes.append(
                    SyntaxNode("sentence-frame", index, index + 1, value=self._word(index))
                )
                index += 1
            elif index < end and self._word(index) in {"su", "lu", "he"}:
                self._error(
                    "PHS051",
                    "the licensed polite combinations are pi re and pi no, "
                    f"not 'pi {self._word(index)}'",
                    index,
                )
                index += 1
        elif self._word(index) in SLOT0_SINGLE:
            nodes.append(
                SyntaxNode("sentence-frame", index, index + 1, value=self._word(index))
            )
            index += 1
        elif self._word(index) in {"lu", "he"}:
            self._error(
                "PHS030",
                "lu belongs to a two-sentence conditional and he occurs only directly after lu",
                index,
            )
            index += 1
        return index, nodes

    def _prefer_split_diagnostics(
        self, checkpoint: int, pending: Sequence[Diagnostic]
    ) -> None:
        """Report the fault of a failed coordination and not of its retry.

        When the clause before a coordinator stands and the one after it does
        not, the string is read again as one clause, since the coordinator may
        join phrases. If that reading fails too, the fault found in the second
        clause is the one a writer needs."""
        if pending and len(self.diagnostics) > checkpoint:
            del self.diagnostics[checkpoint:]
            self.diagnostics.extend(pending)

    def _try_clause_coordination(
        self,
        start: int,
        end: int,
        allow_gap: bool,
        flags: ClauseFlags = NO_FLAGS,
    ) -> tuple[SyntaxNode | None, list[Diagnostic]]:
        candidates = [
            index
            for index in self._top_level_indices(start, end)
            if self._word(index) in COORDINATORS
        ]
        pending: list[Diagnostic] = []
        for index in candidates:
            if index <= start or index + 1 >= end:
                continue
            checkpoint = len(self.diagnostics)
            left = self._parse_clause(start, index, allow_gap=allow_gap, flags=flags)
            left_errors = len(self.diagnostics) - checkpoint
            if left_errors:
                del self.diagnostics[checkpoint:]
                continue
            # A clause after a coordinator may share the subject of the one
            # before it (canon, Where the lone-phrase rule does not reach).
            right = self._parse_clause(
                index + 1,
                end,
                allow_gap=allow_gap,
                flags=replace(flags, shared_subject=True),
            )
            right_errors = len(self.diagnostics) - checkpoint
            if right_errors:
                if not pending:
                    pending = list(self.diagnostics[checkpoint:])
                del self.diagnostics[checkpoint:]
                continue
            return (
                SyntaxNode(
                    "clause-coordination",
                    start,
                    end,
                    [left, right] if left and right else [],
                    self._word(index),
                ),
                [],
            )
        return None, pending

    def _try_adverbial_clause(
        self,
        start: int,
        end: int,
        allow_gap: bool,
        flags: ClauseFlags = NO_FLAGS,
    ) -> SyntaxNode | None:
        if start < end and self._word(start) in CLAUSAL_PREPOSITIONS:
            return self._try_prepositional_clause(start, end, allow_gap, flags)
        if start >= end or self._word(start) not in ADVERBIAL_RELATORS:
            return None
        relator = self._word(start)
        # A question reaches its whole sentence; a command or a wish frames
        # the main clause and leaves the dependent clause an ordinary one.
        dependent_flags = ClauseFlags(direct_question=flags.direct_question)
        # The fault of dependent material that fails as a clause while the
        # main clause after it stands. It is reported when no other reading
        # of the sentence is found.
        barred: dict[int, list[Diagnostic]] = {}
        # The fault of a main clause that follows sound dependent material.
        main_errors: list[Diagnostic] = []

        for split in self._candidate_clause_ends(start + 1, end):
            if split >= end:
                continue
            checkpoint = len(self.diagnostics)
            dependent = self._parse_clause(
                start + 1, split, allow_gap=False, flags=dependent_flags
            )
            dependent_errors = list(self.diagnostics[checkpoint:])
            del self.diagnostics[checkpoint:]
            main = self._parse_clause(split, end, allow_gap=allow_gap, flags=flags)
            if len(self.diagnostics) != checkpoint:
                if not dependent_errors and not main_errors:
                    main_errors = list(self.diagnostics[checkpoint:])
                del self.diagnostics[checkpoint:]
                continue
            if dependent_errors:
                barred[split] = dependent_errors
                continue
            if relator == "lila":
                # A frame or a relative clause inside the purpose clause
                # keeps its own marking (canon, Adverbial clauses carry
                # their own tense).
                inner = self._nested_mask(start + 1, split)
                inner |= self._relative_mask(start + 1, split, inner)
                self._refuse_evidential(
                    [index for index in range(start + 1, split) if index not in inner],
                    "a purpose clause claims nothing",
                )
                for index in range(start + 1, split):
                    if index not in inner and self._word(index) in {"to", "so"}:
                        self._error(
                            "PHS132",
                            "a purpose clause carries no tense",
                            index,
                        )
                        break
            return SyntaxNode(
                "adverbial-clause",
                start,
                end,
                [dependent, main] if dependent and main else [],
                relator,
            )

        whole_but_barred = any(
            all(error.code in CANON_BAR_CODES for error in errors)
            for errors in barred.values()
        )
        if relator in TEMPORAL_NP_RELATORS | NOMINAL_RELATORS and not whole_but_barred:
            needs_time = relator in TEMPORAL_NP_RELATORS
            other_noun_phrase = False
            phrase_errors: list[Diagnostic] = []
            for split in range(start + 2, end):
                if not self._noun_phrase_span(start + 1, split, verbless=True):
                    continue
                if self._describes_next(split - 1, split, end):
                    continue
                is_time_phrase = self._is_time_phrase(self._words(start + 1, split), start + 1)
                checkpoint = len(self.diagnostics)
                main = self._parse_clause(split, end, allow_gap=allow_gap, flags=flags)
                parsed = len(self.diagnostics) == checkpoint
                if not parsed and not main_errors and (is_time_phrase or not needs_time):
                    main_errors = list(self.diagnostics[checkpoint:])
                del self.diagnostics[checkpoint:]
                if not parsed:
                    continue
                if needs_time and not is_time_phrase:
                    other_noun_phrase = True
                    continue
                self._validate_phrase(start + 1, split)
                if len(self.diagnostics) != checkpoint:
                    if not phrase_errors:
                        phrase_errors = list(self.diagnostics[checkpoint:])
                    del self.diagnostics[checkpoint:]
                    continue
                return SyntaxNode(
                    "adverbial-nominal",
                    start,
                    end,
                    [main] if main else [],
                    relator,
                )
            if barred or phrase_errors:
                self.diagnostics.extend(
                    barred[min(barred)] if barred else phrase_errors
                )
                return SyntaxNode("invalid-adverbial", start, end, value=relator)
            if other_noun_phrase:
                self._error(
                    "PHS062",
                    f"'{relator}' stands over a clause or a time phrase, never over "
                    "another noun or a bare ha or ra",
                    start,
                )
                return SyntaxNode("invalid-adverbial", start, end, value=relator)

        if barred or main_errors:
            if barred:
                chosen = next(
                    (
                        errors
                        for _, errors in sorted(barred.items())
                        if all(error.code in CANON_BAR_CODES for error in errors)
                    ),
                    barred[min(barred)],
                )
            else:
                chosen = main_errors
            self.diagnostics.extend(chosen)
            return SyntaxNode("invalid-adverbial", start, end, value=relator)
        self._error(
            "PHS060",
            f"'{relator}' must open complete dependent material before a complete main clause",
            start,
        )
        return SyntaxNode("invalid-adverbial", start, end, value=relator)

    def _try_prepositional_clause(
        self,
        start: int,
        end: int,
        allow_gap: bool,
        flags: ClauseFlags = NO_FLAGS,
    ) -> SyntaxNode | None:
        """A clause under tei, standing before its main clause.

        tei stays a preposition, so a sentence that opens with it may also be
        a phrase with its subject left unsaid (tei norawhi wile). When no
        clause reading parses, the caller falls back to the ordinary clause.
        """
        dependent_flags = ClauseFlags(direct_question=flags.direct_question)
        for split in self._candidate_clause_ends(start + 1, end):
            if split >= end:
                continue
            checkpoint = len(self.diagnostics)
            dependent = self._parse_clause(
                start + 1, split, allow_gap=False, flags=dependent_flags
            )
            if len(self.diagnostics) != checkpoint:
                del self.diagnostics[checkpoint:]
                continue
            main = self._parse_clause(split, end, allow_gap=allow_gap, flags=flags)
            if len(self.diagnostics) != checkpoint:
                del self.diagnostics[checkpoint:]
                continue
            return SyntaxNode(
                "adverbial-clause",
                start,
                end,
                [dependent, main] if dependent and main else [],
                self._word(start),
            )
        return None

    def _relative_mask(self, start: int, end: int, nested: set[int]) -> set[int]:
        """The words inside relative clauses in a span, found without report."""
        checkpoint = len(self.diagnostics)
        _, mask = self._validate_relative_clauses(
            start, end, set(nested), allow_terminal=True
        )
        del self.diagnostics[checkpoint:]
        return mask

    def _noun_phrase_span(
        self, start: int, end: int, *, verbless: bool = False
    ) -> bool:
        """A span that can be a noun phrase and not a clause in disguise.

        Outside a frame or a relative clause, a noun phrase holds no Slot 0
        or Slot 1 particle, no opener, and no relator. A phrase under a
        relator is ``verbless`` as well: words that hold a verb are tried as
        the relator's clause, and a clause canon bars is no better for being
        called the noun of its event. Such a phrase does not end in miso or
        riso, which point back to a subject that has not yet been said."""
        if not self._valid_nominal_span(start, end):
            return False
        nested = self._nested_mask(start, end)
        nested |= self._relative_mask(start, end, nested)
        barred = (
            self.lexicon.slot1_words
            | SLOT0_WORDS
            | SLOT2_OBJECT
            | SLOT2_SUBJECT
            | ADVERBIAL_RELATORS
            | DISCOURSE_MARKERS
        )
        visible = [
            index
            for index in range(start, end)
            if index not in nested and index not in self.name_atoms
        ]
        if any(self._word(index) in barred for index in visible):
            return False
        if verbless and (
            any(self.lexicon.pos(self._word(index)) == "verb" for index in visible)
            or self._plain(end - 1) in {"miso", "riso"}
        ):
            return False
        return True

    def _describes_next(self, last: int, following: int, end: int) -> bool:
        """Whether a phrase ending at ``last`` would cut a describer from its noun.

        An adjective directly before a noun or another adjective describes
        it, so the phrase does not end between them."""
        if following >= end or last in self.name_atoms or following in self.name_atoms:
            return False
        word = self._word(last)
        counts = (
            self.lexicon.pos(word) == "numeral"
            or word in NUMERAL_SCALES
            or word in self.lexicon.quantifiers
            or word in self.lexicon.classifiers
        )
        after = self.lexicon.pos(self._word(following))
        if counts:
            return after in {"noun", "adjective", "numeral"} or (
                self._word(following) in NUMERAL_SCALES
                or self._word(following) in self.lexicon.classifiers
            )
        return self.lexicon.pos(word) == "adjective" and after in {"noun", "adjective"}

    def _validate_phrase(self, start: int, end: int) -> None:
        """Run the phrase-level checks on a phrase that stands outside a clause."""
        nested = self._nested_mask(start, end)
        nested |= self._relative_mask(start, end, nested)
        self._validate_slot2_and_quantity(start, end, nested)
        self._validate_genitives(start, end, nested)
        self._validate_phrase_bars(
            [
                index
                for index in range(start, end)
                if index not in nested and self._word(index) != "."
            ]
        )

    def _parse_core_clause(
        self,
        start: int,
        end: int,
        *,
        allow_gap: bool,
        direct_question: bool = False,
        command: bool = False,
        wish: bool = False,
        shared_subject: bool = False,
    ) -> SyntaxNode | None:
        if start >= end:
            self._error("PHS050", "clause has no predicate", start)
            return None
        predicate_index = end - 1
        predicate = self._word(predicate_index)
        if (
            self.lexicon.pos(predicate) != "verb"
            or predicate_index in self.name_atoms
        ):
            role = (
                "name atom"
                if predicate_index in self.name_atoms
                else self.lexicon.pos(predicate) or "unknown"
            )
            self._error(
                "PHS070",
                f"a complete assertion ends in a lexical verb; '{predicate}' is {role}",
                predicate_index,
            )
            return SyntaxNode("invalid-core-clause", start, end)

        nested = self._nested_mask(start, end)
        relative_nodes, relative_mask = self._validate_relative_clauses(start, end, nested)
        frame_nodes = self._validate_complement_frames(start, end, relative_mask)
        nested |= relative_mask

        top_level = [
            index
            for index in range(start, end)
            if index not in nested and self._word(index) != "."
        ]
        slot1_indices = [
            index for index in top_level if self._word(index) in self.lexicon.slot1_words
        ]
        self._validate_genitives(start, end, nested, predicate_index, slot1_indices)
        self._validate_slot1(slot1_indices)
        if command or wish:
            self._refuse_evidential(
                slot1_indices,
                "a command claims nothing" if command else "a wish claims nothing",
            )
        if command:
            self._refuse_tense(slot1_indices, "command")
            self._refuse_modal(slot1_indices)
        elif wish:
            self._refuse_tense(slot1_indices, "wish")
        self._refuse_witnessed_feeling(
            start, top_level, slot1_indices, predicate_index, direct_question, allow_gap
        )
        self._validate_canon_bars(
            top_level,
            slot1_indices,
            predicate_index,
            allow_gap=allow_gap,
            command=command,
            shared_subject=shared_subject,
        )
        self._validate_interrogative_surface(
            start,
            predicate_index,
            slot1_indices,
            nested,
            direct_question,
        )
        self._validate_clause_relators(start, end, predicate_index, nested)
        self._validate_temporal_phrases(start, predicate_index, slot1_indices, nested)
        missing_question_frame = self._validate_unframed_content_question(
            start,
            predicate_index,
            slot1_indices,
            nested,
        )
        if not missing_question_frame:
            self._validate_predicate_suffix(
                start,
                end,
                predicate_index,
                slot1_indices,
                nested,
            )
        self._validate_slot2_and_quantity(start, end, nested)
        self._validate_object_particle(
            start, predicate_index, slot1_indices, nested, allow_gap
        )
        self._validate_subject_particle(
            start, predicate_index, slot1_indices, nested, command
        )
        self._validate_prepositions(start, end, predicate_index, slot1_indices, nested, allow_gap)
        self._validate_predicative_order(start, predicate_index, slot1_indices, nested)

        children = [
            *frame_nodes,
            *relative_nodes,
            SyntaxNode("predicate", predicate_index, predicate_index + 1, value=predicate),
        ]
        return SyntaxNode("core-clause", start, end, children)

    def _validate_interrogative_surface(
        self,
        start: int,
        predicate_index: int,
        slot1_indices: Sequence[int],
        nested: set[int],
        direct_question: bool,
    ) -> None:
        interrogatives = [
            index
            for index in range(start, predicate_index)
            if index not in nested
            and self._word(index) in self.lexicon.interrogatives
        ]
        if direct_question and interrogatives:
            self._error(
                "PHS055",
                "re asks a yes-or-no question and cannot share its clause "
                "with a content-question gap-word",
                interrogatives[0],
            )
            return
        if len(interrogatives) > 1:
            self._error(
                "PHS056",
                "one content-question clause takes one gap-word; ask the "
                "additional unknown in another coordinated clause or sentence",
                interrogatives[1],
            )
            return

        boundary = slot1_indices[0] if slot1_indices else predicate_index
        for misa in (
            index for index in interrogatives if self._word(index) == "misa"
        ):
            if misa >= boundary:
                self._error(
                    "PHS130",
                    "misa follows an explicit subject and precedes the Slot 1 stack",
                    misa,
                )
                continue
            preceding_clause_material = next(
                (
                    index
                    for index in range(start, misa)
                    if index not in nested
                    and (
                        self._word(index) in self.lexicon.prepositions
                        or index in self.frame_close
                    )
                ),
                None,
            )
            if preceding_clause_material is not None:
                self._error(
                    "PHS130",
                    "misa follows an explicit subject but precedes every other "
                    "adjunct, argument, and complement frame",
                    misa,
                    preceding_clause_material,
                )

    def _validate_unframed_content_question(
        self,
        start: int,
        predicate_index: int,
        slot1_indices: Sequence[int],
        nested: set[int],
    ) -> bool:
        gaps = [
            index
            for index in range(start, predicate_index)
            if index not in nested
            and self._word(index) in self.lexicon.interrogatives
        ]
        if len(gaps) != 1:
            return False

        gap = gaps[0]
        for inner_predicate in range(gap + 1, predicate_index):
            if inner_predicate in nested or inner_predicate in self.name_atoms:
                continue
            if self.lexicon.pos(self._word(inner_predicate)) != "verb":
                continue
            if not any(
                gap < slot1 < inner_predicate
                for slot1 in slot1_indices
            ):
                continue
            self._error(
                "PHS085",
                "a finite content question before a matrix predicate needs "
                "its own phe ... pho frame",
                gap,
                inner_predicate,
            )
            return True
        return False

    def _validate_clause_relators(
        self, start: int, end: int, predicate_index: int, nested: set[int]
    ) -> None:
        for index in range(start, predicate_index):
            if index in nested:
                continue
            word = self._word(index)
            if word not in CLAUSE_ONLY_RELATORS:
                continue
            freedom = (
                word == "lila"
                and self._word(predicate_index) in {"nai", "kelu"}
                and any(
                    self._word(other) in MODAL_ADJECTIVES
                    for other in range(index + 1, predicate_index)
                    if other not in nested
                )
                and any(
                    self.lexicon.pos(self._word(other)) == "verb"
                    for other in range(index + 1, predicate_index)
                    if other not in nested
                )
            )
            if not freedom:
                self._error(
                    "PHS061",
                    f"'{word}' opens dependent material before the main clause; "
                    "it cannot be postposed",
                    index,
                )

    def _time_phrase_word(self, word: str, position: int) -> bool:
        """Whether a word may stand inside a time phrase before its head."""
        return (
            word in self.lexicon.temporal_nouns
            or word in SLOT2_WORDS
            or word in self.lexicon.quantifiers
            or word in self.lexicon.classifiers
            or word in NUMERAL_SCALES
            or self.lexicon.pos(word) in {"numeral", "adjective"}
            or (word == "pai" and position == 0)
        )

    def _time_owner_word(self, word: str) -> bool:
        """Whether a word may be, or belong to, the owner of a time noun."""
        return word in SLOT2_NAME or self.lexicon.pos(word) in {"noun", "pronoun"}

    def _is_time_phrase(self, words: Sequence[str], first: int | None = None) -> bool:
        """A time noun, counted, measured, pointed at, or owned.

        The head is a time noun (canon, Temporal distance). An owner may stand
        before it: a pronoun, a noun, or a name, whose atom is known by its
        place in the sentence, so ``first`` gives the index of the first word.
        """
        if not words or words[-1] not in self.lexicon.temporal_nouns:
            return False
        if words[0] == "whu":
            return True
        if "lea" in words:
            offset = len(words) - words[::-1].index("lea")
            if offset == 1 or offset >= len(words):
                return False
            if any(
                word != "lea" and not self._time_owner_word(word)
                and not self._time_phrase_word(word, pos)
                and not (first is not None and first + pos in self.name_atoms)
                for pos, word in enumerate(words[:offset - 1])
            ):
                return False
            words = words[offset:]
            if first is not None:
                first += offset
        owner_may_stand = True
        for position, word in enumerate(words[:-1]):
            atom = first is not None and first + position in self.name_atoms
            if not atom and word not in SLOT2_NAME and (
                word in self.lexicon.temporal_nouns
                or self._time_phrase_word(word, position)
            ):
                owner_may_stand = False
                continue
            if not self.bare_possessors:
                # A noun may still form a compound such as lopia thimu
                # (childhood). A personal pronoun or name needs lea.
                if not atom and self.lexicon.pos(word) == "noun":
                    continue
                return False
            if atom or self._time_owner_word(word):
                # The owner stands first, as any possessor does. After a
                # count, a measure, or a deictic it would be another phrase:
                # pheo ha mia ... is a bare ha and then a subject.
                if not owner_may_stand:
                    return False
                continue
            return False
        return True

    def _validate_temporal_phrases(
        self,
        start: int,
        predicate_index: int,
        slot1_indices: Sequence[int],
        nested: set[int],
    ) -> None:
        """Inside a clause, pheo and phoe stand over a time phrase only."""
        boundary = slot1_indices[0] if slot1_indices else predicate_index
        for index in range(start, boundary):
            if index in nested or self._word(index) not in TEMPORAL_NP_RELATORS:
                continue
            first = index + 1
            if first < boundary and self._word(first) == "whu":
                # A relative clause before a time noun: look for that head.
                found = any(
                    self._word(other) in self.lexicon.temporal_nouns
                    for other in range(first + 1, boundary)
                )
            else:
                found = False
                words: list[str] = []
                for other in range(first, boundary):
                    word = self._word(other)
                    if other in nested or not (
                        other in self.name_atoms
                        or word == "lea"
                        or self._time_owner_word(word)
                        or self._time_phrase_word(word, len(words))
                    ):
                        break
                    words.append(word)
                    if self._is_time_phrase(words, first):
                        found = True
                        break
            if not found:
                self._error(
                    "PHS062",
                    f"'{self._word(index)}' stands over a clause or a time phrase, "
                    "never over another noun or a bare ha or ra",
                    index,
                )

    def _validate_complement_frames(
        self, start: int, end: int, inside_relative: set[int] | frozenset[int] = frozenset()
    ) -> list[SyntaxNode]:
        nodes = []
        for opener in sorted(self.frame_close):
            closer = self.frame_close[opener]
            if opener in inside_relative:
                # The relative clause was parsed as a clause of its own, and
                # its frames were checked there against its own verb.
                continue
            if not (start <= opener < closer < end):
                continue
            if any(
                outer < opener < closer < self.frame_close[outer]
                for outer in self.frame_close
                if start <= outer < end
            ):
                continue
            kind = self._word(opener)
            checkpoint = len(self.diagnostics)
            inner = (
                None
                if kind == "she"
                else self._parse_sequence(
                    opener + 1, closer, allow_fragments=(kind == "sha")
                )
            )
            if kind in {"tha", "phe"}:
                # The frame holds one statement or one question. A lu
                # condition with its consequence is the one pair that
                # stands whole inside it (canon, A conditional inside a
                # frame); several sentences are someone's words and are
                # quoted.
                periods = [
                    index
                    for index in self._top_level_indices(opener + 1, closer)
                    if self._word(index) == "."
                ]
                conditional = self._word(opener + 1) == "lu" and len(periods) == 1
                if periods and not conditional:
                    self._error(
                        "PHS141",
                        f"{kind} ... {self._word(closer)} holds one "
                        + ("statement" if kind == "tha" else "question")
                        + "; several sentences are quoted with sha ... sho",
                        periods[0],
                    )
            if kind == "phe":
                inner_words = self._direct_frame_words(opener, closer)
                if "re" in inner_words:
                    self._error(
                        "PHS082",
                        "phe ... pho embeds a question; re is reserved for direct "
                        "yes-or-no questions",
                        opener,
                    )
                if inner_words & {"no", "su"}:
                    self._error(
                        "PHS087",
                        "phe ... pho embeds a question; a command or a wish is "
                        "quoted with sha ... sho",
                        opener,
                    )
            if kind == "tha":
                inner_words = self._direct_frame_words(opener, closer)
                if "re" in inner_words:
                    self._error(
                        "PHS083",
                        "tha ... tho embeds a statement, not a direct question",
                        opener,
                    )
                if inner_words & {"no", "su"}:
                    self._error(
                        "PHS087",
                        "tha ... tho embeds a statement; a command or a wish is "
                        "quoted with sha ... sho or stated as an obligation",
                        opener,
                    )
                if inner_words & self.lexicon.interrogatives:
                    self._error(
                        "PHS084",
                        "tha ... tho embeds a statement; an embedded content "
                        "question requires phe ... pho",
                        opener,
                    )
            if len(self.diagnostics) > checkpoint and inner is None:
                self._error(
                    "PHS080",
                    f"the material inside {kind} ... {self._word(closer)} is "
                    "not a complete Phi utterance",
                    opener,
                )
            nodes.append(
                SyntaxNode(
                    f"{kind}-complement",
                    opener,
                    closer + 1,
                    [inner] if inner else [],
                    "names-noun"
                    if kind in QUOTE_OPENERS and self._quote_names_noun(closer, end)
                    else None,
                )
            )

        # A quotation directly before a noun describes that noun (the word
        # "lumeo"). Any other quotation is what the clause's verb says.
        quote_nodes = [
            node
            for node in nodes
            if node.kind in {"sha-complement", "she-complement"}
            and node.value != "names-noun"
        ]
        if quote_nodes:
            matrix = self._word(end - 1)
            if matrix not in QUOTE_MATRIX_VERBS:
                self._error(
                    "PHS081",
                    "a quotation must stand directly before a noun it names, or "
                    "modify haolu, shemui, thilou, hea, or manushi",
                    end - 1,
                )
        return nodes

    def _quote_names_noun(self, closer: int, end: int) -> bool:
        """Whether the word after a quotation's closer is a noun it describes."""
        following = closer + 1
        return (
            following < end - 1
            and following not in self.name_atoms
            # Every verb is also the noun of its event (canon, the class
            # rules), so sha lia sho remo is the thought "yes". The last word
            # of the clause is its verb and is never the noun named.
            and self.lexicon.pos(self._word(following)) in {"noun", "verb"}
        )

    def _direct_frame_words(self, opener: int, closer: int) -> set[str]:
        words = set()
        index = opener + 1
        while index < closer:
            nested_closer = self.frame_close.get(index)
            if nested_closer is not None and nested_closer < closer:
                index = nested_closer + 1
                continue
            if self._word(index) != ".":
                words.add(self._word(index))
            index += 1
        return words

    def _nested_mask(self, start: int, end: int) -> set[int]:
        nested: set[int] = set()
        for opener, closer in self.frame_close.items():
            if start <= opener < closer < end:
                nested.update(range(opener + 1, closer))
        return nested

    def _validate_relative_clauses(
        self,
        start: int,
        end: int,
        already_nested: set[int],
        *,
        allow_terminal: bool = False,
    ) -> tuple[list[SyntaxNode], set[int]]:
        nodes = []
        nested = set()
        for whu in range(start, end):
            if whu in already_nested or whu in nested or self._word(whu) != "whu":
                continue
            found = None
            no_role = None
            for clause_end in reversed(self._candidate_clause_ends(whu + 1, end)):
                if clause_end > end or (
                    clause_end == end and not allow_terminal
                ):
                    continue
                checkpoint = len(self.diagnostics)
                clause = self._parse_clause(whu + 1, clause_end, allow_gap=True)
                if len(self.diagnostics) != checkpoint:
                    failed = self.diagnostics[checkpoint:]
                    # A clause that is whole but leaves its head nothing to
                    # be is the more exact report; the shortest one is kept.
                    if all(item.code == "PHS137" for item in failed):
                        no_role = failed[0]
                    del self.diagnostics[checkpoint:]
                    continue
                found = (clause_end, clause)
                break
            if found is None:
                if no_role is not None:
                    self.diagnostics.append(no_role)
                else:
                    self._error(
                        "PHS090",
                        "whu must precede a complete gapped relative clause",
                        whu,
                    )
                continue
            clause_end, clause = found
            nested.update(range(whu + 1, clause_end))
            head_end = clause_end
            if clause_end < end and self.lexicon.is_nominal(self._word(clause_end)):
                head_end += 1
            nodes.append(
                SyntaxNode(
                    "relative-phrase",
                    whu,
                    head_end,
                    [clause] if clause else [],
                    "headed" if head_end > clause_end else "headless",
                )
            )
        return nodes, nested

    def _candidate_clause_ends(self, start: int, end: int) -> list[int]:
        return [
            index + 1
            for index in self._top_level_indices(start, end)
            if self.lexicon.pos(self._word(index)) == "verb"
        ]

    def _validate_slot1(self, indices: Sequence[int]) -> None:
        if not indices:
            return
        ranks = [self.lexicon.slot1_rank[self._word(index)] for index in indices]
        numbers = [self.rank_order[rank] for rank in ranks]
        for previous, current, index in zip(numbers, numbers[1:], indices[1:]):
            if current < previous:
                self._error(
                    "PHS100",
                    "Slot 1 order is tense > aspect > voice > evidentiality > modality > negation",
                    index,
                )
        by_rank: dict[str, list[tuple[str, int]]] = {}
        for index, rank in zip(indices, ranks):
            by_rank.setdefault(rank, []).append((self._word(index), index))
        for rank, members in by_rank.items():
            words = [word for word, _ in members]
            if rank == "voice" and words == ["se", "ka"]:
                continue
            if len(members) > 1:
                if rank == "tense" and VERB_OPENER in words:
                    self._error(
                        "PHS101",
                        "te takes the place of to or so at the head of the Slot 1 "
                        "stack, so it stands with neither",
                        members[1][1],
                    )
                    continue
                self._error(
                    "PHS101",
                    f"Slot 1 admits one {rank} particle per clause",
                    members[1][1],
                )

    def _validate_predicate_suffix(
        self,
        start: int,
        end: int,
        predicate_index: int,
        slot1_indices: Sequence[int],
        nested: set[int],
    ) -> None:
        if not slot1_indices:
            return
        first = slot1_indices[0]
        last = slot1_indices[-1]
        for index in range(first, predicate_index):
            if index in nested:
                continue
            word = self._word(index)
            pos = self.lexicon.pos(word)
            if word in SLOT2_OUTER and index > first:
                self._error(
                    "PHS106",
                    f"'{word}' stands at the outer edge of the verb phrase, before "
                    "the Slot 1 stack, never between the stack and the verb",
                    index,
                )
                continue
            if word in self.lexicon.slot1_words or word in SLOT2_WORDS:
                continue
            if pos == "adjective" and index > last:
                continue
            if word in COORDINATORS and index > last:
                continue
            self._error(
                "PHS102",
                f"argument or complement '{word}' follows the Slot 1 stack; "
                "it must precede the stack",
                index,
            )

        predicate = self._word(predicate_index)
        after_last = [
            index
            for index in range(last + 1, predicate_index)
            if index not in nested and self._word(index) != "."
        ]
        adjective_after = [
            index for index in after_last if self.lexicon.pos(self._word(index)) == "adjective"
        ]
        if predicate == "nai" and adjective_after:
            self._error(
                "PHS103",
                "the predicative complement of nai precedes the Slot 1 stack",
                adjective_after[0],
            )
        elif predicate == "kelu" and adjective_after:
            before_stack = [
                index
                for index in range(start, first)
                if index not in nested
                and (
                    index in self.name_atoms
                    or self.lexicon.pos(self._word(index))
                    in {"noun", "adjective", "pronoun"}
                )
            ]
            if len(before_stack) < 2:
                self._error(
                    "PHS104",
                    "a result complement of kelu precedes Slot 1; "
                    "only manner may follow the stack",
                    adjective_after[0],
                )

    def _plain(self, index: int | None) -> str:
        """The word at an index, or nothing for a name atom or no index."""
        if index is None or index in self.name_atoms:
            return ""
        return self._word(index)

    def _validate_phrase_bars(self, top_level: Sequence[int]) -> None:
        """Refuse shapes canon bars inside a phrase, wherever the phrase stands."""
        lexicon = self.lexicon
        plain = self._plain
        numeral = NUMERAL_DIGITS | frozenset(NUMERAL_SCALES)

        for position, index in enumerate(top_level):
            word = plain(index)
            if not word:
                continue
            following = top_level[position + 1] if position + 1 < len(top_level) else None
            previous = top_level[position - 1] if position else None
            if word == "lo" and plain(following) == "riso":
                self._error(
                    "PHS133",
                    "riso stands before the whole possessed phrase, so riso lea lo, "
                    "not lo riso",
                    following,
                )
            if word == "li" and (
                plain(following) in numeral
                or plain(following) in lexicon.quantifiers
                or plain(following) == "ria"
            ):
                # li is a fence, not a sigh (canon): it restricts identity
                # and is refused on a quantity.
                self._error(
                    "PHS134",
                    "li restricts identity and does not stand on a quantity",
                    index,
                )
            if word in lexicon.classifiers and not (
                plain(previous) in numeral or plain(previous) == "ria"
            ):
                self._error(
                    "PHS135",
                    f"classifier '{word}' follows a numeral or ria",
                    index,
                )
            # A prepositional phrase is an adjunct of its clause. It does not
            # stand inside a noun phrase, after the word that has opened it;
            # a relative clause with nai describes the noun (canon, A
            # prepositional phrase is an adjunct).
            # A numeral or a quantifier may stand alone, so only lo, which
            # needs its noun, shows that the phrase is open.
            if plain(following) in lexicon.prepositions and word == "lo":
                self._error(
                    "PHS143",
                    f"the phrase opened by '{plain(following)}' stands inside a "
                    "noun phrase; a prepositional phrase is an adjunct, and a "
                    "relative clause with nai describes a noun",
                    following,
                )
            if word == "ko" and (
                plain(following) in numeral
                or plain(following) in {"lo", "ria"}
                or lexicon.pos(plain(following)) == "quantifier"
            ):
                self._error(
                    "PHS111",
                    "Slot 2 nesting is na > me/li > ha/ra > quantity > ko > degree > target",
                    index,
                )

        # An exact numeral is well formed: descending scales, each with ta
        # or ri, and an optional final unit; a bare scale approximates; mu
        # stands alone (canon, Finite ternary numerals and audible operands).
        position = 0
        while position < len(top_level):
            if plain(top_level[position]) not in numeral:
                position += 1
                continue
            run_start = position
            while (
                position < len(top_level)
                and plain(top_level[position]) in numeral
                and (
                    position == run_start
                    or top_level[position] == top_level[position - 1] + 1
                )
            ):
                position += 1
            run = [plain(index) for index in top_level[run_start:position]]
            bare_scale = len(run) == 1 and run[0] in NUMERAL_SCALES
            if not bare_scale and self._parse_numeral(run, 0) != len(run):
                self._error(
                    "PHS117",
                    "malformed exact numeral; two quantities need nela between them",
                    top_level[run_start],
                )

    def _validate_canon_bars(
        self,
        top_level: Sequence[int],
        slot1_indices: Sequence[int],
        predicate_index: int,
        *,
        allow_gap: bool,
        command: bool,
        shared_subject: bool = False,
    ) -> None:
        """Refuse a few shapes that canon bars and no other check catches."""
        lexicon = self.lexicon
        plain = self._plain
        boundary = slot1_indices[0] if slot1_indices else predicate_index
        before = [index for index in top_level if index < boundary]
        predicate = self._word(predicate_index)
        intransitive = (
            lexicon.valency(predicate) == "intransitive"
            and "ka" not in {self._word(index) for index in slot1_indices}
        )
        # Words that may stand before the head of a phrase and are not it.
        describers = (SLOT2_WORDS - SLOT2_OBJECT - SLOT2_SUBJECT - SLOT2_NAME) | {"misa"}

        def describes(index: int) -> bool:
            word = plain(index)
            return bool(word) and (word in describers or lexicon.pos(word) == "adjective")

        self._validate_phrase_bars(top_level)

        # A tha or phe frame directly before nai is the possibility frame and
        # stands with no subject. "X is that ..." puts the frame before the
        # noun whose content it gives (canon, A statement frame may give a
        # noun its content).
        if predicate == "nai" and before and plain(before[-1]) in {"tho", "pho"}:
            openers = [
                opener
                for opener, closer in self.frame_close.items()
                if closer == before[-1]
            ]
            earlier = [index for index in before if openers and index < openers[0]]
            # si directly before the opener marks the frame itself as the
            # subject, which is what the possibility frame is.
            if earlier and plain(earlier[-1]) == "si" and earlier[-1] == openers[0] - 1:
                earlier = earlier[:-1]
            if earlier:
                first = earlier[0]
                if plain(first) == "si" and len(earlier) > 1:
                    first = earlier[1]
                head = first
                if plain(head) in {"lo", "ha", "ra"} and head + 1 in earlier:
                    head = head + 1
                if (
                    plain(earlier[0]) == "si"
                    or head in self.name_atoms
                    or plain(head) in SUBJECT_PRONOUNS
                    or plain(head) in SLOT2_NAME
                    or (
                        lexicon.pos(plain(head)) == "noun"
                        and plain(head) not in lexicon.calendar_nouns
                    )
                ):
                    self._error(
                        "PHS144",
                        "a frame directly before nai stands with no subject; to say what "
                        "something is, the frame goes before the noun whose content it gives",
                        openers[0],
                    )

        # Neither miso nor riso ever supplies the subject (canon, miso and
        # riso beyond the object). In a relative clause the gap may be the
        # subject; in a command the subject is the one addressed; and a
        # clause after a coordinator may share the subject before it, so
        # that its first phrase is the object of a verb that takes one.
        exempt = allow_gap or command or (shared_subject and not intransitive)
        if before and not exempt:
            position = 1 if plain(before[0]) == "si" and len(before) > 1 else 0
            while (
                position + 1 < len(before)
                and describes(before[position])
                and not (
                    plain(before[position]) == "lo"
                    and plain(before[position + 1]) == "riso"
                )
            ):
                position += 1
            head = before[position]
            if plain(head) in {"miso", "riso"}:
                self._error(
                    "PHS133",
                    f"'{plain(head)}' never supplies the subject; it points "
                    "back to one",
                    head,
                )
        # Joined to the subject of a verb that takes no object, the word
        # would supply half of it.
        if intransitive and not allow_gap:
            for position, index in enumerate(before):
                if (
                    position
                    and plain(index) in {"miso", "riso"}
                    and plain(before[position - 1]) in COORDINATORS
                    and not any(
                        plain(other) in lexicon.prepositions
                        for other in before[:position]
                    )
                ):
                    self._error(
                        "PHS133",
                        f"'{plain(index)}' never supplies the subject; it points "
                        "back to one",
                        index,
                    )

        slot1_words = {self._word(index) for index in slot1_indices}
        # A future event has not been witnessed (canon, A future event has
        # no witness).
        if {"so", "hi"} <= slot1_words:
            self._error(
                "PHS138",
                "hi claims witness and a future event has none; use ke, ti, or ho",
                next(index for index in slot1_indices if self._word(index) == "hi"),
            )

        singular = {"mia", "thia", "shia", "hia"}
        if before and not allow_gap:
            first_position = 1 if plain(before[0]) == "si" and len(before) > 1 else 0
            first = plain(before[first_position])
            # riso brings no plurality with it (canon, miso and riso beyond
            # the object). The subject is one person when nothing but an
            # opener, an adjunct, or a time phrase stands between the
            # pronoun and riso. In a command the one addressed, said first,
            # is the subject.
            reciprocal = next(
                (
                    position
                    for position, index in enumerate(before)
                    if position > first_position and plain(index) == "riso"
                ),
                None,
            )
            if (
                first in singular
                and reciprocal is not None
                and (not command or first == "thia")
            ):
                between = before[first_position + 1 : reciprocal]
                words = [self._word(index) for index in between]
                whole_subject = (
                    not between
                    or plain(between[0]) in {"na", "me", "li", "misa"}
                    or plain(between[0]) in lexicon.prepositions
                    or plain(between[0]) in TEMPORAL_NP_RELATORS
                    or (
                        self._is_time_phrase(words, between[0])
                        and words[-1] in lexicon.calendar_nouns
                    )
                )
                if whole_subject:
                    self._error(
                        "PHS139",
                        f"riso needs a plural subject, and '{first}' is one person; "
                        f"say lo {first} or name both",
                        before[reciprocal],
                    )
        if before and not allow_gap and not command:
            # riso brings no plurality, so its subject shows its own: lo, a
            # count above one, a quantifier, or joined nouns. A bare noun or
            # a singular possessed noun does not take it.
            start = 1 if plain(before[0]) == "si" and len(before) > 1 else 0
            opening = plain(before[start])
            mutual = next(
                (
                    position
                    for position, index in enumerate(before)
                    if position > start and plain(index) == "riso"
                ),
                None,
            )
            if (
                mutual is not None
                and opening not in lexicon.prepositions
                and opening not in TEMPORAL_NP_RELATORS
                and opening != "misa"
            ):
                subject = []
                for index in before[start:mutual]:
                    word = plain(index)
                    if word in {"na", "misa"} or word in lexicon.prepositions:
                        break
                    subject.append(index)
                words = [plain(index) for index in subject]
                if "lea" in words:
                    words = words[len(words) - words[::-1].index("lea"):]
                counted = [word for word in words if word in NUMERAL_DIGITS or word in NUMERAL_SCALES]
                plural = (
                    "lo" in words
                    or any(word in COORDINATORS for word in words)
                    or any(lexicon.pos(word) == "quantifier" for word in words)
                    or len(counted) > 1
                    or any(word not in {"ta", "mu"} for word in counted)
                )
                lone_pronoun = len(subject) == 1 and opening in singular
                if subject and not plural and not lone_pronoun:
                    self._error(
                        "PHS139",
                        "riso needs a subject that is said plural: lo, a count above "
                        "one, a quantifier, or joined nouns",
                        before[mutual],
                    )
            # A feeling that is a noun is felt, not been (canon, States are
            # worn, sensations are felt). The bar is on a person: a pronoun
            # or a name, with or without an opener or a describer between
            # it and the feeling.
            named = {"lo", "ne", "sa", "ni", "le"} | singular
            rest = list(before[:-1])
            if rest and plain(rest[0]) == "si":
                rest = rest[1:]
            person = 0
            while person < len(rest) and (
                rest[person] in self.name_atoms or plain(rest[person]) in named
            ):
                person += 1
            is_person = any(
                index in self.name_atoms or plain(index) in singular
                for index in rest[:person]
            )
            if (
                predicate in PREDICATIVE_VERBS
                and "ka" not in slot1_words
                and plain(before[-1]) in lexicon.felt_nouns
                and is_person
                and all(
                    plain(index) == "na" or describes(index) for index in rest[person:]
                )
            ):
                self._error(
                    "PHS140",
                    f"'{plain(before[-1])}' is felt with phaelo; a person neither is "
                    "nor becomes their feeling",
                    before[-1],
                )

        # misa follows an explicit subject (canon, misa has a fixed place).
        # With an intransitive verb, what stands after misa is the subject
        # unless it is an adjunct: a prepositional phrase, a time phrase, or
        # a manner word.
        if (
            intransitive
            and not allow_gap
            and len(before) > 1
            and plain(before[0]) == "misa"
        ):
            rest = before[1:]
            words = [self._word(index) for index in rest]
            first = plain(rest[0])
            adjunct = (
                first in lexicon.prepositions
                or first in TEMPORAL_NP_RELATORS
                or (
                    self._is_time_phrase(words, rest[0])
                    and words[-1] in lexicon.calendar_nouns
                )
                or all(
                    index not in self.name_atoms
                    and lexicon.pos(self._word(index)) == "adjective"
                    for index in rest
                )
            )
            if not adjunct:
                self._error(
                    "PHS136",
                    "misa follows an explicit subject and does not stand ahead of it",
                    before[0],
                )

        # A relative clause must leave its head a role. With the subject
        # marked by si, an intransitive verb or a marked object leaves none
        # unless a preposition is stranded: one whose object is missing, so
        # that the stack, the verb, na, or another preposition follows it.
        subject_said = any(plain(index) == "si" for index in before)
        causative = "ka" in {self._word(index) for index in slot1_indices}
        object_marked = (
            any(plain(index) == "na" for index in before)
            and not causative
            and predicate not in PREDICATIVE_VERBS
        )
        if (
            allow_gap
            and (intransitive or object_marked)
            and before
            and plain(before[0]) != "na"
            and not subject_said
        ):
            # With no si, the clause still says its own subject when a bare
            # phrase opens it that is not an adjunct: a pronoun, a name, or
            # a noun that does not name a time.
            first = before[0]
            opener = plain(first)
            if opener in {"lo", "ha", "ra"} and len(before) > 1:
                opener = plain(before[1])
                first = before[1]
            subject_said = (
                first in self.name_atoms
                or opener in SUBJECT_PRONOUNS
                or opener in SLOT2_NAME
                or (
                    lexicon.pos(opener) == "noun"
                    and opener not in lexicon.calendar_nouns
                )
            )
        if allow_gap and subject_said:
            marked_object = (
                any(plain(index) == "na" for index in before) and not causative
            )
            stranded = False
            for position, index in enumerate(top_level):
                if plain(index) in lexicon.prepositions:
                    following = (
                        top_level[position + 1]
                        if position + 1 < len(top_level)
                        else predicate_index
                    )
                    if (
                        following == predicate_index
                        or following in slot1_indices
                        or plain(following) == "na"
                    ):
                        stranded = True
            if (intransitive or marked_object) and not stranded:
                self._error(
                    "PHS137",
                    "the relative clause says its own subject and leaves its "
                    "head noun no role",
                    before[0],
                )

    def _refuse_tense(self, indices: Sequence[int], kind: str) -> None:
        """A command and a wish carry no tense (canon, A command carries no tense)."""
        for index in indices:
            if self._word(index) in {"to", "so"}:
                self._error(
                    "PHS125",
                    f"a {kind} carries no tense; a time phrase says when",
                    index,
                )
                return

    def _refuse_modal(self, indices: Sequence[int]) -> None:
        """A command takes no modal (canon, What a command carries)."""
        for index in indices:
            if self.lexicon.slot1_rank.get(self._word(index)) == "modality":
                self._error(
                    "PHS142",
                    "a command takes no modal; permission and need are "
                    "statements with po, ku, or the lila frame",
                    index,
                )
                return

    def _refuse_witnessed_feeling(
        self,
        start: int,
        top_level: Sequence[int],
        slot1_indices: Sequence[int],
        predicate_index: int,
        direct_question: bool,
        allow_gap: bool,
    ) -> None:
        """A feeling of one's own is felt, not witnessed (canon).

        hi names the speaker's source in a statement and the hearer's in a
        question. Inside a frame it names someone else's, so a framed clause
        is left alone.
        """
        witnessed = [index for index in slot1_indices if self._word(index) == "hi"]
        if not witnessed or allow_gap or self._word(predicate_index) != "phaelo":
            return
        if any(opener < start < closer for opener, closer in self.frame_close.items()):
            return
        before = [index for index in top_level if index < slot1_indices[0]]
        if before and self._word(before[0]) == "si":
            before = before[1:]
        if before and self._word(before[0]) == "lo":
            before = before[1:]
        feeler = "thia" if direct_question else "mia"
        if before and self._word(before[0]) == feeler:
            self._error(
                "PHS145",
                "a feeling of one's own is felt, not witnessed; the plain sentence "
                "already speaks at first hand",
                witnessed[0],
            )

    def _refuse_evidential(self, indices: Sequence[int], reason: str) -> None:
        """An evidential gives the source of a claim (canon, Whose source)."""
        for index in indices:
            if self.lexicon.slot1_rank.get(self._word(index)) == "evidentiality":
                self._error(
                    "PHS124",
                    f"an evidential gives the source of a claim, and {reason}",
                    index,
                )
                return

    def _validate_genitives(
        self, start: int, end: int, nested: set[int],
        predicate: int | None = None, stack: Sequence[int] = (),
    ) -> None:
        """A genitive joins two nominals inside one argument.

        An ordinary noun pair can always name a new kind. Only report a
        missing link when a pronoun is forced to share a phrase with a noun.
        """
        limit = end if predicate is None else predicate
        if stack:
            limit = stack[0]
        for i in range(start, end):
            if i in nested or self._plain(i) != "lea":
                continue
            if self.bare_possessors:
                self._error("PHS146", "lea is outside this edition's grammar", i)
                continue
            left = self._plain(i - 1) if i > start else None
            owner = i > start and (
                i - 1 in self.name_atoms or left in SLOT2_DEIXIS
                or left in COMPLEMENT_CLOSERS or i - 1 in nested
                or self.lexicon.is_nominal(left)
            )
            j = i + 1
            while j < limit and self._word(j) in SLOT2_WORDS - SLOT2_OBJECT - SLOT2_SUBJECT:
                j += 1
            head = j < limit and (
                j in self.name_atoms or self.lexicon.is_nominal(self._word(j))
                or self._word(j) in {"whu", "sha", "she", "tha", "phe"}
                or self._word(j) in self.lexicon.quantifiers
                or self.lexicon.pos(self._word(j)) == "numeral"
            )
            if not owner or not head:
                self._error("PHS146", "lea needs a possessor and a following nominal in the same phrase", i)

        if self.bare_possessors:
            return
        # In a marked object there is no second argument left. An
        # intransitive predicate likewise leaves no direct object.
        verb = self._plain(predicate)
        causative = any(self._word(i) == "ka" for i in stack)
        marked_object = any(
            i not in nested and self._plain(i) in SLOT2_OBJECT for i in range(start, limit)
        )
        single = predicate is None or (not causative and (
            self.lexicon.valency(verb) == "intransitive" or marked_object
        ))
        for i in range(start, limit - 1):
            if i in nested or i + 1 in nested:
                continue
            word = self._plain(i)
            if word in SLOT2_OBJECT:
                single = True
            elif word in self.lexicon.prepositions or word in ADVERBIAL_RELATORS:
                single = False
            elif word in self.lexicon.pronouns:
                following = self._plain(i + 1)
                # Adjacent personal pronouns already fill both roles in
                # an ordinary transitive clause. A causative may have three.
                second = (not causative and i > start and i - 1 not in nested
                          and self._plain(i - 1) in self.lexicon.pronouns)
                if self.lexicon.pos(following) not in {"noun", "verb"}:
                    continue
                if following in self.lexicon.calendar_nouns:
                    continue
                # With a quality or place as complement, the preceding
                # noun belongs to the subject (my dog is good / at home).
                copular_subject = (
                    verb in {"nai", "kelu"} and not causative and i + 2 < limit
                    and (self._plain(i + 2) in self.lexicon.prepositions
                         or (i + 3 == limit and self.lexicon.pos(self._plain(i + 2)) == "adjective"))
                )
                if single or second or copular_subject:
                    self._error("PHS147", "a pronoun modifying a noun needs lea", i)

    def _validate_object_particle(
        self,
        start: int,
        predicate_index: int,
        slot1_indices: Sequence[int],
        nested: set[int],
        allow_gap: bool = False,
    ) -> None:
        """na opens the direct object, or the complement of nai or kelu, and the phrase runs to the verb group."""
        marks = [
            index
            for index in range(start, predicate_index)
            if index not in nested
            and index not in self.name_atoms
            and self._word(index) in SLOT2_OBJECT
        ]
        if not marks:
            return
        if len(marks) > 1:
            self._error(
                "PHS118",
                "a clause has one direct object, so na stands once",
                marks[1],
            )
        mark = marks[0]
        boundary = slot1_indices[0] if slot1_indices else predicate_index
        # Before nai or kelu the phrase na opens is the complement, and the
        # same edge rules hold: canon, "na opens the object", extended 2026-12-07.
        voices = {self._word(index) for index in slot1_indices}
        # A plain passive has made its object the subject. Under se ka the
        # one made to act is the subject, and the caused verb's own object
        # or complement is still what na opens.
        if "se" in voices and "ka" not in voices:
            self._error(
                "PHS119",
                "a passive clause has no direct object for na to open",
                mark,
            )
            return
        if mark >= boundary:
            self._error(
                "PHS118",
                "na opens the object or complement phrase, which stands before the Slot 1 stack",
                mark,
            )
            return
        previous = mark - 1
        while previous >= start and previous in nested:
            previous -= 1
        if (
            previous >= start
            and self._word(previous) in self.lexicon.prepositions
            and not allow_gap
        ):
            # In a relative clause the preposition's object may be the gap
            # (canon, Oblique relative gaps), and na then opens the object
            # that follows: whu mia roe na wholea kati kiru.
            self._error(
                "PHS118",
                "na opens the direct object, never the object of a preposition",
                mark,
            )
        object_words = [
            index
            for index in range(mark + 1, boundary)
            if index not in nested and self._word(index) != "."
        ]
        phrase_words = list(object_words)
        while phrase_words and self._word(phrase_words[-1]) in SLOT2_DEGREE:
            # A degree word directly before the verb measures the verb.
            phrase_words.pop()
        lone_deictic = bool(phrase_words) and self._word(phrase_words[-1]) in SLOT2_DEIXIS
        if not any(
            index in self.name_atoms or self.lexicon.is_nominal(self._word(index))
            for index in object_words
        ) and not lone_deictic and not any(
            mark < opener < boundary for opener in self.frame_close
        ) and not any(
            self._word(index) == "whu"
            for index in range(mark + 1, boundary)
        ):
            self._error("PHS118", "na needs an object or complement phrase after it", mark)
        for index in object_words:
            word = self._word(index)
            if index in self.name_atoms:
                continue
            if (
                word in self.lexicon.prepositions
                or word in TEMPORAL_NP_RELATORS
                or word in {"misa", "wheno", "kua", "thela"}
            ):
                self._error(
                    "PHS118",
                    f"everything from na to the verb is one phrase; the adjunct opened by "
                    f"'{word}' stands before na",
                    index,
                )
                break

    def _validate_subject_particle(
        self,
        start: int,
        predicate_index: int,
        slot1_indices: Sequence[int],
        nested: set[int],
        command: bool,
    ) -> None:
        """si opens the subject, which is the first phrase of its clause."""
        marks = [
            index
            for index in range(start, predicate_index)
            if index not in nested
            and index not in self.name_atoms
            and self._word(index) in SLOT2_SUBJECT
        ]
        if not marks:
            return
        if len(marks) > 1:
            self._error(
                "PHS122",
                "a clause has one subject, so si stands once",
                marks[1],
            )
        mark = marks[0]
        if command:
            self._error(
                "PHS123",
                "a command leaves its subject unsaid, so it has no subject for si to open",
                mark,
            )
            return
        if mark != start:
            self._error(
                "PHS122",
                "si opens the subject, which is the first phrase of its clause; "
                "nothing of the clause stands before it",
                mark,
            )
            return
        stops = [predicate_index, *slot1_indices]
        stops += [
            index
            for index in range(mark + 1, predicate_index)
            if index not in nested
            and index not in self.name_atoms
            and (
                self._word(index) in SLOT2_OBJECT
                or self._word(index) in self.lexicon.prepositions
            )
        ]
        boundary = min(stops)
        subject_words = [
            index
            for index in range(mark + 1, boundary)
            if index not in nested and self._word(index) != "."
        ]
        lone_deictic = bool(subject_words) and self._word(subject_words[-1]) in SLOT2_DEIXIS
        if not any(
            index in self.name_atoms or self.lexicon.is_nominal(self._word(index))
            for index in subject_words
        ) and not lone_deictic and not any(
            mark < opener < boundary for opener in self.frame_close
        ) and not any(
            self._word(index) == "whu" for index in range(mark + 1, boundary)
        ):
            self._error("PHS122", "si needs a subject phrase after it", mark)

    def _validate_predicative_order(
        self,
        start: int,
        predicate_index: int,
        slot1_indices: Sequence[int],
        nested: set[int],
    ) -> None:
        predicate = self._word(predicate_index)
        if predicate not in PREDICATIVE_VERBS:
            return
        boundary = slot1_indices[0] if slot1_indices else predicate_index
        material = [
            index
            for index in range(start, boundary)
            if index not in nested
            and (
                self._word(index) not in SLOT2_WORDS
                or self._word(index) in {"ha", "ra"}
            )
            and self._word(index) not in COORDINATORS
        ]
        if not material:
            self._error(
                "PHS105",
                f"'{predicate}' needs a predicative complement before its particle stack",
                predicate_index,
            )

    def _validate_slot2_and_quantity(
        self, start: int, end: int, nested: set[int]
    ) -> None:
        indices = [
            index
            for index in range(start, end)
            if index not in nested and self._word(index) != "."
        ]
        position = 0
        while position < len(indices):
            index = indices[position]
            word = self._word(index)
            if word == "ne" or word in {"sa", "ni", "le"}:
                position += 1
                continue
            if word not in SLOT2_WORDS:
                position += 1
                continue
            run = []
            while (
                position < len(indices)
                and self._word(indices[position]) in SLOT2_WORDS
                and (not run or indices[position] == run[-1] + 1)
            ):
                run.append(indices[position])
                position += 1
            target = (
                indices[position]
                if (
                    position < len(indices)
                    and indices[position] == run[-1] + 1
                )
                else None
            )
            self._validate_slot2_run(run, target)

        self._validate_quantity_strategies(indices)

    def _validate_slot2_run(self, run: Sequence[int], target: int | None) -> None:
        if not run:
            return
        words = [self._word(index) for index in run]
        # A deictic standing alone is a whole phrase. A Slot 2 word of its own
        # rank or wider cannot nest inside it, so it opens the next phrase:
        # ha na lopia nila, ha ra nila, ra we lopia nila.
        if (
            len(words) > 1
            and words[0] in SLOT2_DEIXIS
            and words[1] in SLOT2_OBJECT | SLOT2_SUBJECT | SLOT2_OUTER | SLOT2_DEIXIS
        ):
            self._validate_slot2_run(run[1:], target)
            return
        # na, si, me, and li stand at the outer edge of the phrase they open,
        # and that phrase may be the bare plural: na lo ha, me lo ra.
        lead = 0
        while lead < len(words) and words[lead] in (
            SLOT2_OBJECT | SLOT2_SUBJECT | SLOT2_OUTER
        ):
            lead += 1
        if lead and words[lead : lead + 2] in (["lo", "ha"], ["lo", "ra"]):
            for earlier, later in zip(run[:lead], run[1:lead]):
                if SLOT2_RANK[self._word(later)] < SLOT2_RANK[self._word(earlier)]:
                    self._error(
                        "PHS111",
                        "Slot 2 nesting is na > me/li > ha/ra > quantity > ko > degree > target",
                        later,
                    )
            outer = [index for index in run[:lead] if self._word(index) in SLOT2_OUTER]
            if len(outer) > 1:
                self._error(
                    "PHS112",
                    "only one additive/restrictive particle may modify the same target",
                    outer[1],
                )
            self._validate_slot2_run(run[lead:], target)
            return
        if words in (["lo", "ha"], ["lo", "ra"]):
            # The bare plural stands in any noun position. Only material it
            # could be taken to modify shows the order is wrong.
            if target is None or self.lexicon.pos(self._word(target)) not in {
                "noun", "adjective", "numeral", "quantifier", "classifier"
            }:
                return
            if self.lexicon.pos(self._word(target)) == "adjective":
                # these are beautiful, these come quickly: a descriptor with
                # no noun after it is a complement or a manner word, and the
                # bare plural stands whole before it.
                after = target + 1
                while after < len(self.tokens) and self.lexicon.pos(
                    self._word(after)
                ) == "adjective":
                    after += 1
                if after >= len(self.tokens) or self.lexicon.pos(
                    self._word(after)
                ) != "noun":
                    return
            self._error(
                "PHS111",
                "lo ha and lo ra are bare plural pronouns; a following noun takes ha lo or ra lo",
                run[1],
            )
            return
        if words[:2] in (["lo", "ha"], ["lo", "ra"]):
            self._validate_slot2_run(run[2:], target)
            return
        if target is None:
            self._error(
                "PHS110",
                f"Slot 2 particle '{words[-1]}' needs material to modify",
                run[-1],
            )
            return

        target_word = self._word(target)
        target_pos = self.lexicon.pos(target_word)
        if any(word in {"ne", "sa", "ni", "le"} for word in words):
            return

        for offset in range(len(words) - 1):
            # ko mo would differ from the superlative mo ko by order alone
            # (canon, The superlative).
            if words[offset : offset + 2] == ["ko", "mo"] or words[
                offset : offset + 3
            ] in (["ko", "ru", "mo"], ["ko", "la", "mo"]):
                self._error(
                    "PHS126",
                    "ko does not stand before a comparison; the superlative "
                    "is mo ko, and focus goes on the thing compared",
                    run[offset],
                )

        normalized = []
        offset = 0
        while offset < len(words):
            if words[offset : offset + 2] == ["mo", "ko"]:
                normalized.append((3, "mo ko", run[offset]))
                offset += 2
            else:
                normalized.append((SLOT2_RANK[words[offset]], words[offset], run[offset]))
                offset += 1
        for previous, current in zip(normalized, normalized[1:]):
            if current[0] < previous[0]:
                self._error(
                    "PHS111",
                    "Slot 2 nesting is na > me/li > ha/ra > quantity > ko > degree > target",
                    current[2],
                )

        groups = (
            (SLOT2_OUTER, "additive/restrictive"),
            (SLOT2_DEIXIS, "deictic"),
            (SLOT2_DEGREE, "degree"),
        )
        for group, label in groups:
            members = [index for index in run if self._word(index) in group]
            if label == "degree" and words.count("mo") == 1 and "ko" in words:
                members = [index for index in members if self._word(index) != "mo"]
            if label == "degree":
                # ru mo and la mo are fixed pairs: the degree of a comparison
                # (canon, Slot 2 nests). No other degree word stands with mo.
                members = [
                    index
                    for index in members
                    if not (
                        self._word(index) == "mo"
                        and index - 1 in run
                        and self._word(index - 1) in {"ru", "la"}
                    )
                ]
            if len(members) > 1:
                self._error(
                    "PHS112",
                    f"only one {label} particle may modify the same target",
                    members[1],
                )

        degree_words = [word for word in words if word in SLOT2_DEGREE]
        if degree_words and target_pos == "particle":
            if words != ["mo", "ko"]:
                self._error(
                    "PHS113",
                    f"degree particle '{degree_words[0]}' must precede "
                    f"gradable content, not Slot 1 '{target_word}'",
                    run[words.index(degree_words[0])],
                )
        if "nu" in words:
            nu_index = words.index("nu")
            following = words[nu_index + 1 :]
            if not following and target_word not in NUMERAL_COEFFICIENTS:
                self._error(
                    "PHS114",
                    "nu must precede a positive exact numeral",
                    run[nu_index],
                )

    def _validate_quantity_strategies(self, indices: Sequence[int]) -> None:
        for position, index in enumerate(indices):
            word = self._word(index)
            if word not in {"lo", *self.lexicon.quantifiers, *NUMERAL_DIGITS, "ria"}:
                continue
            phrase = [word]
            offset = position + 1
            numeral_end = None
            if word in NUMERAL_DIGITS:
                numeral_words = [
                    self._word(other)
                    for other in indices[position : min(len(indices), position + 12)]
                ]
                numeral_end = self._parse_numeral(numeral_words, 0)
                phrase = numeral_words[: max(numeral_end, 1)]
                offset = position + max(numeral_end, 1)
            while offset < len(indices):
                if indices[offset] != indices[offset - 1] + 1:
                    break
                candidate = self._word(indices[offset])
                if (
                    candidate in self.lexicon.prepositions
                    or candidate in self.lexicon.slot1_words
                    or candidate in COORDINATORS
                ):
                    break
                phrase.append(candidate)
                offset += 1
                if self.lexicon.is_nominal(candidate):
                    break
            strategies = 0
            strategies += int("lo" in phrase)
            strategies += int(any(item in self.lexicon.quantifiers for item in phrase))
            strategies += int(any(item in NUMERAL_DIGITS for item in phrase))
            strategies += int("ria" in phrase)
            doubled_lo = phrase.count("lo") > 1
            if doubled_lo or strategies > 1:
                message = (
                    "lo cannot be doubled within one noun phrase"
                    if doubled_lo
                    else "lo, a numeral, a quantifier, and ria are alternative "
                    "quantity strategies"
                )
                self._error(
                    "PHS115",
                    message,
                    index,
                )
            if any(item in self.lexicon.quantifiers for item in phrase) and any(
                item in self.lexicon.classifiers for item in phrase
            ):
                self._error(
                    "PHS116",
                    "ordinary quantifiers do not take classifiers",
                    index,
                )
            if word in NUMERAL_DIGITS:
                if numeral_end == 0:
                    self._error("PHS117", "malformed exact numeral", index)

    def _parse_numeral(self, words: Sequence[str], start: int) -> int:
        if start >= len(words):
            return 0
        if words[start] == "mu":
            return 1
        if words[start] not in NUMERAL_COEFFICIENTS:
            return 0
        position = start
        previous_scale = 5
        used_scale = False
        while position + 1 < len(words):
            coefficient = words[position]
            scale = words[position + 1]
            if coefficient not in NUMERAL_COEFFICIENTS or scale not in NUMERAL_SCALES:
                break
            rank = NUMERAL_SCALES[scale]
            if rank >= previous_scale:
                return 0
            previous_scale = rank
            used_scale = True
            position += 2
        if position < len(words) and words[position] in NUMERAL_COEFFICIENTS:
            position += 1
        return position - start if used_scale or position == start + 1 else 0

    def _validate_prepositions(
        self,
        start: int,
        end: int,
        predicate_index: int,
        slot1_indices: Sequence[int],
        nested: set[int],
        allow_gap: bool,
    ) -> None:
        boundary = slot1_indices[0] if slot1_indices else predicate_index
        dangling = []
        for index in range(start, boundary):
            if index in nested or self._word(index) not in self.lexicon.prepositions:
                continue
            next_index = self._next_visible(index + 1, boundary, nested)
            if (
                next_index is None
                or self._word(next_index) in self.lexicon.slot1_words
                or (allow_gap and self._word(next_index) in SLOT2_OBJECT)
            ):
                dangling.append(index)
                continue
        if dangling:
            if allow_gap and len(dangling) == 1:
                return
            for index in dangling:
                self._error(
                    "PHS121",
                    f"preposition '{self._word(index)}' needs an object "
                    "before the predicate stack",
                    index,
                )

    def _collect_advisories(self, tree: SyntaxNode) -> list[Diagnostic]:
        """Review points on an accepted parse.

        A sentence with an advisory is grammatical under at least one reading.
        The parser cannot tell a quality noun used as an object from a manner
        word, or a possessed subject from a subject followed by its object. Each advisory names the reading that would
        break canon's order and leaves the judgement to a person.
        """
        found: list[Diagnostic] = []

        def visit(node: SyntaxNode, gapped: bool, command: bool = False) -> None:
            if node.kind == "clause" and any(
                child.kind == "sentence-frame" and child.value == "no"
                for child in node.children
            ):
                command = True
            if node.kind == "core-clause":
                found.extend(self._advise_core_clause(node, gapped, command))
                for child in node.children:
                    visit(child, False)
                return
            if node.kind == "adverbial-nominal" and node.children and not command:
                fronted = self._advise_fronted_time_phrase(node)
                if fronted is not None:
                    found.append(fronted)
            if node.kind == "realis-conditional" and len(node.children) == 2:
                past = self._advise_past_condition(node)
                if past is not None:
                    found.append(past)
            inside_relative = gapped or node.kind == "relative-phrase"
            for position, child in enumerate(node.children):
                # A command frames its main clause and the halves of a
                # coordination, and not a dependent clause before them.
                dependent = (
                    node.kind == "adverbial-clause"
                    and len(node.children) == 2
                    and position == 0
                )
                visit(child, inside_relative, command and not dependent)

        visit(tree, False)
        for opener, closer in self.frame_close.items():
            if self._word(opener) == "sha" and self._word(closer - 1) == ".":
                found.append(
                    Diagnostic(
                        ADVISORY_QUOTE_PERIOD,
                        "a period stands between this word and sho; the closer "
                        "follows the last quoted word directly",
                        max(closer - 2, opener),
                    )
                )
        # No word stands beside itself (canon). Within a sentence, a word
        # directly after the same word is a fault with no second reading.
        for index in range(1, len(self.tokens)):
            word = self._word(index)
            if word != "." and word == self._word(index - 1):
                found.append(
                    Diagnostic(
                        ADVISORY_REPEATED_WORD,
                        f"'{word}' stands directly beside itself; an opener (si, na, te), "
                        "miso or hia, a kinship word, or a recast sentence keeps the two apart",
                        index,
                    )
                )
        # A relative clause stands first among a noun's describers (canon),
        # so an adjective directly before whu is a noun in its own right or
        # is out of place. And a joiner joins whole phrases, so two
        # adjectives joined before a noun are a quality and a described
        # noun, where two describers of one noun stack with no joiner.
        pos = self.lexicon.pos
        for index in range(len(self.tokens) - 1):
            word = self._word(index)
            if pos(word) != "adjective":
                continue
            if self._word(index + 1) == "whu":
                found.append(
                    Diagnostic(
                        ADVISORY_DESCRIBER_BEFORE_CLAUSE,
                        f"'{word}' stands directly before whu; a noun's relative clause "
                        "comes first, then its adjectives, then the noun",
                        index,
                    )
                )
            if self._word(index + 1) in COORDINATORS:
                cursor = index + 2
                while cursor < len(self.tokens) and self._word(cursor) in DEGREE_WORDS:
                    cursor += 1
                if (
                    cursor + 1 < len(self.tokens)
                    and pos(self._word(cursor)) == "adjective"
                    and pos(self._word(cursor + 1)) == "noun"
                ):
                    found.append(
                        Diagnostic(
                            ADVISORY_JOINED_DESCRIBERS,
                            f"'{word}' is joined to a described noun and stands alone as a "
                            "quality; two describers of one noun stack with no joiner",
                            index,
                        )
                    )
        return self._deduplicate(sorted(found, key=lambda item: item.token_index))

    def _advise_core_clause(
        self, node: SyntaxNode, gapped: bool, command: bool = False
    ) -> list[Diagnostic]:
        start, end = node.start, node.end
        predicate_index = end - 1
        predicative = self._word(predicate_index) in PREDICATIVE_VERBS
        nested = self._nested_mask(start, end)
        for child in node.children:
            if child.kind == "relative-phrase" and child.children:
                nested.update(range(child.start + 1, child.children[0].end))
        top_level = [
            index
            for index in range(start, predicate_index)
            if index not in nested and self._word(index) != "."
        ]
        slot1_indices = [
            index for index in top_level if self._word(index) in self.lexicon.slot1_words
        ]
        boundary = slot1_indices[0] if slot1_indices else predicate_index
        advisories = []
        object_on_intransitive = self._advise_intransitive_object(
            predicate_index, top_level, slot1_indices
        )
        if object_on_intransitive is not None:
            advisories.append(object_on_intransitive)
        if slot1_indices and not predicative:
            manner = self._advise_manner(start, boundary, nested, predicate_index)
            if manner is not None:
                advisories.append(manner)
        if not gapped:
            before = [index for index in top_level if index < boundary]
            order = None if predicative else self._advise_adjunct_order(start, before)
            if order is None and not predicative:
                order = self._advise_marked_object_order(before)
            if order is not None:
                advisories.append(order)
            # A command's subject is the one addressed, so a phrase that
            # opens it stands before no subject.
            fronted = None if command else self._advise_fronted_phrase(start, before)
            if fronted is not None:
                advisories.append(fronted)
        return advisories

    def _advise_intransitive_object(
        self,
        predicate_index: int,
        top_level: Sequence[int],
        slot1_indices: Sequence[int],
    ) -> Diagnostic | None:
        """Flag na or passive se on a verb whose entry gives it no object.

        An intransitive verb takes an object only through causative ka. The
        entry may be what is wrong, so this advises and does not reject.
        """
        predicate = self._word(predicate_index)
        if self.lexicon.valency(predicate) != "intransitive":
            return None
        slot1 = {self._word(index) for index in slot1_indices}
        if "ka" in slot1:
            return None
        mark = next(
            (
                index
                for index in top_level
                if index not in self.name_atoms and self._word(index) in SLOT2_OBJECT
            ),
            None,
        )
        if mark is not None:
            return Diagnostic(
                ADVISORY_INTRANSITIVE_OBJECT,
                f"'{predicate}' is entered as intransitive, so it takes an object only "
                "with ka; either the clause or the entry's valency needs a look",
                mark,
            )
        boundary = slot1_indices[0] if slot1_indices else predicate_index
        before = [index for index in top_level if index < boundary]
        for position in range(1, len(before)):
            index, previous = before[position], before[position - 1]
            if index in self.name_atoms or previous in self.name_atoms:
                continue
            in_adjunct = any(
                self._word(earlier) in self.lexicon.prepositions
                for earlier in before[:position]
                if earlier not in self.name_atoms
            )
            if (
                not in_adjunct
                and self.lexicon.pos(self._word(index)) == "pronoun"
                and self._word(index) not in {"miso", "riso"}
                and self.lexicon.pos(self._word(previous)) in {"noun", "pronoun"}
            ):
                return Diagnostic(
                    ADVISORY_INTRANSITIVE_OBJECT,
                    f"'{predicate}' is entered as intransitive, and a second bare "
                    "phrase stands before it; it takes an object only with ka",
                    index,
                )
        if "se" in slot1:
            passive = next(index for index in slot1_indices if self._word(index) == "se")
            return Diagnostic(
                ADVISORY_INTRANSITIVE_OBJECT,
                f"'{predicate}' is entered as intransitive, so it has no object for "
                "the passive to promote; either the clause or the entry needs a look",
                passive,
            )
        return None

    def _advise_past_condition(self, node: SyntaxNode) -> Diagnostic | None:
        """Flag a lu condition whose two sentences are past with no habit marked.

        lu states an open condition or, with ro, a habit. One past occasion,
        the English "when", takes pheo or whau.
        """
        condition, consequence = node.children

        def top_level_words(part: SyntaxNode) -> list[str]:
            return [
                self._word(index)
                for index in self._top_level_indices(part.start, part.end)
            ]

        condition_words = top_level_words(condition)
        consequence_words = top_level_words(consequence)
        if "to" not in condition_words or "to" not in consequence_words:
            return None
        if "ro" in condition_words or "ro" in consequence_words:
            return None
        return Diagnostic(
            ADVISORY_PAST_CONDITION,
            "this lu condition and its consequence are both past and neither "
            "carries ro; lu states an open condition or a habit, and one past "
            "occasion takes pheo or whau",
            node.start,
        )

    def _opens_with_subject(self, words: Sequence[str]) -> bool:
        if not words:
            return False
        if words[0] in SUBJECT_PRONOUNS or words[0] == "ne":
            return True
        return len(words) > 1 and words[0] == "lo" and words[1] in SUBJECT_PRONOUNS

    def _advise_fronted_time_phrase(self, node: SyntaxNode) -> Diagnostic | None:
        """Flag a pheo or phoe time phrase that opens a sentence before its subject."""
        if node.value not in TEMPORAL_NP_RELATORS:
            return None
        first = self._word(node.children[0].start)
        opens_with_noun_phrase = (
            first in SLOT2_WORDS
            or first in self.lexicon.quantifiers
            or self.lexicon.pos(first) in {"noun", "pronoun", "adjective", "numeral"}
        )
        if not opens_with_noun_phrase:
            return None
        return Diagnostic(
            ADVISORY_FRONTED_ADJUNCT,
            f"the time phrase opened by '{node.value}' stands before the noun "
            "phrase that follows it; if that phrase is the subject, the time "
            "phrase belongs after it",
            node.start,
        )

    def _advise_fronted_phrase(
        self, start: int, before: Sequence[int]
    ) -> Diagnostic | None:
        """Flag a prepositional phrase that opens a clause before its subject."""
        if len(before) < 3 or before[0] != start:
            return None
        if self._word(start) not in self.lexicon.prepositions:
            return None
        for position in range(2, len(before)):
            index = before[position]
            previous = self._word(before[position - 1])
            if previous in self.lexicon.prepositions or previous in COORDINATORS:
                continue
            words = [self._word(item) for item in before[position : position + 2]]
            # A noun after a time noun may be the subject (tei norawhi lopia
            # whilie). A second time noun belongs to the phrase (mia lopia
            # thimu, my childhood), and a time noun here is one that names a
            # time and not a person.
            after_time_noun = (
                previous in self.lexicon.calendar_nouns
                and before[position] not in self.name_atoms
                and self.lexicon.pos(words[0]) == "noun"
                and words[0] not in self.lexicon.calendar_nouns
            )
            if previous == "lo" or not (
                self._opens_with_subject(words) or after_time_noun
            ):
                continue
            return Diagnostic(
                ADVISORY_FRONTED_ADJUNCT,
                f"the phrase opened by '{self._word(start)}' stands before the "
                f"subject '{words[0] if words[0] != 'lo' else ' '.join(words)}'; "
                "an adjunct that is not a clause follows an explicit subject",
                start,
            )
        return None

    def _advise_manner(
        self, start: int, stack_start: int, nested: set[int], predicate_index: int
    ) -> Diagnostic | None:
        """Flag an adjective that stands directly before the Slot 1 stack."""
        index = stack_start - 1
        if index < start or index in nested or index in self.name_atoms:
            return None
        word = self._word(index)
        if self.lexicon.pos(word) != "adjective":
            return None
        # A registered phrase whose first word is the verb's object keeps its
        # order around the stack: 'sileta kerui to loa' (canon, D235).
        if (word, self._word(predicate_index)) in FIXED_OBJECT_PHRASES:
            return None
        # The verb opener is said for this purpose: a speaker who puts te after
        # the adjective has placed it outside the verb phrase by choice.
        if self._word(stack_start) == VERB_OPENER:
            return None

        # A word that marks a noun phrase settles the reading: the adjective is
        # a quality noun, so there is nothing to review.
        if any(
            self._word(earlier) in SLOT2_OBJECT
            for earlier in range(start, index)
            if earlier not in nested and earlier not in self.name_atoms
        ):
            return None
        marker_index = index - 1
        while (
            marker_index >= start
            and self._word(marker_index) in SLOT2_DEGREE | SLOT2_FOCUS
        ):
            marker_index -= 1
        if marker_index >= start and marker_index not in nested:
            marker = self._word(marker_index)
            if (
                marker in self.lexicon.prepositions
                or marker in self.lexicon.quantifiers
                or marker in self.lexicon.classifiers
                or marker == "lo"
                or self.lexicon.pos(marker) == "numeral"
            ):
                return None
            if (
                marker in COORDINATORS
                and marker_index > start
                and self.lexicon.pos(self._word(marker_index - 1)) == "noun"
            ):
                return None
        return Diagnostic(
            ADVISORY_MANNER,
            f"adjective '{word}' stands directly before the Slot 1 stack; a manner or "
            "depictive word belongs inside it, directly before the verb. The order "
            f"stands only if '{word}' is a quality noun serving as the verb's object",
            index,
        )

    def _advise_adjunct_order(
        self, start: int, before: Sequence[int]
    ) -> Diagnostic | None:
        """Flag a noun between a clause-initial subject pronoun and an adjunct."""
        if not before or before[0] != start:
            return None
        words = [self._word(index) for index in before]
        if words[0] in SUBJECT_PRONOUNS:
            subject_end = 1
        elif len(words) > 1 and words[0] == "lo" and words[1] in SUBJECT_PRONOUNS:
            subject_end = 2
        else:
            return None
        adjunct = next(
            (
                position
                for position in range(subject_end, len(words))
                if words[position] in self.lexicon.prepositions
                or words[position] in TEMPORAL_NP_RELATORS
            ),
            None,
        )
        if adjunct is None or adjunct == subject_end:
            return None
        if words[subject_end] == "lea" or words[subject_end] in COORDINATORS:
            return None
        nominal = [
            index
            for index in before[subject_end:adjunct]
            if index in self.name_atoms
            or self.lexicon.pos(self._word(index))
            in {"noun", "verb", "adjective", "pronoun"}
        ]
        if not nominal:
            return None
        index = nominal[-1]
        if self._word(index) in self.lexicon.temporal_nouns:
            # A bare time phrase is an adjunct too, not an object out of place.
            return None
        subject = " ".join(words[:subject_end])
        return Diagnostic(
            ADVISORY_ADJUNCT_ORDER,
            f"'{self._word(index)}' stands between subject '{subject}' and the phrase "
            f"opened by '{words[adjunct]}'; a direct object follows its adjuncts "
            "(S PP O V). The order stands only if the words before the phrase form "
            "one subject",
            index,
        )

    def _advise_marked_object_order(self, before: Sequence[int]) -> Diagnostic | None:
        """Flag a phrase that is marked as new and stands before an adjunct.

        After a noun subject a bare noun proves nothing, since the two can
        form a compound, so this check looks only where the grammar
        itself opens a phrase: at na, or at a numeral, quantifier, lo, ha, or
        ra standing directly after a content word, since those particles come
        before their noun and cannot follow it inside one phrase. A phrase
        opened so, that is not a time phrase, standing before a prepositional
        phrase suggests an object before its adjunct (S PP O V). A linked
        possessor ends in lea, which does not count as a head here.
        """
        words = [self._word(index) for index in before]
        if not words or words[0] in self.lexicon.prepositions or words[0] in TEMPORAL_NP_RELATORS:
            return None
        # A dependent clause before the main one is read on its own.
        if any(word in {"lila", "lao", "shai", "whau"} for word in words):
            return None
        openers = (
            NUMERAL_DIGITS
            | frozenset(NUMERAL_SCALES)
            | self.lexicon.quantifiers
            | frozenset({"lo", "ha", "ra"})
        )
        # A verb before the particle may be the last word of a clause that
        # ends there, so only a noun, a name, or an adjective counts as a head.
        heads = {"noun", "adjective"}
        segments: list[tuple[str, int, int]] = []  # (kind, first, last) positions in words
        kind, first = ("object" if words[0] == "na" else "subject"), 0
        for position in range(1, len(words)):
            word = words[position]
            previous = before[position - 1]
            after_head = self._word(previous) not in NUMERAL_SCALES and (
                previous in self.name_atoms
                or self.lexicon.pos(self._word(previous)) in heads
            )
            if word in self.lexicon.prepositions or word in TEMPORAL_NP_RELATORS:
                new_kind = "adjunct"
            elif word == "na":
                new_kind = "object"
            elif word in openers and after_head:
                new_kind = "phrase"
            else:
                continue
            segments.append((kind, first, position - 1))
            kind, first = new_kind, position
        segments.append((kind, first, len(words) - 1))
        for number, (kind, first, last) in enumerate(segments):
            if kind not in {"object", "phrase"}:
                continue
            if not any(later[0] == "adjunct" for later in segments[number + 1:]):
                continue
            nominal = [
                before[position]
                for position in range(first, last + 1)
                if before[position] in self.name_atoms
                or self.lexicon.pos(words[position]) in {"noun", "verb", "adjective", "pronoun"}
            ]
            if not nominal or self._word(nominal[-1]) in self.lexicon.temporal_nouns:
                continue
            adjunct = next(later for later in segments[number + 1:] if later[0] == "adjunct")
            index = nominal[-1]
            return Diagnostic(
                ADVISORY_ADJUNCT_ORDER,
                f"the phrase ending at '{self._word(index)}' stands before the phrase opened by "
                f"'{words[adjunct[1]]}'; a direct object follows its adjuncts (S PP O V)",
                index,
            )
        return None

    def _is_licensed_fragment(self, start: int, end: int) -> bool:
        words = self._words(start, end)
        if not words:
            return False
        if len(words) == 1 and words[0] in self.lexicon.quantifiers:
            return True
        # lo ha and lo ra stand alone as noun phrases (canon).
        if words in (["lo", "ha"], ["lo", "ra"]):
            return True
        # Quoted words that name their nouns, joined as nouns are.
        parts = []
        part_start = start
        for index in self._top_level_indices(start, end):
            if self._word(index) in COORDINATORS:
                parts.append((part_start, index))
                part_start = index + 1
        parts.append((part_start, end))
        if all(
            part_end > part_begin and self._quoted_noun_fragment(part_begin, part_end)
            for part_begin, part_end in parts
        ):
            return True
        if any(word in self.lexicon.slot1_words for word in words):
            return False
        if any(word in COMPLEMENT_PAIRS or word in COMPLEMENT_CLOSERS for word in words):
            return False
        if self.lexicon.pos(words[-1]) == "verb" and words[-2:-1] != ["lea"]:
            return False
        # A verb immediately following lea heads an event noun. This
        # reading is available only when fragments are permitted.
        return self._valid_nominal_span(start, end)

    def _quoted_noun_fragment(self, start: int, end: int) -> bool:
        """A quotation directly before the noun it names, as a phrase alone.

        Canon prints `sha lumeo sho phelui` (the word "lumeo") as a noun
        phrase. Describers may stand before the opener, and what follows
        the closer is a nominal span that ends in a noun."""
        for opener in range(start, end):
            word = self._word(opener)
            if word in QUOTE_OPENERS:
                closer = self.frame_close.get(opener)
                if closer is None or closer >= end - 1:
                    return False
                outside = self._words(start, opener) + self._words(closer + 1, end)
                if any(
                    other in self.lexicon.slot1_words
                    or other in COMPLEMENT_PAIRS
                    or other in COMPLEMENT_CLOSERS
                    for other in outside
                ):
                    return False
                # The frame stands directly before the noun it names; a
                # describer of that noun stands before the opener.
                return (
                    closer + 2 == end
                    and closer + 1 not in self.name_atoms
                    and self.lexicon.pos(self._word(end - 1)) == "noun"
                )
            if word in COMPLEMENT_PAIRS:
                return False
        return False

    def _valid_nominal_span(self, start: int, end: int) -> bool:
        if start >= end:
            return False
        words = self._words(start, end)
        if "." in words or words[0] == "lea" or words[-1] == "lea":
            return False
        if words[0] == "ne":
            atom_index = 2 if len(words) > 1 and words[1] in {"sa", "ni", "le"} else 1
            return atom_index < len(words) and not self.lexicon.name_errors(words[atom_index])
        if words[0] in {"sa", "ni", "le"}:
            return len(words) > 1 and not self.lexicon.name_errors(words[1])
        return any(self.lexicon.is_nominal(word) for word in words)

    def _top_level_indices(self, start: int, end: int) -> Iterator[int]:
        index = start
        while index < end:
            yield index
            if index in self.frame_close:
                index = self.frame_close[index] + 1
            else:
                index += 1

    def _inside_frame(self, index: int, start: int, end: int) -> bool:
        return any(
            start <= opener < index < closer < end
            for opener, closer in self.frame_close.items()
        )

    def _next_visible(
        self, start: int, end: int, hidden: set[int]
    ) -> int | None:
        for index in range(start, end):
            if index not in hidden:
                return index
        return None

    def _word(self, index: int) -> str:
        if 0 <= index < len(self.tokens):
            return self.tokens[index].text
        return ""

    def _words(self, start: int, end: int) -> list[str]:
        return [self.tokens[index].text for index in range(start, min(end, len(self.tokens)))]

    def _error(
        self,
        code: str,
        message: str,
        token_index: int = 0,
        end_token_index: int | None = None,
    ) -> None:
        self.diagnostics.append(
            Diagnostic(code, message, max(token_index, 0), end_token_index)
        )

    @staticmethod
    def _deduplicate(diagnostics: Sequence[Diagnostic]) -> list[Diagnostic]:
        seen = set()
        result = []
        for diagnostic in diagnostics:
            key = (
                diagnostic.code,
                diagnostic.message,
                diagnostic.token_index,
                diagnostic.end_token_index,
            )
            if key not in seen:
                seen.add(key)
                result.append(diagnostic)
        return result
