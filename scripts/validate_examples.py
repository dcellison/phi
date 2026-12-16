#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Phi Language Validator

The single validation tool for the Phi project. Checks:

  1. Lexicon integrity (the three vocabulary entry directories):
     - every entry satisfies the executable Draft 2020-12 JSON Schema
     - phonotactic legality of every word:
         * only permitted letters
         * decomposable into (C)CV syllables (digraphs ph/th/sh/wh count
           as single onsets; a lone vowel is legal only as the second
           element of a vowel pair in hiatus)
         * word begins with a consonant onset, every syllable open
         * no three-vowel sequences
         * no doubled vowel (a vowel pair is two distinct vowels)
         * no duplicated syllable within a word
     - `syllables` array matches the canonical syllabification
       (each element one onset + one vowel, or a lone hiatus vowel —
        never a grouped vowel pair)
     - duplicate words across files
     - duplicate glosses (warning; case-sensitive — uppercase function
       labels never clash with lowercase content glosses)

  2. Documentation examples (documents/, project/, manual/, pamphlets/, primer/,
     texts/, CLAUDE.md):
     - every Phi token inside fenced code blocks exists in the lexicon,
       except a productive name-form licensed directly by `ne`
     - gloss lines beneath Phi lines render each word by its lexicon
       gloss, verbatim (names after ne/honorifics gloss as themselves;
       translation lines and marked-wrong teaching examples are exempt)
     - purpose frames opened by `lila` precede the main clause they modify;
       the modal adjective frame `S lila V ralu nai` (also `naseme`,
       `tiale`) remains valid
     - plural `lo` never shares one noun phrase with a numeral or quantifier
     - Slot 0 framing precedes dependent and discourse material at each
       sentence or coordinate boundary, with outermost `pi` first
     - discourse markers follow any Slot 0 frame and precede the sentence
       they turn or connect
     - `lu` conditions occupy a complete sentence before a complete
       consequence sentence
     - paired complement frames close before a following matrix predicate
     - a small whitelist covers deliberate error and contrast forms

  3. Phi quoted inside lexicon prose fields:
     - multiword examples use real words in canon Slot 1 order
     - every structured sentence closes with a predicate or is a standalone
       vocative/interjection
     - single-word citations "'word' (gloss)" cite real words, and
       short lowercase parentheticals must contain the cited gloss

  4. Project prose policy:
     - lexicon prose and active Markdown reject the prohibited
       hyphenated adjective construction named in the voice guide

  5. Reading-shelf catalogues:
     - every text and pamphlet appears exactly once
     - catalogue fields, methods, source paths, and rendering settings are valid

Usage:
    python3 scripts/validate_examples.py                # full check
    python3 scripts/validate_examples.py --lexicon-only
    python3 scripts/validate_examples.py --docs-only
    python3 scripts/validate_examples.py --paths manual/part4_grammar
    python3 scripts/validate_examples.py neighbors WORD # collision check:
                                                        # one sound or letter
    python3 scripts/validate_examples.py name FORM      # productive onym
                                                        # charter check

