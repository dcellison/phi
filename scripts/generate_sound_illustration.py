#!/usr/bin/env python3
"""Generate the illustration of Phi's sound system.

One page for the manual's reference part: the consonant and vowel charts, a
word for every sound, the stress rule shown on three words, and one connected
text, The North Wind and the Sun, in transcription. Every transcription comes
from the IPA that the lexicon entries already carry, so the page cannot say
anything the dictionary does not.

The example words are drawn from the core word list, band by band and
alphabetically inside a band, so they are words a learner meets early and
they change only when a band's membership does. The fable is read from the
Phi of its text file and is not copied into that file's layers.

Writes manual/part7_reference/sound_illustration.md.

Usage:
    python3 scripts/generate_sound_illustration.py           # write the page
    python3 scripts/generate_sound_illustration.py --check   # fail if stale
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import generate_core_words as core

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "manual" / "part7_reference" / "sound_illustration.md"
FABLE = ROOT / "texts" / "north_wind_and_sun.md"
DIGRAPHS = ("ph", "th", "sh", "wh")
VOWELS = ("i", "e", "a", "o", "u")
# letter, IPA, manner row, place column
CONSONANTS = (
    ("p", "p", "Stop", "Bilabial"),
    ("t", "t̪", "Stop", "Dental"),
    ("k", "k", "Stop", "Velar"),
    ("m", "m", "Nasal", "Bilabial"),
    ("n", "n̪", "Nasal", "Dental"),
    ("ph", "ɸ", "Fricative", "Bilabial"),
    ("th", "θ", "Fricative", "Dental"),
    ("s", "s", "Fricative", "Alveolar"),
    ("sh", "ʃ", "Fricative", "Postalveolar"),
    ("wh", "ʍ", "Fricative", "Labial-velar"),
    ("h", "h", "Fricative", "Glottal"),
    ("r", "r", "Trill or tap", "Alveolar"),
    ("l", "l", "Lateral", "Alveolar"),
)
PLACES = ("Bilabial", "Dental", "Alveolar", "Postalveolar", "Velar", "Labial-velar", "Glottal")
MANNERS = ("Stop", "Nasal", "Fricative", "Trill or tap", "Lateral")
VOWEL_IPA = {"i": "i", "e": "e̞", "a": "ä", "o": "o̞", "u": "u"}
CONTENT = {"noun", "verb", "adjective"}


def sounds(word: str) -> list[str]:
    """A word as its sounds, a fricative digraph counting as one."""
    out = []
    index = 0
    while index < len(word):
        if word[index : index + 2] in DIGRAPHS:
            out.append(word[index : index + 2])
            index += 2
        else:
            out.append(word[index])
            index += 1
    return out


def ipa(entry: dict) -> str:
    return entry["ipa"].strip("/")


def candidates(entries: dict[str, dict]) -> list[str]:
    """Words to draw examples from: the core bands in order, content words first."""
    grouped, _ = core.bands(entries)
    ordered = []
    for _, words in grouped:
        ordered += [word for word in words if entries[word]["pos"] in CONTENT]
    for _, words in grouped:
        ordered += [word for word in words if entries[word]["pos"] not in CONTENT]
    listed = set(ordered)
    ordered += sorted(word for word in entries if word not in listed)
    return ordered


def first(words: list[str], test, used: set[str]) -> str:
    """The first word that passes, preferring one no table has shown yet."""
    fitting = [word for word in words if test(word)]
    word = next((word for word in fitting if word not in used), fitting[0])
    used.add(word)
    return word


def gloss(entry: dict) -> str:
    """The meaning as the core list shows it, without a class note."""
    return re.sub(r" \((adj|noun|verb)\)$", "", core.meaning(entry))


def cell(entries: dict[str, dict], word: str) -> str:
    entry = entries[word]
    return f"{word} /{ipa(entry)}/ {gloss(entry)}"


def consonant_chart() -> list[str]:
    lines = ["| | " + " | ".join(PLACES) + " |", "|---|" + "---|" * len(PLACES)]
    for manner in MANNERS:
        row = []
        for place in PLACES:
            here = [f"{letter} /{symbol}/" for letter, symbol, m, p in CONSONANTS if m == manner and p == place]
            row.append(", ".join(here))
        lines.append(f"| {manner} | " + " | ".join(row) + " |")
    return lines


def vowel_chart() -> list[str]:
    return [
        "| | Front | Central | Back |",
        "|---|---|---|---|",
        "| Close | i /i/ | | u /u/ |",
        "| Mid | e /e̞/ | | o /o̞/ |",
        "| Open | | a /ä/ | |",
    ]


def consonant_words(entries: dict[str, dict], pool: list[str], used: set[str]) -> list[str]:
    lines = ["| Letter | Sound | Opening a word | Inside a word |", "|---|---|---|---|"]
    for letter, symbol, _, _ in CONSONANTS:
        opening = first(pool, lambda word: sounds(word)[0] == letter, used)
        inside = first(pool, lambda word: letter in sounds(word)[1:], used)
        lines.append(f"| {letter} | /{symbol}/ | {cell(entries, opening)} | {cell(entries, inside)} |")
    return lines


def vowel_of(syllable: str) -> str:
    return syllable[-1]


def vowel_words(entries: dict[str, dict], pool: list[str], used: set[str]) -> list[str]:
    lines = ["| Letter | Sound | Carrying the stress | Closing a word |", "|---|---|---|---|"]
    many = [word for word in pool if len(entries[word]["syllables"]) > 1]
    for vowel in VOWELS:
        stressed = first(many, lambda word: vowel_of(entries[word]["syllables"][-2]) == vowel, used)
        closing = first(many, lambda word: vowel_of(entries[word]["syllables"][-1]) == vowel, used)
        lines.append(f"| {vowel} | /{VOWEL_IPA[vowel]}/ | {cell(entries, stressed)} | {cell(entries, closing)} |")
    return lines


def stress_words(entries: dict[str, dict], pool: list[str], used: set[str]) -> list[str]:
    def hiatus(word: str) -> bool:
        return any(len(syllable) == 1 for syllable in entries[word]["syllables"][1:])

    one = first(pool, lambda word: len(entries[word]["syllables"]) == 1, used)
    two = first(pool, lambda word: len(entries[word]["syllables"]) == 2 and not hiatus(word), used)
    hiatus_two = first(pool, lambda word: len(entries[word]["syllables"]) == 2 and hiatus(word), used)
    three = first(pool, lambda word: len(entries[word]["syllables"]) == 3 and hiatus(word), used)
    lines = ["| Word | Syllables | Sound | Meaning |", "|---|---|---|---|"]
    for word in (one, two, hiatus_two, three):
        entry = entries[word]
        lines.append(f"| {word} | {'-'.join(entry['syllables'])} | /{ipa(entry)}/ | {gloss(entry)} |")
    return lines


def fable_sentences() -> tuple[str, list[str]]:
    text = FABLE.read_text(encoding="utf-8")
    rest = text.split("## Complete translation", 1)[1]
    block = re.search(r"```\n(.*?)\n```", rest, re.S).group(1)
    paragraphs = block.split("\n\n")
    title = paragraphs[0].strip().rstrip(".")
    sentences = []
    for paragraph in paragraphs[1:]:
        sentences += [part.strip() for part in re.split(r"(?<=\.)\s+", paragraph) if part.strip()]
    return title, sentences


def transcribe(entries: dict[str, dict], phrase: str) -> str:
    return " ".join(ipa(entries[word]) for word in re.findall(r"[a-z]+", phrase))


def render(entries: dict[str, dict]) -> str:
    pool = candidates(entries)
    used: set[str] = set()
    title, sentences = fable_sentences()
    lines = [
        "<!-- GENERATED FILE: do not edit.",
        "     Source of truth: vocabulary entry JSON and the Phi of the fable on the texts shelf",
        "     Regenerate with: python3 scripts/generate_sound_illustration.py -->",
        "",
        "",
        "# The sounds of Phi, illustrated",
        "",
        "*The whole sound system on one page: the charts, a word for every sound, the stress rule, and one connected text in transcription. Every transcription here is the one the dictionary gives for that word.*",
        "",
        "Phi has thirteen consonants and five vowels, and one pronunciation. A word is said as its entry transcribes it, at any pace: quick speech shortens the vowels and keeps every one of them.",
        "",
        "",
        "## Consonants",
        "",
        *consonant_chart(),
        "",
        "Four of the thirteen are written with two letters and are single sounds: `ph`, `th`, `sh`, and `wh`. `t` and `n` are made with the tongue tip against the back of the upper teeth. `p`, `t`, and `k` are released without a puff of breath. `ph` is made with the two lips alone, the breath of blowing out a candle, and the teeth stay out of it. `wh` is voiceless breath through rounded lips. `r` is a trill, or a single tap.",
        "",
        "",
        "## Vowels",
        "",
        *vowel_chart(),
        "",
        "Each vowel is one steady sound and none glides into another. `e` and `o` sit in the middle of the mouth's height, neither as close as `i` and `u` nor as open as `a`.",
        "",
        "",
        "## A word for every consonant",
        "",
        *consonant_words(entries, pool, used),
        "",
        "",
        "## A word for every vowel",
        "",
        "No word of Phi begins with a vowel, so each vowel is shown where it carries the stress and where it closes a word.",
        "",
        *vowel_words(entries, pool, used),
        "",
        "",
        "## Stress and hiatus",
        "",
        "The stress falls on the syllable before the last, and a word of one syllable carries its own. Two vowels side by side are two syllables, each said in full.",
        "",
        *stress_words(entries, pool, used),
        "",
        "",
        "## A connected text",
        "",
        f"The fable of the North Wind and the Sun ({title}) is the passage that phoneticians use to show a language's sounds at work. The reading follows the D243 edition on the texts shelf, with its own particle forms and bare possessors. Here each sentence is followed by its sounds, word by word. The transcription marks the stress of each word and nothing above the word, since Phi leaves phrasing to the speaker.",
        "",
        "| Phi | Sounds |",
        "|---|---|",
    ]
    for sentence in sentences:
        lines.append(f"| {sentence} | {transcribe(entries, sentence)} |")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="fail if the page is stale")
    args = parser.parse_args()
    page = render(core.load_entries())
    if args.check:
        if not PAGE.exists() or PAGE.read_text(encoding="utf-8") != page:
            print(f"ERROR: {PAGE.relative_to(ROOT)} is stale; run python3 scripts/generate_sound_illustration.py")
            return 1
        print("checked the sound illustration")
        return 0
    PAGE.write_text(page, encoding="utf-8")
    print(f"wrote {PAGE.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
