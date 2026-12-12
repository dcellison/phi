#!/usr/bin/env python3
"""Regression tests for the executable Phi vocabulary schema."""

import copy
import re
import unittest

from jsonschema import Draft202012Validator

import validate_examples
import vocabulary_prose_coverage


class VocabularySchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.entries, errors = validate_examples.load_lexicon()
        if errors:
            raise AssertionError("\n".join(errors))
        cls.by_word = {data["word"]: data for _rel, data in cls.entries}

    def assert_invalid(self, entry, message_part=None):
        errors = validate_examples.entry_schema_errors(entry)
        self.assertTrue(errors)
        if message_part:
            self.assertTrue(
                any(message_part in error for error in errors),
                f"{message_part!r} not found in {errors}",
            )

    def target_entry(self, word="sileta"):
        entry = copy.deepcopy(self.by_word[word])
        notes = {
            "sileta": (
                "The word opens with a narrow 'si', rests its stress on 'le', "
                "and closes with dental contact in 'ta'."
            ),
            "to": "The tongue meets the teeth for 't', then releases into rounded 'o'.",
            "kia": (
                "The back of the tongue closes for 'k', releases into 'i', "
                "and keeps final 'a' in a separate syllable."
            ),
        }
        examples = {
            "sileta": {
                "phi": "sileta kerui nai.",
                "translation": "The sun is bright.",
            },
            "to": {"phi": "mia to nai.", "translation": "I was."},
            "kia": {"phi": "kia.", "translation": "Hello."},
        }
        entry["articulatory_notes"] = notes[word]
        entry["examples"] = [examples[word]]
        return entry

    def test_schema_uses_and_satisfies_draft_2020_12(self):
        self.assertEqual(
            validate_examples.VOCABULARY_SCHEMA["$schema"],
            "https://json-schema.org/draft/2020-12/schema",
        )
        Draft202012Validator.check_schema(validate_examples.VOCABULARY_SCHEMA)

    def test_current_lexicon_satisfies_schema(self):
        for rel, entry in self.entries:
            with self.subTest(path=rel):
                self.assertEqual(validate_examples.entry_schema_errors(entry), [])

    def test_gloss_lint_checks_parenthetical_disambiguators(self):
        words = set(self.by_word)
        glosses = {
            word: entry["gloss"] for word, entry in self.by_word.items()
        }
        text = "```\nmuene whomu nai.\nplain (unadorned) home be.\n```"
        errors = validate_examples.check_gloss_lines(
            "example.md", text, words, glosses
        )
        self.assertEqual(len(errors), 1)
        self.assertIn("gloss line mismatch", errors[0])

    def test_gloss_lint_reads_around_the_quoted_words_of_a_she_frame(self):
        words = set(self.by_word)
        glosses = {
            word: entry["gloss"] for word, entry in self.by_word.items()
        }
        good = (
            "```\nshia she bonjour sho to haolu.\n"
            "3SG FOREIGN.COMP bonjour QUOT.COMP.CLOSE PST speak.\n```"
        )
        self.assertEqual(
            validate_examples.check_gloss_lines("example.md", good, words, glosses),
            [],
        )
        changed = good.replace("FOREIGN.COMP bonjour", "FOREIGN.COMP hello")
        errors = validate_examples.check_gloss_lines(
            "example.md", changed, words, glosses
        )
        self.assertEqual(len(errors), 1)
        self.assertIn("quoted words", errors[0])
        wrong_label = good.replace("PST speak", "PST utter")
        errors = validate_examples.check_gloss_lines(
            "example.md", wrong_label, words, glosses
        )
        self.assertEqual(len(errors), 1)
        self.assertIn("gloss line mismatch", errors[0])

    def test_gloss_lint_still_skips_parenthetical_translations(self):
        words = set(self.by_word)
        glosses = {
            word: entry["gloss"] for word, entry in self.by_word.items()
        }
        text = "```\nmuene whomu nai.\n(The house is plain.)\n```"
        self.assertEqual(
            validate_examples.check_gloss_lines(
                "example.md", text, words, glosses
            ),
            [],
        )

    def test_shape_report_counts_ending_and_opening(self):
        self.assertEqual(validate_examples.word_ending(["ke", "lu"]), "elu")
        self.assertEqual(validate_examples.word_ending(["phe", "lu", "i"]), "ui")
        self.assertIsNone(validate_examples.word_ending(["she"]))
        content = {
            "kelu": ["ke", "lu"],
            "shelu": ["she", "lu"],
            "kelome": ["ke", "lo", "me"],
            "noa": ["no", "a"],
        }
        lines = validate_examples.shape_report(content, "kemelu")
        self.assertEqual(len(lines), 3)
        self.assertIn("Ending -elu: 2 other content word(s)", lines[0])
        self.assertIn("Opening ke-: 2 other content word(s)", lines[1])
        self.assertIn("First sound k: 2 other content word(s)", lines[2])
        # A word already in the lexicon is left out of its own counts.
        self.assertIn("Ending -elu: 1 other", validate_examples.shape_report(content, "kelu")[0])
        # A one-syllable form has no ending to report.
        self.assertEqual(validate_examples.shape_report(content, "she"), [])

    def test_part_of_speech_is_one_scalar_value(self):
        entry = copy.deepcopy(self.by_word["sileta"])
        entry["pos"] = [entry["pos"]]
        self.assert_invalid(entry, "is not of type 'string'")

    def test_content_word_requires_semantic_domains(self):
        entry = copy.deepcopy(self.by_word["sileta"])
        del entry["semantic_domains"]
        self.assert_invalid(entry, "semantic_domains")

    def test_semantic_domain_identifiers_match_the_catalogue(self):
        expected = {
            "activity",
            "aesthetic",
            "cognition",
            "communication",
            "community",
            "creation",
            "emotion",
            "ethics",
            "nature",
            "physical",
            "quantity",
            "ritual",
            "spatial",
            "temporal",
            "wisdom",
        }
        domain_schema = validate_examples.VOCABULARY_SCHEMA["properties"][
            "semantic_domains"
        ]
        actual = set(domain_schema["propertyNames"]["enum"])
        self.assertEqual(actual, expected)

    def test_retired_dialogue_domain_is_rejected(self):
        entry = copy.deepcopy(self.by_word["sileta"])
        entry["semantic_domains"] = {"dialogue": "retired identifier"}
        self.assert_invalid(entry, "semantic_domains")

    def test_retired_tags_field_is_rejected(self):
        entry = copy.deepcopy(self.by_word["sileta"])
        entry["tags"] = entry["semantic_domains"]
        self.assert_invalid(entry, "Additional properties")

    def test_slot_1_particle_requires_rank(self):
        entry = copy.deepcopy(self.by_word["to"])
        del entry["slot1_rank"]
        self.assert_invalid(entry, "slot1_rank")

    def test_rank_is_forbidden_outside_slot_1(self):
        entry = copy.deepcopy(next(
            data for _rel, data in self.entries
            if data.get("pos") == "particle" and data.get("slot") == 0
        ))
        entry["slot1_rank"] = "tense"
        self.assert_invalid(entry, "should not be valid")

    def test_a_verb_requires_valency(self):
        entry = copy.deepcopy(self.by_word["nila"])
        del entry["valency"]
        self.assert_invalid(entry, "valency")

    def test_valency_is_forbidden_outside_verbs(self):
        entry = copy.deepcopy(self.by_word["shelu"])
        entry["valency"] = "transitive"
        self.assert_invalid(entry, "should not be valid")

    def test_valency_takes_only_its_four_values(self):
        entry = copy.deepcopy(self.by_word["nila"])
        entry["valency"] = "ditransitive"
        self.assert_invalid(entry, "ditransitive")

    def test_valency_values_cover_every_verb(self):
        counts = {}
        for _rel, data in self.entries:
            if data.get("pos") == "verb":
                counts[data["valency"]] = counts.get(data["valency"], 0) + 1
        self.assertEqual({"nai", "kelu"}, {
            data["word"] for _rel, data in self.entries if data.get("valency") == "complement"
        })
        self.assertGreater(counts["transitive"], counts["intransitive"])
        self.assertIn("both", counts)

    def test_slot_1_metadata_matches_canonical_categories(self):
        expected = {
            # hu, the verb opener, is entered in the tense place and claims no time.
            "tense": {"to", "so", "hu"},
            "aspect": {"ki", "si", "pa", "te", "ro"},
            "voice": {"se", "ka"},
            "evidentiality": {"hi", "ke", "ti", "ho"},
            "modality": {"po", "na"},
            "negation": {"ma"},
        }
        actual = {rank: set() for rank in expected}
        for _rel, entry in self.entries:
            if entry.get("slot") == 1:
                actual[entry["slot1_rank"]].add(entry["word"])
        self.assertEqual(actual, expected)

    def test_slot_1_order_check_uses_entry_metadata(self):
        ranks = validate_examples.slot1_rank_map(self.entries)
        self.assertEqual(
            validate_examples.slot1_misorders(
                "to ki se hi po ma".split(), ranks
            ),
            [],
        )
        self.assertEqual(
            validate_examples.slot1_misorders("ma to".split(), ranks),
            ["ma to"],
        )
        self.assertEqual(
            validate_examples.slot1_misorders("se ka".split(), ranks),
            [],
        )

    def test_plural_cannot_stack_with_numerals_or_quantifiers(self):
        pos_by_word = {
            data["word"]: data["pos"] for _rel, data in self.entries
        }
        invalid = (
            "lo sheloi lopia",
            "sheloi lo lopia",
            "lo ri melu",
            "ri lo melu",
            "lo ta shao shiro",
            "ta shao lo shiro",
            "ta ra lo haluma",
            "theula ra lo haluma",
            "sheloi mo serao lo thena",
        )
        for phrase in invalid:
            with self.subTest(phrase=phrase):
                self.assertTrue(
                    validate_examples.quantity_tier_stacks(
                        phrase.split(), pos_by_word
                    )
                )

        valid = (
            "lo mia",
            "lo shiro",
            "ha lo thena",
            "sheloi lopia",
            "ri melu",
            "ta shao shiro",
            "ra theula haluma",
            "ta haluma thoa ra lo haluma",
            "sheloi miona lo thena phelu",
        )
        for phrase in valid:
            with self.subTest(phrase=phrase):
                self.assertEqual(
                    validate_examples.quantity_tier_stacks(
                        phrase.split(), pos_by_word
                    ),
                    [],
                )

        self.assertEqual(
            validate_examples.asserted_quantity_tier_stacks(
                "*lo ri melu", pos_by_word
            ),
            [],
        )
        self.assertTrue(
            validate_examples.asserted_quantity_tier_stacks(
                "lo ri melu.", pos_by_word
            )
        )
        self.assertEqual(
            validate_examples.asserted_quantity_tier_stacks(
                "lo shiro nai. ri melu shua.", pos_by_word
            ),
            [],
        )

        lexicon_words = set(self.by_word)
        content_words = {
            data["word"]
            for rel, data in self.entries
            if rel.parts[1] == "content"
        }
        prepositions = {
            data["word"]
            for _rel, data in self.entries
            if data.get("pos") == "preposition"
        }
        errors = validate_examples.structured_example_errors(
            "test",
            0,
            "lo sheloi miona shua.",
            lexicon_words,
            content_words,
            prepositions,
            validate_examples.slot1_rank_map(self.entries),
            pos_by_word,
        )
        self.assertTrue(
            any("quantity-tier stack" in error for error in errors)
        )
        repeated = validate_examples.structured_example_errors(
            "test",
            0,
            "shia shia whomu to nila.",
            lexicon_words,
            content_words,
            prepositions,
            validate_examples.slot1_rank_map(self.entries),
            pos_by_word,
        )
        self.assertTrue(any("beside itself" in error for error in repeated))

    def test_purpose_frame_precedes_what_it_modifies(self):
        self.assertEqual(
            validate_examples.purpose_frame_misplacements(
                "lila mia shonela mia theo".split()
            ),
            [],
        )
        self.assertEqual(
            validate_examples.purpose_frame_misplacements(
                "thelao lila mia shonela mia theo".split()
            ),
            [],
        )
        self.assertEqual(
            validate_examples.purpose_frame_misplacements(
                "mia tha lila shia shonela shia theo tho remo".split()
            ),
            [],
        )
        self.assertEqual(
            validate_examples.purpose_frame_misplacements(
                "mia theo nela lila shia shonela shia haolu".split()
            ),
            [],
        )
        self.assertTrue(
            validate_examples.purpose_frame_misplacements(
                "mia theo lila mia shonela".split()
            )
        )
        self.assertTrue(
            validate_examples.purpose_frame_misplacements(
                "mia tha shia theo lila shia shonela tho remo".split()
            )
        )
        self.assertTrue(
            validate_examples.purpose_frame_misplacements(
                "mia tha shia theo nela shia haolu tho lila mia shonela mia remo".split()
            )
        )
        self.assertEqual(
            validate_examples.purpose_frame_misplacements(
                "thia lila whepu ralu nai".split()
            ),
            [],
        )
        self.assertEqual(
            validate_examples.purpose_frame_misplacements(
                "thia lila whepu ralu nai nela mia nulae".split()
            ),
            [],
        )
        for sentence in (
            "mia lila whepu naseme nai",
            "mia lila thalo tiale nai",
            "mia lila thalo tiale ma nai",
            "mia lila whepu naseme to nai",
            "mia lue ha seruni lila naphe naseme nai",
            # The frame may close with kelu, for entering the state (D195).
            "mia lila whepu naseme kelu",
            "mia lila theo tiale pa kelu",
        ):
            with self.subTest(sentence=sentence):
                self.assertEqual(
                    validate_examples.purpose_frame_misplacements(
                        sentence.split()
                    ),
                    [],
                )
        for sentence in (
            "mia lila whepu siora nai",
            "mia lila whepu siora kelu",
            "mia whepu lila thalo tiale",
        ):
            with self.subTest(sentence=sentence):
                self.assertTrue(
                    validate_examples.purpose_frame_misplacements(
                        sentence.split()
                    )
                )

    def test_empty_required_prose_is_rejected(self):
        entry = copy.deepcopy(self.by_word["sileta"])
        entry["description"] = ""
        self.assert_invalid(entry, "should be non-empty")

    def test_target_prose_contract_is_valid(self):
        for word in ("sileta", "to", "kia"):
            with self.subTest(word=word):
                entry = self.target_entry(word)
                entry.pop("sound_symbolism", None)
                entry.pop("pillars", None)
                self.assertEqual(validate_examples.entry_schema_errors(entry), [])

    def test_articulatory_notes_are_required_even_with_sound_symbolism(self):
        entry = self.target_entry()
        entry["sound_symbolism"] = "The open ending gives the word an audible lift."
        del entry["articulatory_notes"]
        self.assert_invalid(entry, "articulatory_notes")

    def test_structured_examples_are_required(self):
        entry = self.target_entry()
        del entry["examples"]
        self.assert_invalid(entry, "examples")

    def test_retired_prose_fields_are_rejected(self):
        for field in ("concept", "grammatical_notes"):
            with self.subTest(field=field):
                entry = self.target_entry()
                entry[field] = "Retired prose must not return."
                self.assert_invalid(entry, field)

    def test_structured_example_shape_is_closed(self):
        entry = self.target_entry()
        del entry["examples"][0]["translation"]
        self.assert_invalid(entry, "translation")
        entry = self.target_entry()
        entry["examples"][0]["gloss"] = "sun bright COP"
        self.assert_invalid(entry, "Additional properties")

    def test_structured_example_phi_shape_is_restricted(self):
        entry = self.target_entry()
        entry["examples"][0]["phi"] = "Sileta kerui nai!"
        self.assert_invalid(entry, "does not match")

    def test_collision_rule_counts_sounds_as_well_as_letters(self):
        # A fricative digraph is one sound, so these are one step apart
        # although two letters differ.
        self.assertFalse(validate_examples.edit_distance_leq1("thorume", "morume"))
        self.assertTrue(validate_examples.sound_distance_leq1("thorume", "morume"))
        self.assertTrue(validate_examples.one_step_apart("thorume", "morume"))
        self.assertTrue(validate_examples.one_step_apart("pherime", "kerime"))
        self.assertTrue(validate_examples.one_step_apart("loa", "lopha"))
        # The letter count still holds where it already applied.
        self.assertTrue(validate_examples.one_step_apart("thalo", "talo"))
        self.assertTrue(validate_examples.one_step_apart("nila", "nira"))
        # Two sounds apart is not a collision.
        self.assertFalse(validate_examples.one_step_apart("thorume", "morune"))
        self.assertEqual(
            validate_examples.sound_units("whelani"),
            ["wh", "e", "l", "a", "n", "i"],
        )

    def test_no_live_pair_is_missing_from_the_baseline(self):
        content = sorted(
            entry["word"] for rel, entry in self.entries
            if len(rel.parts) > 1 and rel.parts[1] == "content"
        )
        baseline = set()
        for line in validate_examples.MINIMAL_PAIRS_FILE.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                baseline.add(tuple(line.split()))
        live = {
            (a, b)
            for i, a in enumerate(content)
            for b in content[i + 1:]
            if abs(len(a) - len(b)) <= 2 and validate_examples.one_step_apart(a, b)
        }
        self.assertEqual(live, baseline)
        liquid_pairs = [
            (a, b) for a, b in live
            if len(a) == len(b)
            and sum(x != y for x, y in zip(a, b)) == 1
            and any({x, y} == {"l", "r"} for x, y in zip(a, b) if x != y)
        ]
        self.assertEqual(liquid_pairs, [])
        units = validate_examples.sound_units
        breath_pairs = [
            (a, b) for a, b in live
            if len(units(a)) == len(units(b))
            and [{x, y} for x, y in zip(units(a), units(b)) if x != y] == [{"ph", "th"}]
        ]
        self.assertEqual(breath_pairs, [])
        lip_pairs = [
            (a, b) for a, b in live
            if len(units(a)) == len(units(b))
            and [{x, y} for x, y in zip(units(a), units(b)) if x != y]
            in ([{"ph", "wh"}], [{"h", "wh"}])
        ]
        self.assertEqual(lip_pairs, [])
        self.assertFalse([w for w in content if re.search(r"w(?!h)", w)])

    def test_cited_gloss_must_match_whole_words(self):
        present = validate_examples.cited_gloss_present
        self.assertTrue(present("mean", "mean"))
        self.assertTrue(present("harmonize", "harmonize something"))
        self.assertTrue(present("side effect", "side effect"))
        self.assertFalse(present("mean", "meaning"))
        self.assertFalse(present("fall-short", "falls-short"))
        self.assertFalse(present("born", "be-born"))

    def test_sound_note_needs_three_shared_sounds_or_a_designed_set(self):
        def entry(word, note=None):
            data = {"word": word}
            if note:
                data["sound_symbolism"] = note
            return (f"vocabulary/content/{word}.json", data)

        self.assertEqual(validate_examples.word_sounds("phiwhapi"),
                         ["ph", "i", "wh", "a", "p", "i"])
        self.assertEqual(validate_examples.shared_sound_run("lumeo", "lumae"), 3)
        self.assertEqual(validate_examples.shared_sound_run("herani", "helui"), 2)
        # three sounds in a row with a named word
        self.assertEqual(validate_examples.sound_note_errors([
            entry("lumeo", "Close to 'lumae' (end)."), entry("lumae"),
        ]), [])
        # one shared syllable is too little
        errors = validate_examples.sound_note_errors([
            entry("herani", "Breathy 'he' recalls 'helui' (change)."),
            entry("helui"),
        ])
        self.assertTrue(any("fewer than 3 sounds" in error for error in errors))
        # every word a note names has to reach the floor, not only one
        errors = validate_examples.sound_note_errors([
            entry("tukiro", "Recalls 'turema' (return) and holds 'kiro' (precise)."),
            entry("turema"), entry("kiro"),
        ])
        self.assertEqual(len(errors), 1)
        self.assertIn("turema", errors[0])
        # a quoted syllable that is also a short word is not a claim of kin
        self.assertEqual(validate_examples.sound_note_errors([
            entry("kirato", "'kira' (key) is heard before final 'to'."),
            entry("kira"), entry("to"),
        ]), [])
        # a particle heard inside the word is too little
        errors = validate_examples.sound_note_errors([
            entry("hasi", "The last syllable echoes 'si'."), entry("si"),
        ])
        self.assertEqual(len(errors), 1)
        # a word of a designed set passes without a three-sound kin
        self.assertEqual(validate_examples.sound_note_errors([
            entry("sukaro", "With 'sulae' (warm) on 'su'."), entry("sulae"),
            entry("saphei", "Shares no syllable with 'nulo' (deep)."),
            entry("nulo"),
        ]), [])

    def test_every_example_contains_its_headword(self):
        entries = [
            ("vocabulary/content/ancestor.json", {
                "word": "thalume",
                "examples": [
                    {"phi": "mia lo thalume keluro.", "translation": ""},
                    {"phi": "lopia nua tenere whilie.", "translation": ""},
                ],
            }),
        ]
        errors = validate_examples.example_headword_errors(entries)
        self.assertEqual(len(errors), 1)
        self.assertIn("tenere", errors[0])

    def test_quoted_phi_in_entry_prose_has_no_capital(self):
        def entry(word, note=""):
            return (f"vocabulary/content/{word}.json",
                    {"word": word, "usage_notes": note})

        lexicon = [entry("sileta"), entry("kenua"), entry("to"), entry("pa")]
        for note, expected in (
            ("'Sileta kenua' is solar energy.", 1),
            ("'To pa' is began.", 1),
            ("'Sileta' names the sun.", 1),
            ("The pair 'sileta kenua' is solar energy.", 0),
            ("English 'To' is not Phi.", 0),
            ("The child's bowl and the elder's cup.", 0),
        ):
            with self.subTest(note=note):
                errors = validate_examples.capitalised_phi_errors(
                    lexicon + [entry("thena", note)]
                )
                self.assertEqual(len(errors), expected)

    def test_quoted_phi_phrase_in_entry_prose_parses(self):
        class FakeResult:
            def __init__(self, ok):
                self.ok = ok
                self.diagnostics = [] if ok else [type("D", (), {"code": "PHS999"})()]

        class FakeParser:
            def __init__(self):
                self.seen = []

            def parse(self, text, *, allow_fragments=False):
                self.seen.append((text, allow_fragments))
                return FakeResult("mehalu" not in text)

        def entry(word, note=""):
            return (f"vocabulary/content/{word}.json",
                    {"word": word, "description": note})

        words = [entry(w) for w in ("ma", "mehalu", "nai", "mia", "theo", "sha", "sho")]
        parser = FakeParser()
        errors = validate_examples.quoted_phrase_errors(
            words + [entry("thena", "Say 'ma mehalu nai', or 'mia theo', "
                           "or 'sha ... sho theo', or 'mia zzz nai theo'.")],
            parser,
        )
        # two words, an ellipsis, and an unknown word are not judged
        self.assertEqual(parser.seen, [("ma mehalu nai.", True)])
        self.assertEqual(len(errors), 1)
        self.assertIn("PHS999", errors[0])

    def test_syllable_breakdown_beside_a_word_joins_to_it(self):
        text = "\n".join([
            "| Word | Say it | Meaning |",
            "|---|---|---|",
            "| pelare | pe · lo · ri | bird |",
            "| whapi | wha · pi | fly |",
            "| **whekai** | whe · kai | but |",
            "| lo pelare | lo · pe · la · re | birds |",
            "# 3 · lo pelare",
        ])
        errors = validate_examples.syllable_breakdown_errors("primer/x.md", text)
        self.assertEqual(len(errors), 2)
        self.assertIn("pe · la · re", errors[0])
        self.assertIn("whe · ka · i", errors[1])

    def test_contained_words_are_found_at_syllable_boundaries(self):
        pairs = validate_examples.contained_word_pairs({
            "kanu": ["ka", "nu"],
            "kanuro": ["ka", "nu", "ro"],
            "mokanu": ["mo", "ka", "nu"],
            "nu": ["nu"],
            "kanuwha": ["ka", "nu", "wha"],
            "thanu": ["tha", "nu"],
        })
        self.assertEqual(
            pairs,
            {("kanu", "kanuro"), ("kanu", "mokanu"), ("kanu", "kanuwha")},
        )

    def test_lexical_relations_are_reciprocal_and_cover_new_containments(self):
        from pathlib import Path

        def entry(word, syllables, relations=None):
            data = {"word": word, "syllables": syllables}
            if relations:
                data["lexical_relations"] = [
                    {"word": target, "relation": "kin"} for target in relations
                ]
            return (Path("vocabulary/content") / f"{word}.json", data)

        errors, _ = validate_examples.lexical_relation_errors([
            entry("zaka", ["za", "ka"], ["zakalu"]),
            entry("zakalu", ["za", "ka", "lu"], ["zaka"]),
        ])
        self.assertEqual(errors, [])
        errors, _ = validate_examples.lexical_relation_errors([
            entry("zaka", ["za", "ka"], ["zakalu"]),
            entry("zakalu", ["za", "ka", "lu"]),
        ])
        self.assertTrue(any("does not list" in error for error in errors))
        errors, _ = validate_examples.lexical_relation_errors([
            entry("zaka", ["za", "ka"]),
            entry("zakalu", ["za", "ka", "lu"]),
        ])
        self.assertTrue(any("heard whole inside" in error for error in errors))
        errors, _ = validate_examples.lexical_relation_errors([
            entry("zaka", ["za", "ka"], ["zomu"]),
        ])
        self.assertTrue(any("not a content word" in error for error in errors))

    def test_structural_brackets_are_opened_and_placeholders_kept(self):
        words = set(self.by_word)
        opened = validate_examples.open_phi_brackets(
            "lu [whu punoa karami phelu] lo miona keiro to ma themuna.", words
        )
        self.assertNotIn("[", opened)
        self.assertIn("karami", validate_examples.phi_tokens(opened))
        nested = validate_examples.open_phi_brackets(
            "[whu ku miso [whu roe kema phoa] lo miona kema theomi] miona", words
        )
        self.assertNotIn("[", nested)
        pattern = "[operand 1] nela [operand 2] sholei."
        self.assertEqual(
            validate_examples.open_phi_brackets(pattern, words), pattern
        )
        schematic = "mia sha [...sha...sho...] sho to hea"
        self.assertEqual(
            validate_examples.open_phi_brackets(schematic, words), schematic
        )

    def test_search_terms_are_nonempty_and_unique(self):
        entry = self.target_entry()
        entry["search_terms"] = ["day star", "day star"]
        self.assert_invalid(entry, "non-unique")
        entry["search_terms"] = [""]
        self.assert_invalid(entry, "should be non-empty")

    def test_prose_coverage_states(self):
        legacy = {
            "concept": "Retired discovery label",
            "grammatical_notes": "Retired grammar prose.",
        }
        partial = copy.deepcopy(legacy)
        partial["articulatory_notes"] = "A physical pronunciation note."
        dual = self.target_entry()
        dual["concept"] = legacy["concept"]
        target = self.target_entry()
        self.assertEqual(vocabulary_prose_coverage.entry_state(legacy), "legacy")
        self.assertEqual(vocabulary_prose_coverage.entry_state(partial), "partial")
        self.assertEqual(vocabulary_prose_coverage.entry_state(dual), "dual")
        self.assertEqual(vocabulary_prose_coverage.entry_state(target), "target")

    def test_target_structured_example_passes_phi_validation(self):
        lexicon_words = set(self.by_word)
        content_words = {
            data["word"] for rel, data in self.entries if rel.parts[1] == "content"
        }
        prepositions = {
            data["word"] for _rel, data in self.entries
            if data.get("pos") == "preposition"
        }
        pos_by_word = {
            data["word"]: data["pos"] for _rel, data in self.entries
        }
        ranks = validate_examples.slot1_rank_map(self.entries)
        self.assertEqual(
            validate_examples.structured_example_errors(
                "test", 0, "sileta kerui nai.", lexicon_words,
                content_words, prepositions, ranks, pos_by_word
            ),
            [],
        )
        self.assertEqual(
            validate_examples.structured_example_errors(
                "test", 0, "mia ma nai. mia to nai.", lexicon_words,
                content_words, prepositions, ranks, pos_by_word
            ),
            [],
        )
        self.assertEqual(
            validate_examples.structured_example_errors(
                "test", 0, "kona ne ni moli. kia.", lexicon_words,
                content_words, prepositions, ranks, pos_by_word
            ),
            [],
        )
        self.assertEqual(
            validate_examples.structured_example_errors(
                "test", 0,
                "mia sha mia thia lothea. thia towhe nai sho to shemui.",
                lexicon_words, content_words, prepositions, ranks, pos_by_word
            ),
            [],
        )
        self.assertEqual(
            validate_examples.structured_example_errors(
                "test", 0, "lu thia naphe. mia towhe phaelo.",
                lexicon_words, content_words, prepositions, ranks, pos_by_word
            ),
            [],
        )
        self.assertEqual(
            validate_examples.structured_example_errors(
                "test", 0, "lu whekai thia naphe. mia towhe phaelo.",
                lexicon_words, content_words, prepositions, ranks, pos_by_word
            ),
            [],
        )
        self.assertEqual(
            validate_examples.structured_example_errors(
                "test", 0,
                "mia sha lu thia naphe. mia towhe phaelo sho to haolu.",
                lexicon_words, content_words, prepositions, ranks, pos_by_word
            ),
            [],
        )
        self.assertEqual(
            validate_examples.structured_example_errors(
                "test", 0, "pi su thia towhe nai.",
                lexicon_words, content_words, prepositions, ranks, pos_by_word
            ),
            [],
        )
        self.assertEqual(
            validate_examples.structured_example_errors(
                "test", 0, "re thia theo sola re thia sheluo.",
                lexicon_words, content_words, prepositions, ranks, pos_by_word
            ),
            [],
        )
        self.assertEqual(
            validate_examples.structured_example_errors(
                "test", 0, "pi no phoe thia kamo hasi.",
                lexicon_words, content_words, prepositions, ranks, pos_by_word
            ),
            [],
        )
        self.assertEqual(
            validate_examples.structured_example_errors(
                "test", 0, "no thelao thia whepu.",
                lexicon_words, content_words, prepositions, ranks, pos_by_word
            ),
            [],
        )
        errors = validate_examples.structured_example_errors(
            "test", 0, "sileta notaword nai.", lexicon_words,
            content_words, prepositions, ranks, pos_by_word
        )
        self.assertTrue(any("unknown Phi word 'notaword'" in error for error in errors))
        errors = validate_examples.structured_example_errors(
            "test", 0, "perola whinu kerui.", lexicon_words,
            content_words, prepositions, ranks, pos_by_word
        )
        self.assertTrue(any("sentence ends in 'kerui'" in error for error in errors))
        errors = validate_examples.structured_example_errors(
            "test", 0, "sha mia thia lothea sho.", lexicon_words,
            content_words, prepositions, ranks, pos_by_word
        )
        self.assertTrue(any("no following matrix predicate" in error for error in errors))
        errors = validate_examples.structured_example_errors(
            "test", 0, "mia tha shia whepu sano.", lexicon_words,
            content_words, prepositions, ranks, pos_by_word
        )
        self.assertTrue(any("has no matching 'tho'" in error for error in errors))
        errors = validate_examples.structured_example_errors(
            "test", 0, "mia shia whepu tho sano.", lexicon_words,
            content_words, prepositions, ranks, pos_by_word
        )
        self.assertTrue(any("has no matching opener" in error for error in errors))
        errors = validate_examples.structured_example_errors(
            "test", 0, "lu thia naphe mia towhe phaelo.", lexicon_words,
            content_words, prepositions, ranks, pos_by_word
        )
        self.assertTrue(any("no complete following consequence" in error for error in errors))
        errors = validate_examples.structured_example_errors(
            "test", 0, "mia towhe phaelo. lu thia naphe.", lexicon_words,
            content_words, prepositions, ranks, pos_by_word
        )
        self.assertTrue(any("no complete following consequence" in error for error in errors))
        errors = validate_examples.structured_example_errors(
            "test", 0, "whekai lu thia naphe. mia towhe phaelo.",
            lexicon_words, content_words, prepositions, ranks, pos_by_word
        )
        self.assertTrue(any("material before it" in error for error in errors))
        errors = validate_examples.structured_example_errors(
            "test", 0, "phoe thia kamo pi no hasi.", lexicon_words,
            content_words, prepositions, ranks, pos_by_word
        )
        self.assertTrue(any("Slot 0 'pi'" in error for error in errors))
        errors = validate_examples.structured_example_errors(
            "test", 0, "whekai re thia towhe nai.", lexicon_words,
            content_words, prepositions, ranks, pos_by_word
        )
        self.assertTrue(any("Slot 0 're'" in error for error in errors))
        errors = validate_examples.structured_example_errors(
            "test", 0, "mia whekai thia nila.", lexicon_words,
            content_words, prepositions, ranks, pos_by_word
        )
        self.assertTrue(any("discourse marker 'whekai'" in error for error in errors))
        errors = validate_examples.structured_example_errors(
            "test", 0, "mia theo nela whekai thia sheluo.", lexicon_words,
            content_words, prepositions, ranks, pos_by_word
        )
        self.assertTrue(any("discourse marker 'whekai'" in error for error in errors))
        self.assertTrue(validate_examples.structured_examples_use_word(
            "sileta", [{"phi": "sileta kerui nai."}]
        ))
        self.assertFalse(validate_examples.structured_examples_use_word(
            "sileta", [{"phi": "mia to nai."}]
        ))


if __name__ == "__main__":
    unittest.main()
