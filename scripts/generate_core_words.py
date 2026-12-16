#!/usr/bin/env python3
"""Generate the core word list and its study deck.

A word's place comes from how many different works and lessons use it, so
that one long book cannot carry a word into the list by repetition. A work
is a text or a book on the texts shelf, a chapter of the manual, a chapter of
the primer, a pamphlet, the book, the Short Road, or Kia. The reference part
of the manual and the dictionary's own examples are not counted.

Writes two files under manual/part7_reference/:
  core_words.md        the list, in three bands, alphabetical inside each
  core_words_deck.tsv  the same words with an example, for a flashcard program

Inside a band the order is alphabetical, so the files change only when a word
crosses a band's edge.

Usage:
    python3 scripts/generate_core_words.py           # write both files
    python3 scripts/generate_core_words.py --check   # fail if either is stale
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import phi_editions

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "manual" / "part7_reference"
PAGE = OUT_DIR / "core_words.md"
DECK = OUT_DIR / "core_words_deck.tsv"
DOC_ROOTS = ("texts", "manual", "primer", "pamphlets", "book", "short_road.md", "kia.md")
SKIPPED_PARTS = (("manual", "part7_reference"), ("texts", "sources"))
SPAN_RE = re.compile(r"\*\*([^*\n]+)\*\*|\*([^*\n]+)\*|`([^`\n]+)`")
PHI_RE = re.compile(r"[a-z .]+")
# Words of the primer's first chapters, named in the page's opening when they
# stand in the first band.
HOUSEHOLD = ("lopia", "melu", "lohau", "whomu", "thalo", "nulae")
BANDS = (
    ("The first hundred", 100),
    ("The next hundred and fifty", 150),
    ("The next two hundred and fifty", 250),
)


def load_entries() -> dict[str, dict]:
    entries: dict[str, dict] = {}
    for path in sorted((ROOT / "vocabulary").rglob("*.json")):
        if path.name == "schema.json":
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict) and "word" in data:
            entries[data["word"]] = data
    return entries


def phrase_tokens(text: str, words: set[str]) -> list[str]:
    """The tokens of a Phi phrase of two or more words, or nothing."""
    core = text.replace("[", " ").replace("]", " ").strip().strip("*_>` ")
    if not PHI_RE.fullmatch(core):
        return []
    tokens = core.replace(".", " ").split()
    if len(tokens) < 2:
        return []
    known = sum(token in words for token in tokens)
    return tokens if known > len(tokens) / 2 else []


def work_of(path: Path) -> str:
    """The work a file belongs to: the unit a word is counted in once."""
    parts = path.relative_to(ROOT).parts
    if parts[0] == "manual" and len(parts) > 3:
        return "/".join(parts[:3])
    if parts[0] in {"texts", "pamphlets"} and len(parts) > 2:
        return "/".join(parts[:2])
    return "/".join(parts)


def markdown_paths() -> list[Path]:
    paths: list[Path] = []
    for name in DOC_ROOTS:
        root = ROOT / name
        if root.is_file():
            paths.append(root)
        elif root.is_dir():
            paths.extend(sorted(root.rglob("*.md")))
    kept = []
    for path in paths:
        parts = path.relative_to(ROOT).parts
        if any(parts[: len(skip)] == skip for skip in SKIPPED_PARTS):
            continue
        kept.append(path)
    return kept


def measure(words: set[str]) -> tuple[dict[str, set[str]], Counter]:
    works: dict[str, set[str]] = defaultdict(set)
    uses: Counter = Counter()
    for path in markdown_paths():
        work = work_of(path)
        text = phi_editions.validation_text(path.relative_to(ROOT), path.read_text(encoding="utf-8"))
        for line in text.splitlines():
            found = phrase_tokens(line, words)
            if not found:
                for match in SPAN_RE.finditer(line):
                    span = next(group for group in match.groups() if group)
                    found.extend(phrase_tokens(span, words))
            for token in found:
                if token in words:
                    works[token].add(work)
                    uses[token] += 1
    return works, uses


TENTHS = ("no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine")


def ranked(entries: dict[str, dict]) -> tuple[list[str], str]:
    """The listed words in rank order, and how much of the shelf they cover."""
    works, uses = measure(set(entries))
    order = sorted(works, key=lambda word: (-len(works[word]), -uses[word], word))
    listed = order[: sum(size for _, size in BANDS)]
    share = sum(uses[word] for word in listed) / max(sum(uses.values()), 1)
    tenths = min(int(share * 10), 9)
    return listed, f"more than {TENTHS[tenths]} of every ten words"


def meaning(entry: dict) -> str:
    gloss = entry["gloss"]
    terms = entry.get("search_terms") or []
    if gloss.upper() == gloss and terms:
        return f"{gloss} ({terms[0]})"
    return gloss


def bands(entries: dict[str, dict]) -> tuple[list[tuple[str, list[str]]], str]:
    order, coverage = ranked(entries)
    out = []
    start = 0
    for title, size in BANDS:
        out.append((title, sorted(order[start : start + size])))
        start += size
    return out, coverage


def render_page(
    entries: dict[str, dict], grouped: list[tuple[str, list[str]]], coverage: str
) -> str:
    lines = [
        "<!-- GENERATED FILE: do not edit.",
        "     Source of truth: vocabulary entry JSON and the Phi on the shelf",
        "     Regenerate with: python3 scripts/generate_core_words.py -->",
        "",
        "",
        "# Core words",
        "",
        "*The five hundred words that the lessons and the texts lean on most. A word's place here comes from how many different works use it, so one long book cannot carry a word in by repeating it. Inside each band the words run in alphabetical order.*",
        "",
        "The first hundred are split between the small words that every sentence is built on (particles, pronouns, prepositions) and the people and doings of the primer's household: "
        + ", ".join(f"`{word}`" for word in HOUSEHOLD if word in grouped[0][1])
        + ". Learn those before anything else. The second band is the everyday stock of the shelf, and the third fills in around it. Together the three bands make up "
        + coverage
        + " of Phi printed in the lessons and the texts, so by the end of the third a page holds far more words you know than words you have to look up.",
        "",
        "The same five hundred are also a study deck: [one line for each word](core_words_deck.tsv), with its meaning, its class, and a sentence from the dictionary with the English beside it. The file is plain text with tabs between the columns, which most flashcard programs can read.",
        "",
    ]
    for title, words in grouped:
        lines += ["", f"## {title}", "", "| Word | Class | Meaning |", "|---|---|---|"]
        for word in words:
            entry = entries[word]
            lines.append(f"| `{word}` | {entry['pos']} | {meaning(entry)} |")
    return "\n".join(lines) + "\n"


def render_deck(entries: dict[str, dict], grouped: list[tuple[str, list[str]]]) -> str:
    rows = []
    for _, words in grouped:
        for word in words:
            entry = entries[word]
            example = (entry.get("examples") or [{}])[0]
            rows.append(
                "\t".join(
                    [
                        word,
                        meaning(entry),
                        entry["pos"],
                        example.get("phi", ""),
                        example.get("translation", ""),
                    ]
                )
            )
    return "\n".join(rows) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="fail if a file is stale")
    args = parser.parse_args()
    entries = load_entries()
    grouped, coverage = bands(entries)
    page, deck = render_page(entries, grouped, coverage), render_deck(entries, grouped)
    if args.check:
        stale = [
            path.relative_to(ROOT)
            for path, text in ((PAGE, page), (DECK, deck))
            if not path.exists() or path.read_text(encoding="utf-8") != text
        ]
        for path in stale:
            print(f"ERROR: {path} is stale; run python3 scripts/generate_core_words.py")
        if not stale:
            print("checked the core word list and its deck")
        return 1 if stale else 0
    PAGE.write_text(page, encoding="utf-8")
    DECK.write_text(deck, encoding="utf-8")
    print(f"wrote {PAGE.relative_to(ROOT)} and {DECK.relative_to(ROOT)}: {sum(len(w) for _, w in grouped)} words")
    return 0


if __name__ == "__main__":
    sys.exit(main())
