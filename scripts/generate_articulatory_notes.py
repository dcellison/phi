#!/usr/bin/env python3
"""Generate every entry's `articulatory_notes` from its spelling.

Phi's spelling is regular: each syllable is an optional onset and one vowel,
stress falls on the penultimate syllable, and adjacent vowels stand in hiatus.
A note therefore follows from the `syllables` field alone, and this script
writes it with one fixed description of each sound (canon, *Lexicon prose
contract*). The descriptions follow `documents/reference/phonetics.md`.

    python3 scripts/generate_articulatory_notes.py --check   # CI: fail on drift
    python3 scripts/generate_articulatory_notes.py --write   # rewrite the notes

A word whose note should say something the spelling does not give may be
listed in HAND_WRITTEN; its note is then left alone and not checked.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VOCABULARY = ROOT / "vocabulary"

# Words whose notes are written by hand. Empty by ruling of 2026-12-09.
HAND_WRITTEN: frozenset[str] = frozenset()

ONSET = {
    "p": "The lips close for unvoiced 'p'",
    "t": "The tongue tip closes against the backs of the upper teeth for dental 't'",
    "k": "The back of the tongue closes against the soft palate for 'k'",
    "m": "The lips close for voiced 'm' while the voice passes through the nose",
    "n": (
        "The tongue tip rests against the backs of the upper teeth for voiced "
        "dental 'n' while the voice passes through the nose"
    ),
    "s": "Unvoiced air passes through a narrow groove along the tongue for 's'",
    "h": "Unvoiced breath passes through the open glottis for 'h'",
    "r": "The tongue tip taps or trills at the alveolar ridge for 'r'",
    "l": (
        "The tongue tip touches the alveolar ridge for voiced 'l' while air "
        "passes along the sides of the tongue"
    ),
    "ph": (
        "Unvoiced breath passes between the two lips for 'ph', with the teeth "
        "clear of the lip"
    ),
    "th": "Unvoiced air passes between the tongue tip and the upper teeth for 'th'",
    "sh": (
        "Unvoiced air passes over the tongue blade just behind the alveolar "
        "ridge for 'sh'"
    ),
    "wh": (
        "Unvoiced breath passes through rounded lips, with the back of the "
        "tongue raised, for 'wh'"
    ),
}

VOWEL = {
    "i": "high front unrounded 'i'",
    "u": "high back rounded 'u'",
    "e": "true-mid front unrounded 'e'",
    "o": "true-mid back rounded 'o'",
    "a": "open central unrounded 'a'",
}

IPA_ONSET = {
    "": "", "p": "p", "t": "t̪", "k": "k", "m": "m", "n": "n̪", "s": "s",
    "h": "h", "r": "r", "l": "l", "ph": "ɸ", "th": "θ", "sh": "ʃ", "wh": "ʍ",
}
IPA_VOWEL = {"i": "i", "u": "u", "e": "e̞", "o": "o̞", "a": "ä"}

SYLLABLE_RE = re.compile(r"(ph|th|sh|wh|[hklmnprst])?([aeiou])")


def split_syllable(syllable: str) -> tuple[str, str]:
    match = SYLLABLE_RE.fullmatch(syllable)
    if match is None:
        raise ValueError(f"not a Phi syllable: {syllable!r}")
    return match.group(1) or "", match.group(2)


def stress_index(count: int) -> int:
    """Penultimate stress; a one- or two-syllable word stresses its first."""
    return 0 if count <= 2 else count - 2


def ipa_for(syllables: list[str]) -> str:
    stressed = stress_index(len(syllables))
    parts = []
    for index, syllable in enumerate(syllables):
        onset, vowel = split_syllable(syllable)
        mark = "ˈ" if index == stressed else ""
        parts.append(mark + IPA_ONSET[onset] + IPA_VOWEL[vowel])
    return "/" + ".".join(parts) + "/"


def note_for(syllables: list[str]) -> str:
    stressed = stress_index(len(syllables))
    sentences = []
    previous_vowel = ""
    for index, syllable in enumerate(syllables):
        onset, vowel = split_syllable(syllable)
        description = VOWEL[vowel]
        if index == stressed and len(syllables) > 1:
            description = "stressed " + description
        if onset:
            sentences.append(
                f"{ONSET[onset]}, and the syllable opens into {description}."
            )
        else:
            sentences.append(
                f"{description[0].upper()}{description[1:]} takes a syllable of "
                f"its own, with no glide across the '{previous_vowel}.{vowel}' "
                "hiatus."
            )
        previous_vowel = vowel
    return " ".join(sentences)


def entry_paths() -> list[Path]:
    return sorted(
        path
        for path in VOCABULARY.rglob("*.json")
        if path.name != "schema.json"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = parser.parse_args()

    problems = []
    written = 0
    for path in entry_paths():
        raw = path.read_text(encoding="utf-8")
        entry = json.loads(raw)
        if not isinstance(entry, dict) or "word" not in entry:
            continue
        word = entry["word"]
        syllables = entry["syllables"]
        rel = path.relative_to(ROOT)
        if "".join(syllables) != word:
            problems.append(f"{rel}: syllables do not spell '{word}'")
            continue
        if ipa_for(syllables) != entry["ipa"]:
            problems.append(
                f"{rel}: ipa {entry['ipa']} does not follow from the spelling "
                f"({ipa_for(syllables)})"
            )
        if word in HAND_WRITTEN:
            continue
        expected = note_for(syllables)
        if entry.get("articulatory_notes") == expected:
            continue
        if args.write:
            entry["articulatory_notes"] = expected
            path.write_text(
                json.dumps(entry, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            written += 1
        else:
            problems.append(
                f"{rel}: articulatory_notes differs from the generated note; "
                "run scripts/generate_articulatory_notes.py --write"
            )

    for problem in problems:
        print(f"ERROR   {problem}")
    if args.write:
        print(f"wrote {written} articulatory note(s)")
    else:
        print(f"checked articulatory notes: {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