Exit code 0 = no errors (warnings allowed), 1 = errors found.
"""

import argparse
import csv
from collections import Counter
import json
import re
import sys
from pathlib import Path

try:
    from jsonschema import Draft202012Validator
    from jsonschema.exceptions import SchemaError
except ModuleNotFoundError as error:
    raise SystemExit(
        "Missing validator dependency. Run: "
        "python3 -m pip install -r project/requirements.txt"
    ) from error

import compound_registry
import content_catalogues
import generate_reference
import phi_editions
import name_forms
import phi_foreign
import vocabulary_prose_coverage

PROJECT_ROOT = Path(__file__).parent.parent
MINIMAL_PAIRS_FILE = PROJECT_ROOT / "documents" / "validation" / "minimal_pairs_baseline.txt"
CONTAINED_WORDS_FILE = (
    PROJECT_ROOT / "documents" / "validation" / "contained_words_baseline.txt"
)
FOUR_SYLLABLE_MIGRATION_FILE = (
    PROJECT_ROOT / "documents" / "validation" / "four_syllable_migration.tsv"
)
RETIRED_FORMS_FILE = PROJECT_ROOT / "documents" / "validation" / "retired_forms.txt"
VOCABULARY_DIR = PROJECT_ROOT / "vocabulary"
VOCABULARY_ENTRY_DIRS = tuple(
    VOCABULARY_DIR / name for name in ("content", "function", "interjection")
)
VOCABULARY_SCHEMA_FILE = VOCABULARY_DIR / "schema.json"
GENERATED_COMPOUNDS_FILE = PROJECT_ROOT / "manual" / "part7_reference" / "compounds.md"
VOCABULARY_PROSE_COVERAGE_FILE = (
    PROJECT_ROOT / "documents" / "validation" / "vocabulary_prose_coverage.json"
)

DOC_ROOTS = ["documents", "project", "manual", "pamphlets", "primer", "texts", "book", "CLAUDE.md", "kia.md", "README.md", "short_road.md"]
ACTIVE_PROSE_ROOTS = ["canon.md", *DOC_ROOTS, "vocabulary"]
PROHIBITED_HYPHENATED_CONSTRUCTION = re.compile(
    r"\b[A-Za-z]+-" + "bearing" + r"\b",
    re.IGNORECASE,
)

CONSONANTS = set("hklmnprst")
DIGRAPHS = ("ph", "th", "sh", "wh")
VOWELS = set("aeiou")
# `w` is a letter of Phi only inside the digraph `wh`; the syllable parser
# rejects it anywhere else.
PHI_LETTERS = CONSONANTS | VOWELS | {"w"}

COMPLEMENT_PAIRS = {
    "tha": "tho",
    "phe": "pho",
    "sha": "sho",
    "she": "sho",
}
COMPLEMENT_CLOSERS = frozenset(COMPLEMENT_PAIRS.values())
SLOT0_WORDS = {"pi", "re", "no", "lu", "he", "su"}
DISCOURSE_MARKERS = {
    "phisu", "shekoi", "shelao", "sheno", "shorela", "thelao", "whekai",
}
NUMERAL_SCALE_WORDS = {"shao", "phoi", "lau", "rei"}
NOUN_PHRASE_MODIFIER_POS = {
    "particle", "quantifier", "numeral", "classifier", "adjective",
}


MIGRATION_FIELDS = ["old_form", "new_form", "gloss", "scope", "status"]
MIGRATION_SCOPES = {
    "base",
    "philosophical-reasoning",
    "systems-and-shared-infrastructure",
    "ecological-systems-and-material-life",
    "commons-and-collective-governance",
}
MIGRATION_ROW_COUNT = 112


def load_four_syllable_migration():
    """Load and structurally validate the finite breaking-change ledger."""
    errors = []
    with FOUR_SYLLABLE_MIGRATION_FILE.open(
        encoding="utf-8", newline=""
    ) as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        if reader.fieldnames != MIGRATION_FIELDS:
            return [], [
                f"{FOUR_SYLLABLE_MIGRATION_FILE.relative_to(PROJECT_ROOT)}: "
                f"expected columns {MIGRATION_FIELDS}, found {reader.fieldnames}"
            ]
        rows = list(reader)

    if len(rows) != MIGRATION_ROW_COUNT:
        errors.append(
            f"{FOUR_SYLLABLE_MIGRATION_FILE.relative_to(PROJECT_ROOT)}: "
            f"expected the fixed {MIGRATION_ROW_COUNT}-form ledger, found "
            f"{len(rows)} rows"
        )

    seen = set()
    seen_replacements = set()
    for lineno, row in enumerate(rows, 2):
        old_form = row["old_form"]
        new_form = row["new_form"]
        status = row["status"]
        prefix = (
            f"{FOUR_SYLLABLE_MIGRATION_FILE.relative_to(PROJECT_ROOT)}:"
            f"{lineno}"
        )
        if not all(row[field] for field in MIGRATION_FIELDS):
            errors.append(f"{prefix}: every migration field must be nonempty")
        if old_form in seen:
            errors.append(f"{prefix}: duplicate old form '{old_form}'")
        seen.add(old_form)
        if row["scope"] not in MIGRATION_SCOPES:
            errors.append(f"{prefix}: unknown migration scope '{row['scope']}'")
        if status != "replaced":
            errors.append(f"{prefix}: completed ledger row must be replaced")
        elif new_form == "-":
            errors.append(f"{prefix}: replaced row must name its new form")
        else:
            if new_form in seen_replacements:
                errors.append(f"{prefix}: duplicate replacement '{new_form}'")
            seen_replacements.add(new_form)
    return rows, errors


FOUR_SYLLABLE_MIGRATION, MIGRATION_ERRORS = load_four_syllable_migration()


def load_retired_forms():
    """Return short forms barred from lexical reassignment."""
    forms = set()
    for raw in RETIRED_FORMS_FILE.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if line and not line.startswith("#"):
            forms.add(line.split()[0])
    return frozenset(forms)


RETIRED_FORMS = load_retired_forms()

with VOCABULARY_SCHEMA_FILE.open(encoding="utf-8") as handle:
    VOCABULARY_SCHEMA = json.load(handle)

try:
    Draft202012Validator.check_schema(VOCABULARY_SCHEMA)
except SchemaError as error:
    raise SystemExit(f"Invalid vocabulary/schema.json: {error.message}") from error

SCHEMA_VALIDATOR = Draft202012Validator(VOCABULARY_SCHEMA)
SCHEMA_PROPERTIES = VOCABULARY_SCHEMA["properties"]
# JSON object order in schema.json is the canonical entry serialization order.
FIELD_ORDER = list(SCHEMA_PROPERTIES)
PILLAR_ORDER = list(SCHEMA_PROPERTIES["pillars"]["properties"])
POS_VALUES = set(SCHEMA_PROPERTIES["pos"]["enum"])
CONTENT_POS = {"noun", "verb", "adjective", "numeral"}
FUNCTION_POS = POS_VALUES - CONTENT_POS - {"interjection"}
SLOT1_ORDER = {
    rank: index
    for index, rank in enumerate(SCHEMA_PROPERTIES["slot1_rank"]["enum"])
}

# `lila` opens a dependent purpose frame, which precedes the main clause.
# These sentence-edge words may scope the whole construction before that
# frame begins. A complementizer opener resets the local clause boundary,
# and a coordinating conjunction begins a new coordinate.
PURPOSE_FRAME_PREFIXES = {
    "re", "no", "lu", "he", "su", "pi",
    "phisu", "shekoi", "shelao", "sheno", "shorela", "thelao", "whekai",
    "pheo", "phoe", "lao", "shai", "whu",
}
FRAME_OPENERS = {"tha", "phe", "sha", "she"}
FRAME_CLOSERS = {"tho", "pho", "sho"}
COORDINATING_CONJUNCTIONS = {"nela", "thona", "sola"}

IPA_CONSONANTS = {
    "h": "h", "k": "k", "l": "l", "m": "m", "n": "n̪", "p": "p",
    "r": "r", "s": "s", "t": "t̪",
    "ph": "ɸ", "th": "θ", "sh": "ʃ", "wh": "ʍ",
}
IPA_VOWELS = {"a": "ä", "e": "e̞", "i": "i", "o": "o̞", "u": "u"}


def canonical_ipa(word):
    """Derive the canonical IPA transcription from a word: syllable dots,
    penultimate stress, dental diacritics, true-mid vowel symbols."""
    syllables = syllabify(word)
    if syllables is None:
        return None
    out = []
    for s in syllables:
        onset, nucleus = s[:-1], s[-1]
        out.append(
            (IPA_CONSONANTS[onset] if onset else "") + IPA_VOWELS[nucleus]
        )
    stress = max(len(out) - 2, 0)
    out[stress] = "ˈ" + out[stress]
    return "/" + ".".join(out) + "/"


def gloss_filename(gloss):
    """The canonical filename stem for a gloss: lowercased, with every
    run of non-alphanumerics collapsed to a single hyphen."""
    return re.sub(r"[^a-z0-9]+", "-", gloss.lower()).strip("-")


def canonical_dump(data):
    """The canonical serialization of a lexicon entry: schema field
    order, canonical pillar order, alphabetical semantic domains,
    2-space indent, trailing newline."""
    ordered = {}
    for key in FIELD_ORDER:
        if key not in data:
            continue
        value = data[key]
        if key == "pillars":
            # canonical keys in canonical order, then any unknown keys
            # (kept so the validator can flag them, never silently lost)
            value = {k: value[k] for k in PILLAR_ORDER if k in value} | {
                k: v for k, v in value.items() if k not in PILLAR_ORDER
            }
        elif key == "semantic_domains":
            value = {k: value[k] for k in sorted(value)}
        elif key == "modules":
            value = sorted(value)
        elif key == "lexical_relations":
            value = sorted(value, key=lambda item: item.get("word", ""))
        ordered[key] = value
    return json.dumps(ordered, indent=2, ensure_ascii=False) + "\n"


def schema_error_path(error):
    """Render a JSON Schema error path in a compact, readable form."""
    path = "$"
    for part in error.absolute_path:
        path += f"[{part}]" if isinstance(part, int) else f".{part}"
    return path


def entry_schema_errors(data):
    """Return every Draft 2020-12 validation error for one entry."""
    errors = sorted(
        SCHEMA_VALIDATOR.iter_errors(data),
        key=lambda error: tuple(str(part) for part in error.absolute_path),
    )
    return [f"{schema_error_path(error)}: {error.message}" for error in errors]


def iter_string_fields(value, prefix=""):
    """Yield dotted field paths and strings from nested schema data."""
    if isinstance(value, str):
        yield prefix, value
    elif isinstance(value, dict):
        for key, item in value.items():
            child = f"{prefix}.{key}" if prefix else key
            yield from iter_string_fields(item, child)
    elif isinstance(value, list):
        for index, item in enumerate(value):
            child = f"{prefix}[{index}]"
            yield from iter_string_fields(item, child)


def contains_prohibited_hyphenated_construction(text):
    """Return whether project prose uses the banned construction."""
    return PROHIBITED_HYPHENATED_CONSTRUCTION.search(text) is not None


def prohibited_prose_errors(rel, text):
    """Report prohibited construction locations without repeating it."""
    return [
        f"{rel}:{lineno}: prohibited hyphenated adjective construction"
        for lineno, line in enumerate(text.splitlines(), start=1)
        if contains_prohibited_hyphenated_construction(line)
    ]

# Tokens that legitimately appear in examples without being lexicon words.
WHITELIST = {
    # foreign-language contrast examples
    "watashi",
}

# Lines matching any of these are gloss/metadata lines, not Phi text.
GLOSS_HINTS = re.compile(
    r"[A-Z0-9]"          # Leipzig abbreviations, person/number digits
    r"|[=→—]"  # =, arrows, em dash used in tables/notes
)


# ---------------------------------------------------------------------------
# Phonology
# ---------------------------------------------------------------------------

def syllabify(word):
    """Return the canonical syllable list for a word, or None if illegal.

    Greedy left-to-right: digraph+vowel, else consonant+vowel, else a lone
    vowel (legal only in hiatus, i.e. never word-initially).
    """
    syllables = []
    i = 0
    n = len(word)
    while i < n:
        if word[i : i + 2] in DIGRAPHS:
            onset = word[i : i + 2]
            j = i + 2
        elif word[i] in CONSONANTS:
            onset = word[i]
            j = i + 1
        elif word[i] in VOWELS:
            if i == 0:
                return None  # words must begin with a consonant onset
            onset = ""
            j = i
        else:
            return None  # illegal character
        if j >= n or word[j] not in VOWELS:
            return None  # onset without nucleus / closed syllable
        syllables.append(onset + word[j])
        i = j + 1
    return syllables


def check_word_phonology(word):
    """Return a list of error strings for a single word form."""
    errors = []
    if not word:
        return ["empty word"]
    bad = set(word) - PHI_LETTERS
    if bad:
        errors.append(f"illegal letters: {', '.join(sorted(bad))}")
        return errors
    if word[-1] not in VOWELS:
        errors.append("does not end in a vowel")
    if re.search(r"[aeiou]{3}", word):
        errors.append("three-vowel sequence (violates three-vowel constraint)")
    doubled = re.search(r"([aeiou])\1", word)
    if doubled:
        errors.append(
            f"doubled vowel '{doubled.group(0)}' (a vowel pair is two distinct vowels)"
        )
    syllables = syllabify(word)
    if syllables is None:
        errors.append("cannot be parsed into legal (C)CV syllables")
        return errors
    seen = [s for s in syllables if len(s) >= 2]  # lone hiatus vowels exempt
    if len(seen) != len(set(seen)):
        dupes = sorted({s for s in seen if seen.count(s) > 1})
        errors.append(f"duplicate syllable(s): {', '.join(dupes)}")
    return errors


def name_atom_errors(token, lexicon_words, content_words):
    """Validate the atom selected by ``ne`` or an honorific."""
    if token in lexicon_words:
        if token in content_words:
            return []
        return ["matches a current function or non-content word"]
    return name_forms.form_errors(token)


# ---------------------------------------------------------------------------
# Lexicon checks
# ---------------------------------------------------------------------------

def load_lexicon():
    """Load and structurally validate every vocabulary JSON entry."""
    entries = []
    errors = []
    paths = sorted(
        path
        for directory in VOCABULARY_ENTRY_DIRS
        for path in directory.rglob("*.json")
    )
    for path in paths:
        rel = path.relative_to(PROJECT_ROOT)
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
        except json.JSONDecodeError as e:
            errors.append(f"{rel}: JSON parse error: {e}")
            continue
        for error in entry_schema_errors(data):
            errors.append(f"{rel}: schema {error}")

        pos = data.get("pos")
        cls = pos if isinstance(pos, str) else None
        kind = rel.parts[1] if len(rel.parts) > 1 else None
        if kind == "content" and cls not in CONTENT_POS:
            errors.append(f"{rel}: content directory requires a content part of speech")
        elif kind == "function" and cls not in FUNCTION_POS:
            errors.append(f"{rel}: function directory requires a function part of speech")
        elif kind == "interjection" and cls != "interjection":
            errors.append(f"{rel}: interjection directory requires pos 'interjection'")

        # the function-word shape charter (canon, settled 2026-07-06)
        syls = syllabify(data.get("word", "")) or []
        n = len(syls)
        hiatus2 = n == 2 and len(syls[1]) == 1
        charter_violation = None
        if cls in ("particle", "numeral"):
            if n != 1 or len(syls[0]) != 2:
                charter_violation = "bare CV monosyllable (the grammar's atoms)"
        elif cls in ("preposition", "genitive"):
            if not hiatus2:
                charter_violation = "hiatus disyllable (C)V.V (the relator shape)"
        elif cls == "pronoun":
            if n != 2:
                charter_violation = "disyllable (core (C)V.V; the -so pair CV.CV)"
        elif cls == "complementizer":
            if n != 1 or syls[0][:2] not in DIGRAPHS:
                charter_violation = (
                    "fricative monosyllable (the breath that opens or closes "
                    "a frame)"
                )
        elif cls in ("vocative", "classifier"):
            if n != 2 or hiatus2:
                charter_violation = "plain disyllable (the frame shape)"
        elif cls == "conjunction":
            if n != 2:
                charter_violation = "disyllable (frame shape, or relator shape for clause-relators)"
        elif cls == "discourse":
            if n not in (2, 3) or syls[0][:2] not in DIGRAPHS:
                charter_violation = (
                    "content-shaped (two or three syllables) opening with "
                    "a fricative breath (the breath before reframing)"
                )
        elif cls in ("quantifier", "interrogative"):
            if n not in (2, 3):
                charter_violation = "content-shaped (two or three syllables)"
        if charter_violation:
            errors.append(
                f"{rel}: shape charter violation: {cls} must be "
                f"{charter_violation}"
            )
        entries.append((rel, data))
    return entries, errors


def contained_word_pairs(syllables_by_word):
    """Pairs (shorter, longer) of words where the shorter, of two or more
    syllables, is heard whole at the start or the end of the longer."""
    pairs = set()
    words = sorted(syllables_by_word)
    for short in words:
        part = syllables_by_word[short]
        if len(part) < 2:
            continue
        for long in words:
            whole = syllables_by_word[long]
            if len(whole) <= len(part):
                continue
            if whole[:len(part)] == part or whole[-len(part):] == part:
                pairs.add((short, long))
    return pairs


def lexical_relation_errors(entries):
    """Check `lexical_relations` and the contained-word ratchet.

    A relation names an existing content word other than the entry itself
    and is reciprocal. One content word heard whole inside another must be
    recorded as `kin` in both entries or stand in the committed baseline
    of unrelated pairs (canon, *Resemblance is recorded*). The baseline may
    only shrink."""
    errors, warnings = [], []
    content = {
        d["word"]: d for rel, d in entries
        if len(rel.parts) > 1 and rel.parts[1] == "content" and "word" in d
    }
    kin = set()
    for rel, data in entries:
        relations = data.get("lexical_relations")
        if not relations:
            continue
        word = data.get("word", "")
        if word not in content:
            errors.append(f"{rel}: lexical_relations belongs to content words")
            continue
        for item in relations:
            target = item.get("word", "")
            if target == word:
                errors.append(f"{rel}: lexical_relations names the entry itself")
            elif target not in content:
                errors.append(
                    f"{rel}: lexical_relations names '{target}', which is "
                    "not a content word"
                )
            elif item.get("relation") == "kin":
                kin.add((word, target))
    for word, target in sorted(kin):
        if (target, word) not in kin:
            errors.append(
                f"lexical relation: '{word}' lists '{target}' as kin but "
                f"'{target}' does not list '{word}'"
            )
    baseline = set()
    if CONTAINED_WORDS_FILE.exists():
        for line in CONTAINED_WORDS_FILE.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                baseline.add(tuple(line.split()))
    live = contained_word_pairs(
        {word: data.get("syllables", []) for word, data in content.items()}
    )
    recorded = {pair for pair in live if pair in kin and pair[::-1] in kin}
    for short, long in sorted(live - recorded - baseline):
        errors.append(
            f"contained word: '{short}' is heard whole inside '{long}' and "
            "the two are neither recorded as kin in lexical_relations nor in "
            "documents/validation/contained_words_baseline.txt; record the "
            "kinship in both entries or choose another form"
        )
    for short, long in sorted(baseline - (live - recorded)):
        warnings.append(
            f"stale baseline line: '{short} {long}' is no longer an "
            "unrecorded contained pair; prune it from "
            "documents/validation/contained_words_baseline.txt"
        )
    return errors, warnings


# A sound note records a kinship or a designed contrast with another Phi
# word (canon, *A kinship in sound is three sounds or a designed set*).
# Sets designed together are listed here; a word in one may carry a note
# although no named word shares three sounds in a row with it.
SOUND_SETS = (
    # kin by design
    frozenset({"sulae", "sukaro", "suloru", "sumeri", "sulime"}),
    frozenset({"lima", "liona", "lioru", "limu"}),
    frozenset({"mua", "mue", "muo"}),
    frozenset({"mia", "thia", "shia", "hia"}),
    frozenset({"miso", "riso"}),
    frozenset({"ta", "ri", "ria", "riso", "tari"}),
    frozenset({"reo", "relo"}),
    frozenset({"theo", "thekiro"}),
    frozenset({"theli", "theula"}),
    frozenset({"phisu", "sheno", "shorela", "shekoi", "shelao", "thelao",
               "whekai"}),
    # contrasts and mirrors by design
    frozenset({"hune", "somo", "lahi"}),
    frozenset({"thinela", "rohame"}),
    frozenset({"neo", "noe"}),
    frozenset({"pheo", "phoe"}),
    frozenset({"saphei", "nulo"}),
    frozenset({"kesiri", "murase"}),
    frozenset({"naropu", "turelo"}),
    frozenset({"sephaki", "rishonu"}),
    frozenset({"thirulo", "koewhi"}),
    frozenset({"rilano", "nawho", "nawheso"}),
)
SOUND_KINSHIP_FLOOR = 3


def word_sounds(word):
    """The sounds of a Phi word in order, each fricative digraph as one."""
    return re.findall("|".join(DIGRAPHS) + "|[a-z]", word)


def shared_sound_run(first, second):
    """The longest run of sounds that stands in both words."""
    a, b = word_sounds(first), word_sounds(second)
    best = 0
    for i in range(len(a)):
        for j in range(len(b)):
            k = 0
            while i + k < len(a) and j + k < len(b) and a[i + k] == b[j + k]:
                k += 1
            best = max(best, k)
    return best


def sound_note_errors(entries):
    """Check that each `sound_symbolism` note has something to record.

    The note must name a lexicon word that shares at least three sounds
    in a row with the entry's word, or the entry's word must belong to a
    set in SOUND_SETS. One shared syllable, a shared consonant, or a
    particle heard inside the word is too small a likeness."""
    words = {data.get("word") for _, data in entries}
    errors = []
    for rel, data in entries:
        note = data.get("sound_symbolism")
        word = data.get("word", "")
        if not note or not word:
            continue
        if any(word in group for group in SOUND_SETS):
            continue
        named = {
            other for other in re.findall(r"'([a-z]+)'", note)
            if other in words and other != word
        }
        # Every word the note names as kin has to reach the floor. A quoted
        # syllable that happens to be a short word is not such a claim.
        weak = sorted(
            other for other in named
            if len(word_sounds(other)) >= SOUND_KINSHIP_FLOOR
            and shared_sound_run(word, other) < SOUND_KINSHIP_FLOOR
        )
        if weak:
            errors.append(
                f"{rel}: sound_symbolism names '{weak[0]}', which shares fewer "
                f"than {SOUND_KINSHIP_FLOOR} sounds in a row with '{word}'; "
                "drop that claim or put the pair in a designed set"
            )
            continue
        if any(shared_sound_run(word, other) >= SOUND_KINSHIP_FLOOR
               for other in named):
            continue
        errors.append(
            f"{rel}: sound_symbolism names no word that shares "
            f"{SOUND_KINSHIP_FLOOR} sounds in a row with '{word}', and "
            f"'{word}' is in no designed set; remove the note or name the kin"
        )
    return errors


ENTRY_PROSE_FIELDS = ("description", "usage_notes", "sound_symbolism")
QUOTED_PHI = re.compile(r"(?<![A-Za-z])'([a-z][a-z .]*?)'(?![A-Za-z])")
QUOTED_CAPITAL = re.compile(r"(?<![A-Za-z])'([A-Za-z][A-Za-z .]*?)'(?![A-Za-z])")
BREAKDOWN_CELL = re.compile(r"^[a-z]+(?: · [a-z]+)+$")


def entry_prose(data):
    """The hand-written prose of an entry, field by field."""
    for field in ENTRY_PROSE_FIELDS:
        if data.get(field):
            yield field, data[field]
    for key, value in (data.get("pillars") or {}).items():
        yield f"pillars.{key}", value


def example_headword_errors(entries):
    """Every example of an entry contains the entry's own word."""
    errors = []
    for rel, data in entries:
        word = data.get("word", "")
        for example in data.get("examples") or []:
            phi = example.get("phi", "") if isinstance(example, dict) else ""
            if word and word not in re.findall(r"[a-z]+", phi):
                errors.append(
                    f"{rel}: example '{phi}' does not contain the "
                    f"headword '{word}'"
                )
    return errors


