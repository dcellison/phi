#!/usr/bin/env python3
"""Regression tests for the source-blind derivation ledger."""

from __future__ import annotations

import copy
import unittest

import derivation_ledger as ledger


def sample() -> dict:
    return {
        "format": ledger.FORMAT,
        "runs": [
            {
                "id": "one",
                "label": "One",
                "decision": "D001",
                "units": 50,
                "read": "One fresh reader derived every unit.",
                "findings": [
                    {"cause": "role", "count": 2, "finding": "Two roles were open."},
                    {"cause": "time", "count": 1, "finding": "One tense read wrongly."},
                ],
            },
            {
                "id": "two",
                "label": "Two",
                "decision": "D002",
                "units": 10,
                "read": "One fresh reader derived every unit.",
                "findings": [],
                "not_itemized": "the record names faults and gives no number.",
            },
        ],
    }


class DerivationLedgerTests(unittest.TestCase):
    def test_committed_findings_are_valid_and_the_ledger_is_current(self) -> None:
        data = ledger.load()
        self.assertEqual(ledger.validate(data), [])
        self.assertEqual(ledger.LEDGER.read_text(encoding="utf-8"), ledger.render(data))

    def test_rates_count_findings_for_every_hundred_units(self) -> None:
        text = ledger.render(sample())
        self.assertIn("| One | D001 | 50 | 2 |  |  | 1 |  |  |  | 3 | 6.0 |", text)
        self.assertIn("| **All runs** | | 60 | 2 |  |  | 1 |  |  |  | 3 | at least 5.0 |", text)

    def test_a_run_that_is_not_itemized_gives_a_lower_bound(self) -> None:
        text = ledger.render(sample())
        self.assertIn("| Two | D002 | 10 |  |  |  |  |  |  |  | 0 | at least 0.0 |", text)
        self.assertIn("No finding.", text)
        self.assertIn("Not itemized: the record names faults and gives no number.", text)

    def test_validation_names_each_fault(self) -> None:
        cases = {
            "unknown cause": lambda d: d["runs"][0]["findings"][0].__setitem__("cause", "mood"),
            "positive whole count": lambda d: d["runs"][0]["findings"][0].__setitem__("count", 0),
            "positive whole number of units": lambda d: d["runs"][0].__setitem__("units", 0),
            "repeats the id": lambda d: d["runs"][1].__setitem__("id", "one"),
            "needs read": lambda d: d["runs"][0].__setitem__("read", ""),
            "finding sentence": lambda d: d["runs"][0]["findings"][1].__setitem__("finding", " "),
            "format must be": lambda d: d.__setitem__("format", "other"),
        }
        for expected, damage in cases.items():
            with self.subTest(expected=expected):
                data = copy.deepcopy(sample())
                damage(data)
                self.assertTrue(
                    any(expected in problem for problem in ledger.validate(data)),
                    ledger.validate(data),
                )


if __name__ == "__main__":
    unittest.main()
