#!/usr/bin/env python3
"""Tests for the core word list and its study deck."""

import unittest
from pathlib import Path

import generate_core_words as core


class CoreWordsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.entries = core.load_entries()
        cls.grouped, cls.coverage = core.bands(cls.entries)

    def test_bands_have_their_sizes_and_are_alphabetical(self):
        self.assertEqual(
            [size for _, size in core.BANDS], [len(words) for _, words in self.grouped]
        )
        seen = set()
        for _, words in self.grouped:
            self.assertEqual(words, sorted(words))
            self.assertFalse(seen & set(words))
            seen |= set(words)
        self.assertTrue(seen <= set(self.entries))

    def test_a_work_is_counted_once_however_many_files_it_has(self):
        root = core.ROOT
        self.assertEqual(
            core.work_of(root / "texts" / "news_from_nowhere" / "chapter_01.md"),
            core.work_of(root / "texts" / "news_from_nowhere" / "chapter_02.md"),
        )
        self.assertEqual(
            core.work_of(root / "manual" / "part4_grammar" / "ch09_particle_system" / "a.md"),
            core.work_of(root / "manual" / "part4_grammar" / "ch09_particle_system" / "b.md"),
        )
        self.assertNotEqual(
            core.work_of(root / "primer" / "01_the_household.md"),
            core.work_of(root / "primer" / "02_the_day_begins.md"),
        )

    def test_the_reference_part_is_not_counted(self):
        counted = {path.relative_to(core.ROOT).parts[:2] for path in core.markdown_paths()}
        self.assertNotIn(("manual", "part7_reference"), counted)
        self.assertNotIn(("texts", "sources"), counted)

    def test_the_deck_has_one_full_row_for_each_word(self):
        deck = core.render_deck(self.entries, self.grouped).splitlines()
        self.assertEqual(sum(size for _, size in core.BANDS), len(deck))
        for row in deck:
            cells = row.split("\t")
            self.assertEqual(5, len(cells), row)
            self.assertTrue(all(cells), row)

    def test_a_function_word_shows_a_plain_meaning_beside_its_label(self):
        self.assertEqual("PST (past tense)", core.meaning(self.entries["to"]))
        self.assertEqual("speak", core.meaning(self.entries["haolu"]))

    def test_the_committed_files_are_current(self):
        page = core.render_page(self.entries, self.grouped, self.coverage)
        deck = core.render_deck(self.entries, self.grouped)
        self.assertEqual(page, Path(core.PAGE).read_text(encoding="utf-8"))
        self.assertEqual(deck, Path(core.DECK).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