def capitalised_phi_errors(entries):
    """No Phi word quoted in an entry's prose carries a capital.

    Phi has no capital letters (canon, *Letters*), and a quoted Phi form
    that opens an English sentence keeps its lowercase. A lone quoted
    word shorter than four letters is skipped, since it may be English."""
    words = {data.get("word", "") for _, data in entries}
    errors = []
    for rel, data in entries:
        for field, text in entry_prose(data):
            for span in QUOTED_CAPITAL.findall(text):
                if span == span.lower():
                    continue
                tokens = [token.strip(".") for token in span.split()]
                tokens = [token for token in tokens if token]
                if not tokens or not all(t.lower() in words for t in tokens):
                    continue
                if len(tokens) == 1 and len(tokens[0]) < 4:
                    continue
                errors.append(
                    f"{rel}: {field} quotes Phi with a capital letter: "
                    f"'{span}'"
                )
    return errors


def quoted_phrase_errors(entries, parser=None):
    """A quoted Phi phrase of three or more words in an entry's prose
    parses, with fragments allowed. Phrases that hold an ellipsis or a
    word outside the lexicon, such as a name, are not judged."""
    if parser is None:
        from phi_sentence_validator import PhiParser
        parser = PhiParser()
    words = {data.get("word", "") for _, data in entries}
    errors = []
    for rel, data in entries:
        for field, text in entry_prose(data):
            for span in QUOTED_PHI.findall(text):
                if "..." in span:
                    continue
                tokens = [t for t in span.replace(".", " ").split() if t]
                if len(tokens) < 3 or not all(t in words for t in tokens):
                    continue
                sentence = span if span.endswith(".") else span + "."
                result = parser.parse(sentence, allow_fragments=True)
                if not result.ok:
                    codes = ", ".join(d.code for d in result.diagnostics)
                    errors.append(
                        f"{rel}: {field} quotes '{span}', which does not "
                        f"parse as a sentence or a phrase ({codes})"
                    )
    return errors


def syllable_breakdown_errors(rel, text):
    """A syllable breakdown printed beside a word joins to that word.

    In a table, a cell such as `pe · la · re` standing after a cell that
    holds one Phi word must be that word's syllables. After a rename the
    word changes and the breakdown beside it is easily left behind."""
    errors = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        if " · " not in line or "|" not in line:
            continue
        cells = [cell.strip().strip("`*") for cell in line.split("|")]
        for index in range(1, len(cells)):
            if not BREAKDOWN_CELL.match(cells[index]):
                continue
            word = cells[index - 1]
            if not re.fullmatch(r"[a-z]+", word):
                continue
            canonical = syllabify(word)
            if canonical is not None and canonical != cells[index].split(" · "):
                errors.append(
                    f"{rel}:{lineno}: the breakdown '{cells[index]}' beside "
                    f"'{word}' should be '{' · '.join(canonical)}'"
                )
    return errors


def cited_gloss_present(gloss, paren):
    """True when a parenthetical cites the gloss as whole words. A
    substring test would accept (meaning) for the gloss 'mean'."""
    return bool(re.search(
        r"(?<![a-z-])" + re.escape(gloss.lower()) + r"(?![a-z-])",
        paren.lower(),
    ))


