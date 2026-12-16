#!/usr/bin/env python3
"""Regression tests for the structural-reading counter."""

from pathlib import Path
import subprocess
import sys
import unittest

from phi_readings import ReadingCounter


PROJECT_ROOT = Path(__file__).resolve().parent.parent


class ReadingCounterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.counter = ReadingCounter()

    def counts(self, text):
        result = self.counter.analyse(text)
        self.assertIsNotNone(result, text)
        return result.conservative, result.full

    def test_settled_clauses_have_one_reading(self):
        for text in (
            "mia thia nila.",
            "melu to kamo.",
            "lopia tei norawhi whilie.",
            "shia to pakiro whano.",
            "mia thia ru whoraka.",
        ):
            with self.subTest(text=text):
                self.assertEqual((1, 1), self.counts(text))

    def test_a_bare_noun_chain_divides_at_every_seam(self):
        result = self.counter.analyse("phao lopia shelu theo.")
        self.assertEqual(3, result.conservative)
        self.assertEqual(
            ["[phao] [lopia shelu]", "[phao lopia] [shelu]", "[phao lopia shelu]"],
            result.clauses[0].divisions,
        )
        self.assertEqual(["noun then noun"], result.clauses[0].seams)

    def test_the_causative_admits_a_third_bare_phrase(self):
        self.assertEqual((4, 4), self.counts("phao lopia shelu ka theo."))

    def test_a_pronoun_begins_its_phrase(self):
        self.assertEqual((1, 1), self.counts("mia shia lea whiru ma nila."))

    def test_canon_settles_the_pronoun_before_nai(self):
        self.assertEqual((1, 1), self.counts("mia lohau nai."))
        self.assertEqual(1, self.counts("mia lea lohau whelao nai.")[0])

    def test_manner_or_object_without_a_slot_one_stack(self):
        result = self.counter.analyse("shia whelao thumela.")
        self.assertEqual((2, 2), (result.conservative, result.full))
        self.assertEqual(["[shia] <whelao>", "[shia] [whelao]"], result.clauses[0].divisions)
        self.assertEqual(["manner or object"], result.clauses[0].seams)

    def test_pronoun_possession_requires_a_link(self):
        for phrase in ("mia nohero", "mia lea nohero"):
            self.assertEqual((1, 1), self.counts(phrase + " to helui."))
        self.assertEqual((1, 1), self.counts("mia nosa thole."))
        first = ReadingCounter(bare_possessors=True)
        self.assertEqual(2, first.analyse("mia nohero to helui.").full)
        self.assertEqual(2, first.analyse("mia nosa thole.").conservative)

    def test_only_the_object_opener_splits_a_possible_compound(self):
        for text in ("lopia kowhela misharo.", "si lopia kowhela misharo.",
                     "lopia kowhela te misharo."):
            self.assertEqual((2, 2), self.counts(text))
        for text in ("lopia na kowhela misharo.", "lopia kowhela na wheo misharo.",
                     "mia thia lothea.", "mia na melu lea lo shelu theo.",
                     "mia melu theomi.", "mia lea melu theomi.",
                     "mia thia lea rilano thekao.", "no thia lea shelu theo.",
                     "no na thia lea shelu theo.", "mia na whu thia to kealo te theo.",
                     "wheo na melu lea lopia ka nulae.",
                     "phao tha lopia lea melu na shelu theo tho pilewha.",
                     "mia lea melu lea shelu ha nai.", "shia na shena thumela.",
                     "shia te shena thumela.", "whu si mia nila miona ha nai.",
                     "whu na mia nila miona ha nai."):
            result = self.counter.analyse(text)
            self.assertFalse(result.unmodelled, text)
            self.assertEqual((1, 1), (result.conservative, result.full), text)

    def test_linked_nouns_cannot_be_split_into_two_roles(self):
        self.assertEqual(
            ["[wheo lea melu] [lopia]", "[wheo lea melu lopia]"],
            self.counter.analyse("wheo lea melu lopia lomare.").clauses[0].divisions,
        )
        self.assertEqual(
            ["[wheo] [melu lea lopia]", "[wheo melu lea lopia]"],
            self.counter.analyse("wheo melu lea lopia lomare.").clauses[0].divisions,
        )

    def test_a_prepositional_phrase_has_no_marked_end(self):
        result = self.counter.analyse("mia mua whomu shelu theo.")
        self.assertEqual(
            ["[mia] [mua whomu] [shelu]", "[mia] [mua whomu shelu]"],
            result.clauses[0].divisions,
        )

    def test_dependent_material_may_end_in_more_than_one_place(self):
        result = self.counter.analyse("lao pheralu ruela whirua nai.")
        self.assertEqual(2, result.conservative)
        self.assertEqual([("adverbial", 2)], [(j.kind, j.alternatives) for j in result.joins])
        result = self.counter.analyse("tei thia shua mia so hasi.")
        self.assertEqual([("adverbial", 2)], [(j.kind, j.alternatives) for j in result.joins])

    def test_quoted_sentences_count_as_sentences_of_their_own(self):
        parts = self.counter.analyse_sentences(
            "ne kulo sha lia. mia melu lea shelu so theo sho to haolu."
        )
        self.assertEqual(
            [("ne kulo sha... sho to haolu.", 1), ("lia.", 1), ("mia melu lea shelu so theo.", 1)],
            [(part.text, part.conservative) for part in parts],
        )

    def test_a_quotation_before_a_noun_stays_in_that_nouns_phrase(self):
        result = self.counter.analyse("lopia sha lumeo sho phelui to theo.")
        clause = result.clauses[0]
        self.assertEqual(
            ["[lopia] [sha lumeo sho phelui]", "[lopia sha lumeo sho phelui]"],
            clause.divisions,
        )
        self.assertNotIn("[lopia sha lumeo sho] [phelui]", clause.divisions)
        # A quotation with no noun after it is still a phrase of its own.
        self.assertEqual((1, 1), self.counts("shia sha lia sho to haolu."))

    def test_the_object_particle_keeps_ka_and_ke_apart(self):
        # Without na the same words fit the causative and the inferential.
        self.assertEqual(2, self.counts("phao lopia to ka nulae.")[0])
        self.assertEqual(2, self.counts("phao lopia to ke nulae.")[0])
        # With na before the caused participant one reading is left.
        self.assertEqual((1, 1), self.counts("phao na lopia to ka nulae."))

    def test_a_she_frame_divides_as_a_sha_frame_does(self):
        self.assertEqual((1, 1), self.counts("shia she bonjour sho to haolu."))
        result = self.counter.analyse("lopia she croissant sho napa to nuola.")
        self.assertEqual(
            ["[lopia] [she sho napa]", "[lopia she sho napa]"],
            result.clauses[0].divisions,
        )

    def test_opener_what_if_closes_the_seam_before_a_slot_two_word(self):
        self.assertEqual((2, 2), self.counts("phao ha shelu theo."))
        strict = ReadingCounter(openers=frozenset({"ha", "ra", "lo"}))
        self.assertEqual(1, strict.analyse("phao ha shelu theo.").conservative)

    def test_the_object_particle_settles_where_the_object_begins(self):
        for text in (
            "phao na lopia lea shelu theo.",
            "phao lea lopia na shelu theo.",
            "shia na whelao thumela.",
            "mia mua whomu na shelu theo.",
            "mia na nohero to helui.",
        ):
            with self.subTest(text=text):
                self.assertEqual((1, 1), self.counts(text))

    def test_the_subject_particle_settles_where_a_main_clause_begins(self):
        open_join = self.counter.analyse("lao pheralu ruela whirua nai.")
        self.assertEqual([2], [join.alternatives for join in open_join.joins])
        marked = self.counter.analyse("lao pheralu si ruela whirua nai.")
        self.assertEqual([1], [join.alternatives for join in marked.joins])
        self.assertEqual(1, marked.conservative)
        # It marks where the subject begins, not where it ends.
        self.assertEqual(3, self.counts("si phao lopia shelu theo.")[0])
        self.assertEqual((1, 1), self.counts("si phao na lopia lea shelu theo."))

    def test_the_verb_opener_separates_object_from_manner(self):
        self.assertEqual(2, self.counts("shia whelao thumela.")[0])
        self.assertEqual((1, 1), self.counts("shia te whelao thumela."))
        self.assertEqual(1, self.counts("shia whelao te thumela.")[0])

    def test_a_lone_deictic_ends_its_phrase(self):
        for text in (
            "ha ra to nila.",
            "ha ra lopia to nila.",
            "ha na lopia to nila.",
            "ra me lopia to nila.",
        ):
            with self.subTest(text=text):
                self.assertEqual((1, 1), self.counts(text))

    def test_the_other_pronoun_begins_its_phrase_as_shia_does(self):
        self.assertEqual((1, 1), self.counts("mia hia lea whiru ma nila."))
        self.assertEqual((1, 1), self.counts("shia roa hia to pa rato."))

    def test_a_causee_before_a_marked_object_may_still_join_the_subject(self):
        result = self.counter.analyse("phao lopia na shelu ka theo.")
        self.assertEqual(
            ["[phao] [lopia] [na shelu]", "[phao lopia] [na shelu]"],
            result.clauses[0].divisions,
        )

    def test_a_sentence_that_does_not_parse_has_no_count(self):
        self.assertIsNone(self.counter.analyse("mia shua mia."))

    def test_cli_shows_the_divisions(self):
        completed = subprocess.run(
            [
                sys.executable,
                str(PROJECT_ROOT / "scripts" / "audit_phrase_readings.py"),
                "--sentence",
                "phao lopia shelu theo.",
            ],
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(0, completed.returncode, completed.stdout + completed.stderr)
        self.assertIn("readings: 3 conservative, 3 full", completed.stdout)
        self.assertIn("[phao lopia] [shelu]", completed.stdout)


if __name__ == "__main__":
    unittest.main()
