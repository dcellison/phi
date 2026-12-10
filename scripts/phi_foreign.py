#!/usr/bin/env python3
"""Find the quoted words of ``she ... sho`` frames.

``she`` opens a quotation of speech that is not Phi, and ``sho`` closes it
(canon, *A quotation may hold speech that is not Phi*). The words between are
not Phi words: no checker reads them, and none may mistake them for Phi.

Every script that reads a Phi line calls :func:`strip_payloads` first and
works on the line it returns, in which each frame is the bare pair
``she sho``. The Phi around the frame is then checked like any other.
"""

from __future__ import annotations

import re

OPENER = "she"
CLOSER = "sho"
GLOSS_OPENER = "FOREIGN.COMP"
GLOSS_CLOSER = "QUOT.COMP.CLOSE"

# Markup that may touch a frame word in Markdown or in a bracketed text line.
_LEADING = "[*`"
_TRAILING = ".]*`"


def strip_payloads(
    text: str, opener: str = OPENER, closer: str = CLOSER
) -> tuple[str, list[str]]:
    """Return the text with each frame's quoted words removed, and the words.

    A frame is the opener standing as a word of its own, at least one quoted
    word, and the first later word that is the closer. An opener with no
    closer, or with nothing quoted, is left as it stands for the grammar
    checks to report.
    """
    tokens = list(re.finditer(r"\S+", text))
    cuts: list[tuple[int, int]] = []
    payloads: list[str] = []
    index = 0
    while index < len(tokens):
        if tokens[index].group(0).lstrip(_LEADING) == opener:
            end = index + 1
            while (
                end < len(tokens)
                and tokens[end].group(0).rstrip(_TRAILING) != closer
            ):
                end += 1
            if index + 1 < end < len(tokens):
                cuts.append((tokens[index].end(), tokens[end].start()))
                payloads.append(text[tokens[index + 1].start() : tokens[end - 1].end()])
                index = end + 1
                continue
        index += 1
    if not cuts:
        return text, payloads
    parts = []
    position = 0
    for start, stop in cuts:
        parts.append(text[position:start])
        parts.append(" ")
        position = stop
    parts.append(text[position:])
    return "".join(parts), payloads


def core(text: str) -> str:
    """The text with every frame's quoted words removed."""
    return strip_payloads(text)[0]


def has_empty_frame(text: str) -> bool:
    """Whether an opener is followed at once by its closer, with nothing quoted."""
    words = [word.strip(_LEADING + _TRAILING) for word in text.split()]
    return any(
        first == OPENER and second == CLOSER for first, second in zip(words, words[1:])
    )