def check_lexicon(entries):
    errors = list(MIGRATION_ERRORS)
    warnings = []
    by_word = {}
    by_gloss = {}
    slot1_rank = slot1_rank_map(entries)

    for rel, data in entries:
        word = data.get("word", "")
        cls = rel.parts[1] if len(rel.parts) > 1 else ""

        for field, text in iter_string_fields(data):
            if contains_prohibited_hyphenated_construction(text):
                errors.append(
                    f"{rel}: prohibited hyphenated adjective construction "
                    f"in {field}"
                )

        if word in RETIRED_FORMS:
            errors.append(f"{rel}: word '{word}' is a retired Phi form")

        for e in check_word_phonology(word):
            errors.append(f"{rel}: word '{word}': {e}")

        canonical = syllabify(word)
        stored = data.get("syllables")
        if canonical is not None and len(canonical) > 3:
            errors.append(
                f"{rel}: word '{word}' exceeds the universal "
                "three-syllable lexical ceiling"
            )
        if canonical is not None and stored is not None and stored != canonical:
            errors.append(
                f"{rel}: syllables array {stored} does not match canonical "
                f"hiatus syllabification {canonical}"
            )

        # IPA must match the canonical derivation exactly
        want_ipa = canonical_ipa(word)
        if want_ipa is not None and data.get("ipa") != want_ipa:
            errors.append(
                f"{rel}: ipa {data.get('ipa')} != canonical {want_ipa}"
            )

        # filename must equal the lowercased gloss
        want_name = gloss_filename(data.get("gloss", "")) + ".json"
        if rel.name != want_name:
            errors.append(f"{rel}: filename should be '{want_name}' (gloss-derived)")

        # serialization must be canonical, byte for byte
        raw = (PROJECT_ROOT / rel).read_text(encoding="utf-8")
        if raw != canonical_dump(data):
            errors.append(f"{rel}: file is not in canonical serialization")

        by_word.setdefault(word, []).append(rel)
        gloss = data.get("gloss", "")
        pos = data.get("pos", "")
        # exact case: function words gloss as uppercase labels (gloss-line
        # ruling), so case is the disambiguator, not an accident
        by_gloss.setdefault(gloss, []).append((word, pos, rel))

    # Minimal-pair ratchet: no two content words may sit one step
    # apart unless the pair is grandfathered in the committed baseline
    # (documents/validation/minimal_pairs_baseline.txt). A step is one
    # sound, with each fricative digraph counted as the single sound it
    # is, or one letter. The baseline may only shrink: new pairs are
    # errors, resolved pairs become stale lines to prune.
    baseline = set()
    if MINIMAL_PAIRS_FILE.exists():
        for line in MINIMAL_PAIRS_FILE.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                baseline.add(tuple(line.split()))
    content_words = sorted(
        d.get("word", "") for rel, d in entries
        if len(rel.parts) > 1 and rel.parts[1] == "content"
    )
    live_pairs = set()
    for i, a in enumerate(content_words):
        for b in content_words[i + 1:]:
            if abs(len(a) - len(b)) > 2:
                continue
            if one_step_apart(a, b):
                live_pairs.add((a, b))
    for pair in sorted(live_pairs - baseline):
        errors.append(
            f"minimal pair: content words '{pair[0]}' and '{pair[1]}' are "
            f"one sound or one letter apart and not in the grandfathered "
            f"baseline; rename one (see "
            f"documents/validation/minimal_pairs_baseline.txt)"
        )
    for pair in sorted(baseline - live_pairs):
        warnings.append(
            f"stale baseline line: '{pair[0]} {pair[1]}' is no longer a "
            f"minimal pair; prune it from documents/validation/minimal_pairs_baseline.txt"
        )

    relation_errors, relation_warnings = lexical_relation_errors(entries)
    errors.extend(relation_errors)
    warnings.extend(relation_warnings)
    errors.extend(sound_note_errors(entries))
    errors.extend(example_headword_errors(entries))
    errors.extend(capitalised_phi_errors(entries))
    errors.extend(quoted_phrase_errors(entries))

    # Phi examples quoted inside JSON prose fields must use real words
    # in canon Slot 1 order, and single-word citations "'word' (gloss)"
    # must cite real words with their real glosses. Articulatory and
    # sound-symbolism text may only claim sounds the word contains.
    lexicon_words = {d.get("word", "") for _, d in entries}
    content_words = {
        d.get("word", "") for rel, d in entries
        if len(rel.parts) > 1 and rel.parts[1] == "content"
    }
    gloss_by_word = {d.get("word", ""): d.get("gloss", "") for _, d in entries}
    prepositions = {
        d.get("word", "") for _, d in entries
        if d.get("pos") == "preposition"
    }
    pos_by_word = {
        d.get("word", ""): d.get("pos", "") for _, d in entries
    }
    QUOTED = re.compile(r"(?<![A-Za-z])['`]([a-z][a-z .?!]*?)['`](?![A-Za-z])")
    CITED = re.compile(r"(?<![A-Za-z])'([a-z]{3,})' \(([^)]+)\)")
    for rel, data in entries:
        word = data.get("word", "")
        own_units = set()
        for s in syllabify(word) or []:
            own_units.add(s)
            if len(s) >= 2:
                own_units.add(s[:-1])
        prose_fields = {
            "description": data.get("description", ""),
            "articulatory_notes": data.get("articulatory_notes", ""),
            "sound_symbolism": data.get("sound_symbolism", ""),
            "usage_notes": data.get("usage_notes", ""),
        }
        for k, v in data.get("pillars", {}).items():
            prose_fields[f"pillars.{k}"] = v
        for k, v in data.get("semantic_domains", {}).items():
            prose_fields[f"semantic_domains.{k}"] = v
        for field, text in prose_fields.items():
            for span in QUOTED.findall(text):
                span = phi_foreign.core(span)
                tokens = [t.strip(".?!") for t in span.split()]
                tokens = [t for t in tokens if t]
                if not tokens or not all(set(t) <= PHI_LETTERS for t in tokens):
                    continue
                if len(tokens) == 1:
                    continue  # single quoted units are sound mentions
                known = sum(1 for t in tokens if t in lexicon_words)
                if known < max(1, len(tokens) / 2):
                    continue  # English phrase, not a Phi example
                name_indices = name_forms.marked_atom_indices(tokens)
                for index, t in enumerate(tokens):
                    if index in name_indices:
                        atom_errors = name_atom_errors(
                            t, lexicon_words, content_words
                        )
                        if not atom_errors:
                            continue
                        errors.append(
                            f"{rel}: invalid productive name-form '{t}' "
                            f"in {field}: {'; '.join(atom_errors)}"
                        )
                        continue
                    if t not in lexicon_words and t not in WHITELIST:
                        errors.append(
                            f"{rel}: unknown Phi word '{t}' in {field}"
                        )
                for run in slot1_misorders(tokens, slot1_rank):
                    errors.append(
                        f"{rel}: Slot 1 order violation '{run}' in {field} "
                        f"(canon: Tense > Aspect > Voice > Evidentiality > "
                        f"Modality > Negation)"
                    )
                for run in preposition_misplacements(
                    span, prepositions, slot1_rank
                ):
                    errors.append(
                        f"{rel}: postposed preposition near '{run}' in "
                        f"{field} (canon: every preposition precedes its "
                        f"object)"
                    )
                for run in purpose_frame_misplacements_in_line(span):
                    errors.append(
                        f"{rel}: postposed purpose frame near '{run}' in "
                        f"{field} (canon: lila and its dependent clause "
                        f"precede the main clause)"
                    )
                for run in asserted_quantity_tier_stacks(
                    span, pos_by_word
                ):
                    errors.append(
                        f"{rel}: quantity-tier stack '{run}' in {field} "
                        "(canon: lo, numerals, and quantifiers are "
                        "alternative quantity strategies)"
                    )
            for cited, paren in CITED.findall(text):
                if not set(cited) <= PHI_LETTERS or cited == word:
                    continue
                if cited in lexicon_words:
                    g = re.sub(r"\s*\(.*", "", gloss_by_word[cited]).strip()
                    if g.isupper():
                        continue  # label gloss; the parenthetical explains meaning
                    if not re.fullmatch(r"[a-z ,/-]+", paren) or len(paren.split()) > 3:
                        continue  # example, translation, or long explanation
                    if not cited_gloss_present(g, paren):
                        errors.append(
                            f"{rel}: {field} cites '{cited}' as ({paren}) "
                            f"but its gloss is '{gloss_by_word[cited]}'"
                        )
                elif cited not in own_units and cited not in WHITELIST:
                    if re.fullmatch(r"[A-Za-z ,/-]+", paren):
                        errors.append(
                            f"{rel}: {field} cites unknown word '{cited}' ({paren})"
                        )
        examples = data.get("examples", [])
        for index, example in enumerate(examples):
            errors.extend(structured_example_errors(
                rel,
                index,
                example.get("phi", ""),
                lexicon_words,
                content_words,
                prepositions,
                slot1_rank,
                pos_by_word,
            ))
        if examples and not structured_examples_use_word(word, examples):
            errors.append(
                f"{rel}: structured examples do not use entry word '{word}'"
            )

        # Articulation and sound-symbolism claims: quoted short units must
        # be sounds or syllables the word actually has.
        syls = syllabify(word) or []
        units = set(syls)
        for s in syls:
            if len(s) >= 2:
                units.add(s[:-1])  # onset
            units.add(s[-1])       # nucleus
        for field in ("articulatory_notes", "sound_symbolism"):
            for claim in re.findall(
                r"(?<![A-Za-z])'([a-z]{1,3})'(?![A-Za-z])",
                data.get(field, ""),
            ):
                if set(claim) <= PHI_LETTERS and (
                    claim in {"ph", "th", "sh", "wh"}
                    or len(claim) <= 2
                ):
                    if claim not in units and claim not in word:
                        warnings.append(
                            f"{rel}: {field} claims '{claim}' but "
                            f"'{word}' contains no such unit"
                        )

    coverage_entries = [
        (rel.parts[1], data) for rel, data in entries if len(rel.parts) > 1
    ]
    expected_coverage = vocabulary_prose_coverage.build_report(coverage_entries)
    if not VOCABULARY_PROSE_COVERAGE_FILE.exists():
        errors.append(
            "documents/validation/vocabulary_prose_coverage.json is missing; "
            "rerun: python3 scripts/vocabulary_prose_coverage.py"
        )
    else:
        try:
            recorded_coverage = json.loads(
                VOCABULARY_PROSE_COVERAGE_FILE.read_text(encoding="utf-8")
            )
        except json.JSONDecodeError as error:
            errors.append(
                "documents/validation/vocabulary_prose_coverage.json: "
                f"JSON parse error: {error}"
            )
        else:
            if recorded_coverage != expected_coverage:
                errors.append(
                    "documents/validation/vocabulary_prose_coverage.json is "
                    "stale; rerun: python3 scripts/vocabulary_prose_coverage.py"
                )

    for word, files in sorted(by_word.items()):
        if len(files) > 1:
            errors.append(
                f"DUPLICATE WORD '{word}' in: " + "; ".join(str(f) for f in files)
            )
    redundant_long_retirements = sorted(
        form for form in RETIRED_FORMS
        if len(syllabify(form) or []) > 3
    )
    if redundant_long_retirements:
        errors.append(
            "documents/validation/retired_forms.txt must not list four-syllable forms; the "
            "universal lexical ceiling already excludes them: "
            f"{redundant_long_retirements}"
        )
    for row in FOUR_SYLLABLE_MIGRATION:
        old_form = row["old_form"]
        old_syllables = syllabify(old_form)
        if old_syllables is None or len(old_syllables) != 4:
            errors.append(
                "four-syllable migration ledger old form must contain "
                f"exactly four Phi syllables: '{old_form}'"
            )
        new_form = row["new_form"]
        if old_form in by_word:
            errors.append(
                f"replaced migration form remains in the lexicon: '{old_form}'"
            )
        if new_form not in by_word:
            errors.append(
                f"migration replacement is missing from the lexicon: "
                f"'{new_form}'"
            )
        new_syllables = syllabify(new_form)
        if new_syllables is None or len(new_syllables) > 3:
            errors.append(
                "migration replacement must be a Phi form of at most three "
                f"syllables: '{new_form}'"
            )
    for gloss, items in sorted(by_gloss.items()):
        if len(items) > 1:
            detail = "; ".join(f"{w} ({p}) {f}" for w, p, f in items)
            warnings.append(f"duplicate gloss '{gloss}': {detail}")

    return errors, warnings


# ---------------------------------------------------------------------------
# Documentation example checks
# ---------------------------------------------------------------------------

def slot1_rank_map(entries):
    """Build the Slot 1 word-order map from particle entry metadata."""
    return {
        data.get("word", ""): SLOT1_ORDER[data["slot1_rank"]]
        for _rel, data in entries
        if data.get("slot") == 1 and data.get("slot1_rank") in SLOT1_ORDER
    }


def slot1_misorders(tokens, slot1_rank):
    """Runs of adjacent Slot 1 particles that violate the canon order
    (Tense > Aspect > Voice > Evidentiality > Modality > Negation) or the
    one-per-rank rule. The single licensed same-rank pairing is voice's
    'se ka' (the passive of a causative)."""
    bad = []
    i = 0
    while i < len(tokens):
        if tokens[i] in slot1_rank:
            j = i
            while j < len(tokens) and tokens[j] in slot1_rank:
                j += 1
            run = tokens[i:j]
            ranks = [slot1_rank[t] for t in run]
            reversed_ = any(b < a for a, b in zip(ranks, ranks[1:]))
            doubled = any(
                a == b and (run[k], run[k + 1]) != ("se", "ka")
                for k, (a, b) in enumerate(zip(ranks, ranks[1:]))
            )
            if reversed_ or doubled:
                bad.append(" ".join(run))
            i = j
        else:
            i += 1
    return bad


def quantity_tier_stacks(tokens, pos_by_word):
    """Return modifier runs that combine plural ``lo`` with another
    quantity strategy.

    Exact numerals may contain several digits and scale words, so the check
    does not count quantity tokens. It asks only whether ``lo`` occurs in the
    same modifier run as a numeral, scale word, or ordinary quantifier.
    """
    bad = []

    def is_modifier(token):
        return (
            token in NUMERAL_SCALE_WORDS
            or pos_by_word.get(token) in NOUN_PHRASE_MODIFIER_POS
        )

    def is_other_quantity(token):
        return (
            token in NUMERAL_SCALE_WORDS
            or pos_by_word.get(token) in {"quantifier", "numeral"}
        )

    index = 0
    while index < len(tokens):
        if not is_modifier(tokens[index]):
            index += 1
            continue
        end = index
        while end < len(tokens) and is_modifier(tokens[end]):
            end += 1
        run = tokens[index:end]
        has_other_quantity = any(
            token != "lo" and is_other_quantity(token) for token in run
        )
        if "lo" in run and (run.count("lo") > 1 or has_other_quantity):
            context_end = min(end + 1, len(tokens))
            bad.append(" ".join(tokens[index:context_end]))
        index = end
    return bad


def asserted_quantity_tier_stacks(raw_line, pos_by_word):
    """Check asserted Phi while preserving deliberately marked errors."""
    if raw_line.lstrip().startswith("*"):
        return []
    return [
        run
        for sentence in raw_line.split(".")
        for run in quantity_tier_stacks(phi_tokens(sentence), pos_by_word)
    ]


