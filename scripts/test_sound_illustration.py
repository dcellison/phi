#!/usr/bin/env python3
"""Tests for the generated illustration of the sound system."""

import re
import unittest
from pathlib import Path

import generate_core_words as core
import generate_sound_illustration as sound


class SoundIllustrationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.entries = core.load_entries()
        cls.page = sound.render(cls.entries)

    def test_a_digraph_is_one_sound(self):
        self.assertEqual(["ph", "a", "e", "l", "o"], sound.sounds("phaelo"))
        self.assertEqual(["wh", "e", "th", "a", "l", "u"], sound.sounds("whethalu"))
        self.assertEqual(["h", "a", "o", "l", "u"], sound.sounds("haolu"))

    def test_the_inventory_is_thirteen_consonants_and_five_vowels(self):
        self.assertEqual(13, len(sound.CONSONANTS))
        self.assertEqual(5, len(sound.VOWELS))
        letters = {letter for letter, _, _, _ in sound.CONSONANTS}
        self.assertEqual(set("hklmnprst") | set(sound.DIGRAPHS), letters)
        used = set()
        for word in self.entries:
            used |= set(sound.sounds(word))
        self.assertEqual(letters | set(sound.VOWELS), used)

    def test_every_sound_has_its_words_and_no_word_shows_twice(self):
        pool = sound.candidates(self.entries)
        used: set[str] = set()
        rows = sound.consonant_words(self.entries, pool, used)[2:]
        rows += sound.vowel_words(self.entries, pool, used)[2:]
        self.assertEqual(18, len(rows))
        shown = [cell.split(" /")[0].strip() for row in rows for cell in row.split("|")[3:5]]
        self.assertEqual(len(shown), len(set(shown)))
        for word in shown:
            self.assertIn(word, self.entries)

    def test_a_transcription_is_the_dictionary_s_own(self):
        entry = self.entries["sileta"]
        self.assertEqual(entry["ipa"].strip("/"), sound.transcribe(self.entries, "sileta"))
        phrase = "lo shia to ma nawho."
        expected = " ".join(self.entries[word]["ipa"].strip("/") for word in phrase.rstrip(".").split())
        self.assertEqual(expected, sound.transcribe(self.entries, phrase))

    def test_the_fable_is_read_whole_from_its_text(self):
        title, sentences = sound.fable_sentences()
        self.assertTrue(title)
        self.assertTrue(all(sentence.endswith(".") for sentence in sentences))
        text = sound.FABLE.read_text(encoding="utf-8").split("## Complete translation", 1)[1]
        block = re.search(r"```\n(.*?)\n```", text, re.S).group(1)
        body = " ".join(block.split("\n\n")[1:])
        self.assertEqual(body.split(), " ".join(sentences).split())
        for sentence in sentences:
            self.assertIn(f"| {sentence} | ", self.page)

    def test_the_page_puts_no_phi_sentence_where_a_ledger_would_count_it(self):
        self.assertNotIn("```", self.page)
        for line in self.page.splitlines():
            if line.startswith("| ") and line.rstrip().endswith(". |") is False and "." in line.split("|")[1]:
                self.assertNotIn("`", line.split("|")[1])

    def test_the_committed_page_is_current(self):
        self.assertEqual(self.page, Path(sound.PAGE).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
