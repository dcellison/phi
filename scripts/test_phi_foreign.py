#!/usr/bin/env python3
"""Regression tests for finding the quoted words of she ... sho frames."""

import unittest

import phi_foreign


class StripPayloadTests(unittest.TestCase):
    def test_the_quoted_words_are_lifted_out(self):
        core, quoted = phi_foreign.strip_payloads("shia she bonjour sho to haolu.")
        self.assertEqual("shia she sho to haolu.", core)
        self.assertEqual(["bonjour"], quoted)

    def test_quoted_words_keep_their_own_spelling_and_punctuation(self):
        core, quoted = phi_foreign.strip_payloads(
            "shia she Ça va? Très bien. sho to haolu."
        )
        self.assertEqual("shia she sho to haolu.", core)
        self.assertEqual(["Ça va? Très bien."], quoted)

    def test_each_frame_ends_at_its_first_closer(self):
        core, quoted = phi_foreign.strip_payloads(
            "mia she saudade sho phelui nela she fado sho phelui sano."
        )
        self.assertEqual("mia she sho phelui nela she sho phelui sano.", core)
        self.assertEqual(["saudade", "fado"], quoted)

    def test_a_closer_may_carry_the_period(self):
        core, quoted = phi_foreign.strip_payloads("she bonjour sho.")
        self.assertEqual("she sho.", core)
        self.assertEqual(["bonjour"], quoted)

    def test_an_unclosed_or_empty_frame_is_left_for_the_grammar_checks(self):
        for text in ("shia she bonjour to haolu.", "shia she sho to haolu."):
            with self.subTest(text=text):
                self.assertEqual((text, []), phi_foreign.strip_payloads(text))
        self.assertTrue(phi_foreign.has_empty_frame("shia she sho to haolu."))
        self.assertFalse(phi_foreign.has_empty_frame("shia she bonjour sho to haolu."))

    def test_a_phi_quotation_is_untouched(self):
        text = "shia sha mia shua sho to haolu."
        self.assertEqual((text, []), phi_foreign.strip_payloads(text))

    def test_a_gloss_line_uses_the_gloss_labels(self):
        core, quoted = phi_foreign.strip_payloads(
            "3SG FOREIGN.COMP bonjour QUOT.COMP.CLOSE PST speak.",
            phi_foreign.GLOSS_OPENER,
            phi_foreign.GLOSS_CLOSER,
        )
        self.assertEqual("3SG FOREIGN.COMP QUOT.COMP.CLOSE PST speak.", core)
        self.assertEqual(["bonjour"], quoted)


if __name__ == "__main__":
    unittest.main()