CITATION_SOURCES = {
    "texts/velveteen_rabbit.md": (
        "williams", "texts/sources/velveteen_rabbit.txt"
    ),
    "texts/north_wind_and_sun.md": (
        "aesop", "texts/sources/aesop_for_children.txt"
    ),
    "texts/schleicher_fable.md": (
        "schleicher-en", "texts/sources/schleicher_1868_english.txt"
    ),
    "texts/babel_text.md": (
        "kjv", "texts/sources/kjv_genesis.txt"
    ),
    "texts/gibran/on_love.md": (
        "gibran", "texts/gibran/sources/the_prophet.txt"
    ),
    "texts/gibran/on_children.md": (
        "gibran", "texts/gibran/sources/the_prophet.txt"
    ),
    "texts/gibran/on_giving.md": (
        "gibran", "texts/gibran/sources/the_prophet.txt"
    ),
    "texts/gibran/on_work.md": (
        "gibran", "texts/gibran/sources/the_prophet.txt"
    ),
    "texts/metta_sutta.md": (
        "fausboll", "texts/sources/sutta_nipata_fausboll.txt"
    ),
    "texts/tao_te_ching.md": (
        "legge", "texts/sources/tao_teh_king_1891.txt"
    ),
    "texts/heart_sutra.md": (
        "muller", "texts/sources/buddhist_mahayana_texts_1894.txt"
    ),
    "texts/human_rights_article_one.md": (
        "udhr", "texts/sources/udhr_1948.txt"
    ),
    "texts/little_prince_excerpts.md": (
        "woods", "texts/sources/little_prince_woods_excerpts.txt"
    ),
    "texts/solarpunk_manifesto.md": (
        "solarpunk", "texts/sources/solarpunk_manifesto.txt"
    ),
}
for chapter in sorted(
    (PROJECT_ROOT / "texts" / "news_from_nowhere").glob("chapter_*.md")
):
    CITATION_SOURCES[chapter.relative_to(PROJECT_ROOT).as_posix()] = (
        "morris", "texts/news_from_nowhere/source.txt"
    )

def check_citations():
    """Source citations are ground truth: every fragment of every
    citation line must appear verbatim in the stored source text. A
    source clause normally belongs to exactly one unit. Ellipses mark
    omissions and split a citation into independently verified fragments;
    hyphenated line breaks in the source are rejoined before matching."""
    errors = []
    for doc_rel, (prefix, src_rel) in CITATION_SOURCES.items():
        doc_path = PROJECT_ROOT / doc_rel
        src_path = PROJECT_ROOT / src_rel
        if not doc_path.exists() or not src_path.exists():
            errors.append(f"{doc_rel}: citation source {src_rel} missing")
            continue
        src = src_path.read_text(encoding="utf-8").replace("-\n", "-")
        src_norm = " ".join(src.split())
        seen = {}
        pattern = re.compile(rf'^{re.escape(prefix)}: "(.*)"$', re.M)
        text = doc_path.read_text(encoding="utf-8")
        for m in pattern.finditer(text):
            cite = m.group(1)
            lineno = text.count("\n", 0, m.start()) + 1
            prior_line = seen.get(cite)
            if prior_line is not None:
                errors.append(
                    f"{doc_rel}:{lineno}: citation shared with line "
                    f"{prior_line}: \"{cite[:50]}\" (a source clause "
                    f"belongs to one aligned unit)"
                )
            else:
                seen[cite] = lineno
            for frag in cite.replace('\\"', '"').split("..."):
                frag_norm = " ".join(frag.split())
                if frag_norm and frag_norm not in src_norm:
                    errors.append(
                        f"{doc_rel}:{lineno}: citation fragment not "
                        f"verbatim in {src_rel}: \"{frag_norm[:60]}\""
                    )
    return errors


def preposition_misplacements(raw_line, prepositions, slot1_rank):
    """The detectable half of the postposed-relator error. Canon rules
    that every preposition precedes its object and never moves, so a
    preposition followed by a Slot 1 particle, or standing last in its
    sentence, cannot be standing before its object. The check runs per
    sentence; prepositions after 'whu' in the same sentence are exempt,
    since an oblique relative gaps the object and leaves the preposition
    directly before the verb phrase (canon's oblique-relative ruling).
    Sentences of fewer than two tokens are skipped: a single-token span
    is a word mention, not an ordered phrase. A preposition directly
    before another preposition stays legal (the Metta Sutta's 'seu leo
    whaero', to the sky above), and a postposed preposition followed by
    a plain noun reads the same as a well-formed phrase, so this check
    is a net, not a proof; the grammar-order pass in review remains the
    full check."""
    bad = []
    for sentence in raw_line.split("."):
        tokens = strip_brackets(sentence).split()
        if len(tokens) < 2:
            continue
        rena_seen = False
        for i, tok in enumerate(tokens):
            if tok == "whu":
                rena_seen = True
                continue
            if tok not in prepositions or rena_seen:
                continue
            nxt = tokens[i + 1] if i + 1 < len(tokens) else None
            if nxt is None or nxt in slot1_rank:
                bad.append(" ".join(tokens[max(0, i - 1):i + 2]))
    return bad


# The three modal adjectives take their action under `lila` (canon, *The
# modal adjectives take their action under `lila`*).
MODAL_ADJECTIVES = frozenset({"ralu", "naseme", "tiale"})
_SLOT1_WORDS = None


def slot1_words():
    """The Slot 1 particles, read once from the lexicon entries."""
    global _SLOT1_WORDS
    if _SLOT1_WORDS is None:
        entries, _errors = load_lexicon()
        _SLOT1_WORDS = frozenset(slot1_rank_map(entries))
    return _SLOT1_WORDS


def modal_adjective_frame(tokens, index, local_end):
    """True when the `lila` at `index` belongs to a modal adjective frame:
    `S lila V ADJ nai`, where ADJ is `ralu`, `naseme`, or `tiale`, `nai`
    or `kelu` closes the local clause, and only Slot 1 particles stand
    between the adjective and that verb."""
    if local_end < 2 or tokens[local_end - 1] not in {"nai", "kelu"}:
        return False
    position = local_end - 2
    while position > index and tokens[position] in slot1_words():
        position -= 1
    return position > index + 1 and tokens[position] in MODAL_ADJECTIVES


def purpose_frame_misplacements(tokens):
    """Return detectable `lila` frames that begin after their main clause.

    A purpose frame begins at the front of its local clause, after only
    sentence-level framing words. Matrix material before a complementizer
    belongs to the outer clause, so an open `tha`, `phe`, or `sha` frame
    establishes a fresh local boundary. Coordinating conjunctions do the same
    for the next coordinate. The modal adjective frame is distinct: when
    `ralu`, `naseme`, or `tiale` with `nai` closes the local clause, `lila V`
    already precedes the predicate it modifies.

    This is intentionally the machine-detectable part of the rule. Human
    review still resolves clause boundaries in unusually nested prose.
    """
    bad = []
    frame_stack = []
    local_boundaries = [0]

    for index, token in enumerate(tokens):
        if token in FRAME_OPENERS:
            frame_stack.append((token, index))
            local_boundaries.append(index + 1)
            continue
        if token in FRAME_CLOSERS:
            if frame_stack:
                frame_stack.pop()
                local_boundaries.pop()
            continue
        if token in COORDINATING_CONJUNCTIONS:
            local_boundaries[-1] = index + 1
            continue
        if token != "lila":
            continue

        local_end = len(tokens)
        nested_depth = 0
        for position in range(index + 1, len(tokens)):
            following = tokens[position]
            if following in FRAME_OPENERS:
                nested_depth += 1
            elif following in FRAME_CLOSERS:
                if nested_depth == 0:
                    local_end = position
                    break
                nested_depth -= 1
            elif (
                following in COORDINATING_CONJUNCTIONS
                and nested_depth == 0
            ):
                local_end = position
                break

        if modal_adjective_frame(tokens, index, local_end):
            continue

        start = local_boundaries[-1]
        prefix = tokens[start:index]
        if any(word not in PURPOSE_FRAME_PREFIXES for word in prefix):
            left = max(start, index - 5)
            right = min(len(tokens), index + 3)
            bad.append(" ".join(tokens[left:right]))

    return bad


def purpose_frame_misplacements_in_line(raw_line):
    """Check each period-bounded sentence in a Phi line independently."""
    return [
        run
        for sentence in raw_line.split(".")
        for run in purpose_frame_misplacements(phi_tokens(sentence))
    ]


def strip_brackets(line):
    """Remove [...] placeholder/label segments, (...) inline translation
    segments, and punctuation."""
    line = re.sub(r"\[[^\]]*\]", " ", line)
    line = re.sub(r"\([^)]*\)", " ", line)
    return re.sub(r"[.,!?\"'():;*`“”‘’]", " ", line)


def open_phi_brackets(line, lexicon_words):
    """Drop the brackets, and keep the words, of every bracketed segment
    made only of Phi words. Texts bracket a clause to show its extent
    (`[whu punoa karami phelu] lo miona ...`); those words are Phi and are
    checked like any others. A bracket around anything else is a
    placeholder such as `[operand 1]` and is left for strip_brackets."""
    pattern = re.compile(r"\[([^\[\]]*)\]")

    def replace(match):
        inner = match.group(1)
        tokens = re.findall(r"[A-Za-z]+", inner)
        names = name_forms.marked_atom_indices([tok.lower() for tok in tokens])
        phi = (
            tokens
            and ".." not in inner
            and not re.search(r"[^A-Za-z. ]", inner)
            and all(
                tok.lower() in lexicon_words
                or tok.lower() in WHITELIST
                or (index in names and not name_forms.form_errors(tok.lower()))
                for index, tok in enumerate(tokens)
            )
        )
        if phi:
            return " " + inner + " "
        return "\x00" + inner + "\x01"

    previous = None
    while previous != line:
        previous = line
        line = pattern.sub(replace, line)
    return line.replace("\x00", "[").replace("\x01", "]")


def is_phi_line(raw_line, lexicon_words, strict=False):
    """Heuristic: a line/span consisting only of Phi-shaped tokens, enough
    of which are known lexicon words. The ratio requirement keeps English
    gloss/translation lines (which can be all lowercase and Phi-letter-
    compatible, e.g. "the person is here") out of the check while still
    flagging the unknown words on genuine Phi lines.

    strict=True (used for *italic* spans in prose, where short English
    fragments like "point to" can collide with Phi particles) requires a
    strict majority of known tokens instead of at-least-half."""
    if GLOSS_HINTS.search(raw_line):
        return False
    stripped = strip_brackets(raw_line)
    tokens = stripped.split()
    if not tokens:
        return False
    if not all(set(t) <= PHI_LETTERS for t in tokens):
        return False
    name_indices = name_forms.marked_atom_indices(tokens)
    known = sum(
        1 for index, token in enumerate(tokens)
        if token in lexicon_words or token in WHITELIST
        or (index in name_indices and not name_forms.form_errors(token))
    )
    if strict:
        return known > len(tokens) / 2
    return known >= max(1, len(tokens) / 2)


def phi_tokens(raw_line):
    return strip_brackets(raw_line).split()


def complement_frame_errors(raw_line, pos_by_word):
    """Return structural errors in paired complement frames.

    A frame modifies its matrix predicate, so that predicate must occur after
    the closer and before the containing frame or sentence ends. Periods
    inside an open frame remain available to multi-sentence quotations.
    """
    line = re.sub(r"\[[^\]]*\]", " ", raw_line.lower())
    line = re.sub(r"\([^)]*\)", " ", line)
    tokens = re.findall(r"[a-z]+|\.", line)
    stack = []
    pairs = []
    errors = []

    for index, token in enumerate(tokens):
        if token in COMPLEMENT_PAIRS:
            stack.append((token, index))
            continue
        if token not in COMPLEMENT_CLOSERS:
            continue
        if not stack:
            errors.append(f"closer '{token}' has no matching opener")
            continue
        opener, opener_index = stack[-1]
        expected = COMPLEMENT_PAIRS[opener]
        if token != expected:
            errors.append(
                f"opener '{opener}' closes with '{token}', not '{expected}'"
            )
            continue
        stack.pop()
        pairs.append((opener, opener_index, index))

    for opener, _index in stack:
        errors.append(
            f"opener '{opener}' has no matching '{COMPLEMENT_PAIRS[opener]}'"
        )

    for opener, _opener_index, closer_index in pairs:
        depth = 0
        matrix_verbs = []
        for token in tokens[closer_index + 1:]:
            if token in COMPLEMENT_PAIRS:
                depth += 1
                continue
            if token in COMPLEMENT_CLOSERS:
                if depth == 0:
                    break
                depth -= 1
                continue
            if token == "." and depth == 0:
                break
            if depth == 0 and pos_by_word.get(token) == "verb":
                matrix_verbs.append(token)
        closer = COMPLEMENT_PAIRS[opener]
        if not matrix_verbs:
            errors.append(
                f"frame '{opener} ... {closer}' has no following matrix "
                "predicate"
            )
    return errors


def slot0_frame_errors(raw_line):
    """Return Slot 0 particles that arrive after local sentence material.

    Complement openers and coordinating conjunctions establish local starts.
    `pi` may wrap an intent, and `he` belongs directly after `lu`; otherwise
    a Slot 0 word has no material before it at that depth.
    """
    line = re.sub(r"\[[^\]]*\]", " ", raw_line.lower())
    line = re.sub(r"\([^)]*\)", " ", line)
    tokens = re.findall(r"[a-z]+|\.", line)
    depths = []
    stack = []

    for token in tokens:
        if token in COMPLEMENT_PAIRS:
            depths.append(len(stack))
            stack.append(token)
            continue
        if token in COMPLEMENT_CLOSERS:
            if stack and COMPLEMENT_PAIRS[stack[-1]] == token:
                stack.pop()
            depths.append(len(stack))
            continue
        depths.append(len(stack))

    errors = []
    for index, token in enumerate(tokens):
        if token not in SLOT0_WORDS:
            continue
        depth = depths[index]
        prefix = []
        position = index - 1
        while position >= 0:
            if depths[position] < depth:
                break
            same_depth_boundary = (
                depths[position] == depth
                and (
                    tokens[position] == "."
                    or tokens[position] in COORDINATING_CONJUNCTIONS
                )
            )
            if same_depth_boundary:
                break
            if depths[position] == depth:
                prefix.append(tokens[position])
            position -= 1
        prefix.reverse()

        if token == "pi":
            valid = not prefix
        elif token == "he":
            valid = prefix in (["lu"], ["pi", "lu"])
        else:
            valid = prefix in ([], ["pi"])
        if not valid:
            errors.append(
                f"Slot 0 '{token}' has material before it in the same "
                f"sentence: '{' '.join(prefix[-4:])}'"
            )
    return errors


def discourse_frame_errors(raw_line):
    """Return discourse markers placed after local sentence content."""
    line = re.sub(r"\[[^\]]*\]", " ", raw_line.lower())
    line = re.sub(r"\([^)]*\)", " ", line)
    tokens = re.findall(r"[a-z]+|\.", line)
    depths = []
    stack = []

    for token in tokens:
        if token in COMPLEMENT_PAIRS:
            depths.append(len(stack))
            stack.append(token)
            continue
        if token in COMPLEMENT_CLOSERS:
            if stack and COMPLEMENT_PAIRS[stack[-1]] == token:
                stack.pop()
            depths.append(len(stack))
            continue
        depths.append(len(stack))

    allowed_prefixes = {
        (),
        ("pi",), ("re",), ("no",), ("su",), ("lu",),
        ("pi", "re"), ("pi", "no"), ("pi", "su"), ("pi", "lu"),
        ("lu", "he"), ("pi", "lu", "he"),
    }
    errors = []
    for index, token in enumerate(tokens):
        if token not in DISCOURSE_MARKERS:
            continue
        depth = depths[index]
        prefix = []
        position = index - 1
        while position >= 0:
            if depths[position] < depth:
                break
            if tokens[position] == "." and depths[position] == depth:
                break
            if depths[position] == depth:
                prefix.append(tokens[position])
            position -= 1
        prefix.reverse()
        if tuple(prefix) not in allowed_prefixes:
            errors.append(
                f"discourse marker '{token}' has sentence material before "
                f"it: '{' '.join(prefix[-4:])}'"
            )
    return errors


def conditional_frame_errors(raw_line, pos_by_word):
    """Return structural errors in `lu` condition-consequence frames.

    `lu` follows only an optional outer `pi` at its local sentence depth. Its
    condition ends at a period, and a complete consequence follows before
    the containing complement frame closes. Tracking complement depth lets
    a quoted conditional begin after `sha` without treating the quote's
    matrix subject as material before `lu`.
    """
    line = re.sub(r"\[[^\]]*\]", " ", raw_line.lower())
    line = re.sub(r"\([^)]*\)", " ", line)
    tokens = re.findall(r"[a-z]+|\.", line)
    depths = []
    stack = []

    for token in tokens:
        if token in COMPLEMENT_PAIRS:
            depths.append(len(stack))
            stack.append(token)
            continue
        if token in COMPLEMENT_CLOSERS:
            if stack and COMPLEMENT_PAIRS[stack[-1]] == token:
                stack.pop()
            depths.append(len(stack))
            continue
        depths.append(len(stack))

    errors = []
    for index, token in enumerate(tokens):
        if token != "lu":
            continue
        depth = depths[index]

        prefix = []
        position = index - 1
        while position >= 0:
            if depths[position] < depth:
                break
            same_depth_boundary = (
                depths[position] == depth
                and (
                    tokens[position] == "."
                    or tokens[position] in COORDINATING_CONJUNCTIONS
                )
            )
            if same_depth_boundary:
                break
            if depths[position] == depth:
                prefix.append(tokens[position])
            position -= 1
        if prefix not in ([], ["pi"]):
            errors.append(
                "conditional 'lu' has material before it in the same "
                f"sentence: '{' '.join(reversed(prefix[-4:]))}'"
            )

        boundary = None
        for position in range(index + 1, len(tokens)):
            if depths[position] < depth:
                break
            if tokens[position] == "." and depths[position] == depth:
                boundary = position
                break
        if boundary is None:
            errors.append(
                "conditional 'lu' has no period after its condition "
                "before the containing frame ends"
            )
            continue

        condition_words = [
            tokens[position]
            for position in range(index + 1, boundary)
            if depths[position] == depth and tokens[position] != "."
        ]
        if not condition_words or pos_by_word.get(condition_words[-1]) != "verb":
            ending = condition_words[-1] if condition_words else "empty"
            errors.append(
                "conditional 'lu' condition does not end in a predicate "
                f"before its period: '{ending}'"
            )

        consequence_words = []
        consequence_closed = False
        for position in range(boundary + 1, len(tokens)):
            if depths[position] < depth:
                consequence_closed = True
                break
            if tokens[position] == "." and depths[position] == depth:
                consequence_closed = True
                break
            if depths[position] == depth:
                consequence_words.append(tokens[position])
        if not consequence_closed and consequence_words:
            consequence_closed = True
        if (
            not consequence_words
            or pos_by_word.get(consequence_words[-1]) != "verb"
        ):
            ending = consequence_words[-1] if consequence_words else "empty"
            errors.append(
                "conditional 'lu' has no complete following consequence "
                f"before the containing frame ends: '{ending}'"
            )
    return errors


def structured_example_errors(
    rel,
    index,
    phi,
    lexicon_words,
    content_words,
    prepositions,
    slot1_rank,
    pos_by_word,
):
    """Validate one target-contract example beyond its JSON shape."""
    label = f"{rel}: examples[{index}].phi"
    errors = []
    if phi_foreign.has_empty_frame(phi):
        errors.append(f"{label}: she ... sho holds at least one quoted word")
    # The quoted words of a she ... sho frame are not Phi and keep their own
    # spelling; everything around them is checked as Phi.
    phi = phi_foreign.core(phi)
    if phi != phi.lower():
        errors.append(f"{label}: Phi examples use lowercase only")
    if not re.fullmatch(
        r"[a-z]+(?: [a-z]+)*\.(?: [a-z]+(?: [a-z]+)*\.)*", phi
    ):
        errors.append(
            f"{label}: use complete lowercase Phi sentences with single "
            "spaces and periods only"
        )
        return errors

    # No word stands beside itself (canon). The texts are tracked by the
    # order ledger until they are swept; a dictionary example may not do it.
    for sentence in phi.split("."):
        words = sentence.split()
        for first, second in zip(words, words[1:]):
            if first == second:
                errors.append(
                    f"{label}: '{first}' stands directly beside itself "
                    "(canon: no word stands beside itself)"
                )
    for frame_error in complement_frame_errors(phi, pos_by_word):
        errors.append(f"{label}: {frame_error}")
    for frame_error in slot0_frame_errors(phi):
        errors.append(f"{label}: {frame_error}")
    for frame_error in discourse_frame_errors(phi):
        errors.append(f"{label}: {frame_error}")
    for frame_error in conditional_frame_errors(phi, pos_by_word):
        errors.append(f"{label}: {frame_error}")

    for sentence_index, sentence in enumerate(phi.split(".")[:-1], 1):
        sentence_label = (
            label if phi.count(".") == 1
            else f"{label} sentence {sentence_index}"
        )
        tokens = sentence.split()
        name_indices = name_forms.marked_atom_indices(tokens)
        for token_index, token in enumerate(tokens):
            if token_index in name_indices:
                atom_errors = name_atom_errors(token, lexicon_words, content_words)
                if atom_errors:
                    errors.append(
                        f"{sentence_label}: invalid productive name-form "
                        f"'{token}': {'; '.join(atom_errors)}"
                    )
                continue
            if token not in lexicon_words and token not in WHITELIST:
                errors.append(f"{sentence_label}: unknown Phi word '{token}'")
        for run in slot1_misorders(tokens, slot1_rank):
            errors.append(
                f"{sentence_label}: Slot 1 order violation '{run}' "
                "(canon: Tense > Aspect > Voice > Evidentiality > Modality > "
                "Negation)"
            )
        for run in preposition_misplacements(
            sentence, prepositions, slot1_rank
        ):
            errors.append(
                f"{sentence_label}: postposed preposition near '{run}' "
                "(canon: every preposition precedes its object)"
            )
        for run in purpose_frame_misplacements(tokens):
            errors.append(
                f"{sentence_label}: postposed purpose frame near '{run}' "
                "(canon: lila and its dependent clause precede the main "
                "clause)"
            )
        for run in quantity_tier_stacks(tokens, pos_by_word):
            errors.append(
                f"{sentence_label}: quantity-tier stack '{run}' "
                "(canon: lo, numerals, and quantifiers are alternative "
                "quantity strategies)"
            )
        final_pos = pos_by_word.get(tokens[-1])
        standalone_vocative = tokens[0] == "kona"
        if final_pos not in {"verb", "interjection"} and not standalone_vocative:
            errors.append(
                f"{sentence_label}: sentence ends in '{tokens[-1]}' "
                f"({final_pos or 'unknown'}); a complete Phi assertion "
                "ends in its predicate, while a standalone call begins "
                "with 'kona'"
            )
    return errors


def structured_examples_use_word(word, examples):
    """Return whether at least one structured example demonstrates the entry."""
    return any(
        word in phi_tokens(example.get("phi", "")) for example in examples
    )


# Household-corpus words that recur as names and gloss as themselves when
# used bare. Productive onyms absent from the current lexicon are handled
# structurally after `ne`;
# they do not belong in this set.
NAMES = {"sulae", "siora", "keruko", "thinoe", "misheko", "lohau"}
HONORIFIC_GLOSSES = {"HON.RESPECT", "HON.INTIM", "HON.ROLE"}


def expected_gloss_stream(phi_line, gloss_of):
    """The gloss-line token stream a Phi line licenses, as a list of
    acceptable-token sets: each word's lexicon gloss verbatim with
    parenthetical disambiguators dropped (the gloss-lines ruling); a
    name after 'ne' or an honorific glossing as itself; a productive
    onym absent from the current lexicon also glossing as itself; and a bare
    register name glossing as itself or as its word. None if any other
    token is unknown — those are reported by the unknown-word check."""
    out = []
    expecting_name = False

    def append_core(fragment):
        nonlocal expecting_name
        for tok in fragment.split():
            core = tok.strip(".,;:!?*\"'").lower()
            if not core:
                continue
            g = gloss_of.get(core)
            if g is None:
                if expecting_name and not name_forms.form_errors(core):
                    out.append({core})
                    expecting_name = False
                    continue
                return False
            g = re.sub(r"\s*\([^)]*\)", "", g).strip()
            is_label = g.isupper()
            if expecting_name and not is_label:
                out.append({core})
                expecting_name = False
            elif core in NAMES:
                out.append({core, g})
            else:
                for word in g.split():
                    out.append({word})
            if core == "ne" or g in HONORIFIC_GLOSSES:
                expecting_name = True
            elif not is_label:
                expecting_name = False
        return True

    if not append_core(phi_line):
        return None
    return out


def gloss_line_tokens(gloss_line):
    """Split a gloss line and discard ordinary sentence punctuation."""
    return [
        token for raw in gloss_line.split()
        if (token := raw.strip(".,;:!?\"'"))
    ]


def check_gloss_lines(rel, text, lexicon_words, gloss_of):
    """The gloss-line lint: the line beneath a full Phi line (fenced, or
    a full-line bold example) must render each word by its lexicon gloss,
    verbatim. Guards: lines beginning with '(' are translations, next-lines
    that are themselves Phi are continuations, and a line only counts as a
    gloss line when most of its tokens come from gloss vocabulary."""
    errors = []
    gloss_vocab = set()
    for g in gloss_of.values():
        gloss_vocab.update(re.sub(r"\s*\([^)]*\)", "", g).split())
    lines = text.splitlines()
    in_fence = False
    wrong_until = -1
    for idx, line in enumerate(lines):
        if "**wrong" in line.lower():
            # deliberately ill-formed teaching examples (common-errors
            # pamphlets): the marked fence is exempt
            wrong_until = idx + 6
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if idx <= wrong_until:
            continue
        phi_src = None
        if in_fence:
            cand = re.sub(r"^\s*[A-Za-z]:\s+", "", line)
            cand, quoted = phi_foreign.strip_payloads(cand)
            cand = open_phi_brackets(cand, lexicon_words)
            if is_phi_line(cand.lower(), lexicon_words):
                phi_src = (cand, quoted)
        else:
            m = re.match(r"^\s*(?:>\s*)?\*\*([^*]+)\*\*\s*$", line)
            if m:
                cand, quoted = phi_foreign.strip_payloads(m.group(1))
                if is_phi_line(cand.lower(), lexicon_words, strict=True):
                    phi_src = (cand, quoted)
        if not phi_src or phi_src[0].lstrip().startswith("*") or idx + 1 >= len(lines):
            continue
        phi_src, quoted = phi_src
        nxt = lines[idx + 1]
        if nxt.strip().startswith("```"):
            continue
        gl = re.sub(r"^\s*(?:>\s*)?", "", nxt).strip().strip("*")
        if in_fence and "[" in gl:
            # structural brackets in a gloss line mirror those of the Phi
            gl = " ".join(gl.replace("[", " ").replace("]", " ").split())
        if not gl or gl.startswith("(") or gl[0] in "\"“":
            continue  # translation line, not a gloss line
        if is_phi_line(gl.lower(), lexicon_words):
            continue
        # A she ... sho frame's quoted words stand in the gloss line as they
        # are, between the two labels.
        gl, glossed = phi_foreign.strip_payloads(
            gl, phi_foreign.GLOSS_OPENER, phi_foreign.GLOSS_CLOSER
        )
        if quoted != glossed:
            errors.append(
                f"{rel}:{idx + 2}: gloss line must repeat the quoted words of "
                f"each she ... sho frame unchanged: expected {quoted}, got {glossed}"
            )
            continue
        actual = gloss_line_tokens(gl)
        if not actual:
            continue
        if sum(1 for t in actual if t in gloss_vocab) <= len(actual) / 2:
            continue
        expected = expected_gloss_stream(phi_src, gloss_of)
        if expected is None:
            continue
        if len(actual) != len(expected) or any(
            a not in s for a, s in zip(actual, expected)
        ):
            want = " ".join("/".join(sorted(s)) for s in expected)
            errors.append(
                f"{rel}:{idx + 2}: gloss line mismatch: expected "
                f"'{want}' got '{' '.join(actual)}'"
            )
    return errors


def check_docs(lexicon_words, paths=None, gloss_of=None, prepositions=None,
               content_words=None, slot1_rank=None, pos_by_word=None):
    errors = []
    prepositions = prepositions or set()
    content_words = content_words or set()
    slot1_rank = slot1_rank or {}
    pos_by_word = pos_by_word or {}
    roots = paths or DOC_ROOTS
    files = []
    for root in roots:
        p = PROJECT_ROOT / root
        if p.is_file():
            files.append(p)
        elif p.is_dir():
            files.extend(sorted(p.rglob("*.md")))

    for path in files:
        rel = path.relative_to(PROJECT_ROOT)
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as e:
            errors.append(f"{rel}: unreadable: {e}")
            continue
        text = phi_editions.validation_text(rel, text)
        if gloss_of:
            errors.extend(check_gloss_lines(rel, text, lexicon_words, gloss_of))
        errors.extend(syllable_breakdown_errors(rel, text))
        in_fence = False
        for lineno, line in enumerate(text.splitlines(), start=1):
            if line.strip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                # dialogue speaker labels (A:, B:) are apparatus, not Phi
                candidates = [(
                    open_phi_brackets(
                        re.sub(r"^\s*[A-Za-z]:\s+", "", line), lexicon_words
                    ),
                    False,
                    False,
                )]
            else:
                # Outside fences, Phi appears as **bold** example lines
                # (checked in full, like fenced lines) and *italic* spans
                # (prose citations: strict ratio, English commas excused).
                # Single-token spans are skipped by the ratio heuristic in
                # is_phi_line; the known-bad-word sweeps use grep directly,
                # so that limitation is covered.
                bolds = re.findall(r"\*\*([^*\n]+)\*\*", line)
                rest = re.sub(r"\*\*[^*\n]+\*\*", " ", line)
                candidates = [(c, True, False) for c in bolds]
                candidates += [
                    (c, True, True)
                    for c in re.findall(r"\*([^*\n]+)\*", rest)
                    # A syllabification gloss such as *whe.la.o* is one token
                    # with internal dots: pronunciation notation, not a Phi
                    # sentence. Its syllables can spell real words, so it
                    # would otherwise be parsed as one.
                    if not re.fullmatch(r"[a-z]+(?:\.[a-z]+)+", c.strip())
                ]
            for cand, strict, excuse_commas in candidates:
                # the quoted words of a she ... sho frame are not Phi
                cand = phi_foreign.core(cand)
                # detection is case-blind so capitalized Phi cannot hide
                if not is_phi_line(cand.lower(), lexicon_words, strict=strict):
                    continue
                visible_tokens = [
                    tok.strip(".,;:!?\"'()*")
                    for tok in cand.split()
                ]
                visible_name_indices = name_forms.marked_atom_indices(
                    [token.lower() for token in visible_tokens]
                )
                for index, core in enumerate(visible_tokens):
                    marked_onym = (
                        index in visible_name_indices
                        and not name_forms.form_errors(core.lower())
                    )
                    if (core and core != core.lower()
                            and (core.lower() in lexicon_words or marked_onym)):
                        errors.append(f"{rel}:{lineno}: capital letter in Phi text: '{core}' (Phi has no capitals; ne announces a name)")
                # periods only in Phi text: '?' is checked everywhere; ','
                # only on fenced lines (prose cites Phi words inside English
                # sentences whose commas are English), with parenthetical
                # annotations stripped first
                bare = re.sub(r"\([^)]*\)", "", cand)
                if "?" in bare or "!" in bare or ";" in bare or (not excuse_commas and "," in bare):
                    errors.append(f"{rel}:{lineno}: punctuation in Phi text: periods only (no commas or question marks)")
                tokens = phi_tokens(cand.lower())
                name_indices = name_forms.marked_atom_indices(tokens)
                for index, tok in enumerate(tokens):
                    if index in name_indices:
                        atom_errors = name_atom_errors(
                            tok, lexicon_words, content_words
                        )
                        if not atom_errors:
                            continue
                        errors.append(
                            f"{rel}:{lineno}: invalid productive name-form "
                            f"'{tok}': {'; '.join(atom_errors)}"
                        )
                        continue
                    if tok in lexicon_words or tok in WHITELIST:
                        continue
                    errors.append(f"{rel}:{lineno}: unknown Phi word '{tok}'")
                # Slot 1 order is canon-fixed; lines prefixed with '*' are
                # deliberately ill-formed teaching examples and are skipped.
                if not cand.lstrip().startswith("*"):
                    for run in slot1_misorders(tokens, slot1_rank):
                        errors.append(f"{rel}:{lineno}: Slot 1 order violation '{run}' (canon: Tense > Aspect > Voice > Evidentiality > Modality > Negation)")
                    for run in preposition_misplacements(
                        cand.lower(), prepositions, slot1_rank
                    ):
                        errors.append(f"{rel}:{lineno}: postposed preposition near '{run}' (canon: every preposition precedes its object)")
                    for run in purpose_frame_misplacements_in_line(cand.lower()):
                        errors.append(f"{rel}:{lineno}: postposed purpose frame near '{run}' (canon: lila and its dependent clause precede the main clause)")
                    for run in asserted_quantity_tier_stacks(
                        cand.lower(), pos_by_word
                    ):
                        errors.append(
                            f"{rel}:{lineno}: quantity-tier stack '{run}' "
                            "(canon: lo, numerals, and quantifiers are "
                            "alternative quantity strategies)"
                        )
                    candidate_tokens = phi_tokens(cand.lower())
                    has_opener = any(
                        token in COMPLEMENT_PAIRS for token in candidate_tokens
                    )
                    has_closer = any(
                        token in COMPLEMENT_CLOSERS for token in candidate_tokens
                    )
                    complete_candidate = (
                        "[" not in cand
                        and "]" not in cand
                        and (not strict or cand.rstrip().endswith("."))
                    )
                    if complete_candidate and (has_opener or has_closer):
                        for frame_error in complement_frame_errors(
                            cand, pos_by_word
                        ):
                            errors.append(
                                f"{rel}:{lineno}: {frame_error}"
                            )
                    if complete_candidate and SLOT0_WORDS.intersection(
                        candidate_tokens
                    ):
                        for frame_error in slot0_frame_errors(cand):
                            errors.append(
                                f"{rel}:{lineno}: {frame_error}"
                            )
                    if complete_candidate and DISCOURSE_MARKERS.intersection(
                        candidate_tokens
                    ):
                        for frame_error in discourse_frame_errors(cand):
                            errors.append(
                                f"{rel}:{lineno}: {frame_error}"
                            )
                    if complete_candidate and "lu" in candidate_tokens:
                        for frame_error in conditional_frame_errors(
                            cand, pos_by_word
                        ):
                            errors.append(
                                f"{rel}:{lineno}: {frame_error}"
                            )
            # IPA citations: a line that names a known word in backticks
            # and quotes exactly one /.../ transcription must quote that
            # word's canonical IPA. Single phonemes (/m/) and slashed
            # English words (/whom/) are not word transcriptions.
            if not in_fence:
                ipa_cites = re.findall(r"/[ˈ.\wä̞θʃɸʍ̪]+/", line)
                if len(ipa_cites) == 1:
                    named = [w for w in re.findall(r"`([a-z]+)`", line)
                             if w in lexicon_words]
                    inner = ipa_cites[0].strip("/")
                    if named and len(inner) > 1:
                        want = canonical_ipa(named[0])
                        is_word_cite = (
                            "." in inner or "ˈ" in inner
                            or (want and set(inner) <= set(want))
                        )
                        if want and is_word_cite and ipa_cites[0] != want:
                            errors.append(
                                f"{rel}:{lineno}: IPA for `{named[0]}` is "
                                f"{ipa_cites[0]}, canonical is {want}"
                            )
    return errors


def check_active_prose(paths=None):
    """Check active Markdown while deliberately leaving archive untouched."""
    roots = paths or ACTIVE_PROSE_ROOTS
    files = set()
    for root in roots:
        path = PROJECT_ROOT / root
        if path.is_file() and path.suffix == ".md":
            files.add(path)
        elif path.is_dir():
            files.update(path.rglob("*.md"))

    errors = []
    for path in sorted(files):
        rel = path.relative_to(PROJECT_ROOT)
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as error:
            errors.append(f"{rel}: unreadable: {error}")
            continue
        errors.extend(prohibited_prose_errors(rel, text))
    return errors


# ---------------------------------------------------------------------------
# Collision helper (for new coinages)
# ---------------------------------------------------------------------------

def edit_distance_leq1(a, b):
    if a == b:
        return True
    la, lb = len(a), len(b)
    if abs(la - lb) > 1:
        return False
    if la == lb:
        return sum(x != y for x, y in zip(a, b)) == 1
    if la > lb:
        a, b, la, lb = b, a, lb, la
    i = j = diffs = 0
    while i < la and j < lb:
        if a[i] != b[j]:
            diffs += 1
            if diffs > 1:
                return False
            j += 1
        else:
            i += 1
            j += 1
    return True


def sound_units(word):
    """Split a word into its sounds, a fricative digraph counting as one."""
    units = []
    i = 0
    while i < len(word):
        step = 2 if word[i : i + 2] in DIGRAPHS else 1
        units.append(word[i : i + step])
        i += step
    return units


def sound_distance_leq1(a, b):
    """True when two words differ by at most one sound.

    The letter count alone reads `th` against `m` as two changes, though
    a listener hears one. Counting in sounds closes that gap.
    """
    return edit_distance_leq1(sound_units(a), sound_units(b))


def one_step_apart(a, b):
    """The collision test: one sound apart, or one letter apart."""
    return sound_distance_leq1(a, b) or edit_distance_leq1(a, b)


def word_ending(syllables):
    """The stressed vowel and all that follows it: the part of a word that rhymes."""
    if len(syllables) < 2:
        return None
    return syllables[-2][-1] + syllables[-1]


def shape_report(content, candidate):
    """Say how full a candidate's ending and opening already are.

    `content` maps every content word to its syllables. The counts leave the
    candidate itself out, so an existing word can be asked about too. The
    lines are information for whoever is choosing a form; nothing here blocks.
    """
    syllables = syllabify(candidate) or []
    if len(syllables) < 2:
        return []
    others = {
        word: syls for word, syls in content.items() if word != candidate and syls
    }
    endings = Counter(
        ending for syls in others.values() if (ending := word_ending(syls))
    )
    openings = Counter(syls[0] for syls in others.values())
    onsets = Counter(syls[0][:-1] or "(none)" for syls in others.values())

    def fullest(counter, shown, mark):
        return ", ".join(mark(key) + f" {count}" for key, count in counter.most_common(shown))

    def place(counter, key):
        return 1 + sum(1 for count in counter.values() if count > counter[key])

    ending = word_ending(syllables)
    opening = syllables[0]
    onset = opening[:-1] or "(none)"
    lines = [
        f"Ending -{ending}: {endings[ending]} other content word(s) end this way "
        f"(place {place(endings, ending)} of {len(endings) + (ending not in endings)} "
        f"endings; fullest: {fullest(endings, 5, lambda key: '-' + key)}).",
        f"Opening {opening}-: {openings[opening]} other content word(s) begin with "
        f"this syllable (fullest: {fullest(openings, 3, lambda key: key + '-')}).",
        f"First sound {onset}: {onsets[onset]} other content word(s); the range runs from "
        f"{onsets.most_common()[-1][0]} {onsets.most_common()[-1][1]} to "
        f"{onsets.most_common(1)[0][0]} {onsets.most_common(1)[0][1]}.",
    ]
    return lines


def neighbors_report(entries, candidate):
    """Print every lexicon word one sound or one letter from `candidate`."""
    phon = check_word_phonology(candidate)
    if phon:
        print(f"'{candidate}' is not phonotactically legal: {'; '.join(phon)}")
        return 1
    for line in shape_report(
        {
            data["word"]: data.get("syllables", []) for rel, data in entries
            if len(rel.parts) > 1 and rel.parts[1] == "content" and "word" in data
        },
        candidate,
    ):
        print(line)
    hits = []
    for rel, data in entries:
        w = data.get("word", "")
        if one_step_apart(candidate, w):
            hits.append((w, data.get("gloss", ""), data.get("pos", ""), rel))
    content = {
        data["word"]: data.get("syllables", []) for rel, data in entries
        if len(rel.parts) > 1 and rel.parts[1] == "content" and "word" in data
    }
    content[candidate] = syllabify(candidate) or []
    echoes = sorted(
        other
        for pair in contained_word_pairs(content) if candidate in pair
        for other in pair if other != candidate
    )
    if echoes:
        print(
            f"'{candidate}' contains or is contained in: {', '.join(echoes)}. "
            "If the kinship is meant, record it in lexical_relations in both "
            "entries; otherwise choose another form."
        )
    if not hits:
        print(f"'{candidate}' is legal and has no neighbor one sound or one letter away. Clear to coin.")
        return 0
    print(f"'{candidate}' has {len(hits)} close neighbor(s):")
    for w, gloss, pos, rel in hits:
        marker = "  EXACT" if w == candidate else "  ~"
        print(f"{marker} {w:12} {gloss:20} [{pos}]  {rel}")
    return 1


def name_report(entries, candidate):
    """Validate one proposed productive onym for direct use after ``ne``."""
    lexicon_words = {data.get("word", "") for _, data in entries}
    content_words = {
        data.get("word", "") for rel, data in entries
        if len(rel.parts) > 1 and rel.parts[1] == "content"
    }
    errors = name_atom_errors(candidate, lexicon_words, content_words)
    if errors:
        print(f"'{candidate}' is not a valid productive name-form: "
              f"{'; '.join(errors)}")
        return 1
    syllables = name_forms.syllabify(candidate) or []
    if candidate in content_words:
        print(
            f"'{candidate}' is a listed content word and may be borne as "
            f"a name after ne ({'.'.join(syllables)})."
        )
    else:
        print(
            f"'{candidate}' is a valid productive name-form after ne "
            f"({'.'.join(syllables)}); it does not become a lexicon word."
        )
    return 0


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def check_compound_registry(lexicon_words):
    """The compound registry stays in step with the lexicon and its
    generated Part VII page: every member word exists, no row repeats,
    and the reference page matches what the registry would generate."""
    errors = []
    compounds = compound_registry.load_compounds()
    if not compounds:
        errors.append("documents/reference/compounds.md: no registry rows parsed")
    seen = set()
    for c in compounds:
        if c["compound"] in seen:
            errors.append(
                f"documents/reference/compounds.md: duplicate registry row for `{c['compound']}`"
            )
        seen.add(c["compound"])
        for token in c["tokens"]:
            if token not in lexicon_words:
                errors.append(
                    f"documents/reference/compounds.md: compound `{c['compound']}` "
                    f"uses '{token}', which is not in the lexicon"
                )
    expected = generate_reference.compounds_reference(compounds)
    if (not GENERATED_COMPOUNDS_FILE.exists()
            or GENERATED_COMPOUNDS_FILE.read_text(encoding="utf-8") != expected):
        errors.append(
            "manual/part7_reference/compounds.md is stale; "
            "rerun: python3 scripts/generate_reference.py"
        )
    return errors


def check_content_catalogues():
    """The text, collection, and pamphlet shelves match their catalogues."""
    errors = []
    try:
        text_catalogue = content_catalogues.load_text_catalogue(PROJECT_ROOT)
    except content_catalogues.CatalogueError as exc:
        errors.extend(exc.errors)
    else:
        try:
            content_catalogues.load_text_collection_catalogues(
                PROJECT_ROOT, text_catalogue
            )
        except content_catalogues.CatalogueError as exc:
            errors.extend(exc.errors)
    try:
        content_catalogues.load_pamphlet_catalogue(PROJECT_ROOT)
    except content_catalogues.CatalogueError as exc:
        errors.extend(exc.errors)
    return errors


def main():
    parser = argparse.ArgumentParser(description="Phi language validator")
    parser.add_argument("command", nargs="?", default="check",
                        choices=["check", "neighbors", "name"],
                        help="check (default), neighbors WORD, or name FORM")
    parser.add_argument("word", nargs="?",
                        help="candidate for 'neighbors' or 'name'")
    parser.add_argument("--lexicon-only", action="store_true")
    parser.add_argument("--docs-only", action="store_true")
    parser.add_argument("--paths", nargs="*",
                        help="restrict doc checks to these paths (relative to repo root)")
    parser.add_argument("--show-warnings", action="store_true",
                        help="include duplicate-gloss warnings in output")
    args = parser.parse_args()

    entries, load_errors = load_lexicon()
    lexicon_words = {d.get("word", "") for _, d in entries}
    content_words = {
        d.get("word", "") for rel, d in entries
        if len(rel.parts) > 1 and rel.parts[1] == "content"
    }

    if args.command == "neighbors":
        if not args.word:
            parser.error("neighbors requires a candidate word")
        sys.exit(neighbors_report(entries, args.word))
    if args.command == "name":
        if not args.word:
            parser.error("name requires a candidate form")
        sys.exit(name_report(entries, args.word))

    errors = list(load_errors)
    warnings = []

    if not args.docs_only:
        lex_errors, lex_warnings = check_lexicon(entries)
        errors.extend(lex_errors)
        warnings.extend(lex_warnings)

    if not args.lexicon_only:
        gloss_of = {d.get("word", ""): d.get("gloss", "") for _, d in entries}
        prepositions = {
            d.get("word", "") for _, d in entries
            if d.get("pos") == "preposition"
        }
        slot1_rank = slot1_rank_map(entries)
        pos_by_word = {
            d.get("word", ""): d.get("pos", "") for _, d in entries
        }
        errors.extend(check_docs(
            lexicon_words, args.paths, gloss_of, prepositions, content_words,
            slot1_rank, pos_by_word
        ))
        errors.extend(check_active_prose(args.paths))
        if not args.paths:
            errors.extend(check_citations())
        if not args.paths or "documents/reference/compounds.md" in args.paths:
            errors.extend(check_compound_registry(lexicon_words))
        if not args.paths or any(
            Path(path).parts
            and Path(path).parts[0] in {"texts", "pamphlets"}
            for path in args.paths
        ):
            errors.extend(check_content_catalogues())

    for e in errors:
        print(f"ERROR   {e}")
    if args.show_warnings:
        for w in warnings:
            print(f"WARNING {w}")

    print(
        f"\n{len(entries)} lexicon entries checked. "
        f"{len(errors)} error(s), {len(warnings)} warning(s)"
        + ("" if args.show_warnings else " (use --show-warnings to list)")
        + "."
    )
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
