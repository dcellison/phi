"""Read the particles in a frozen translation in their own grammatical roles.

Only the listed first editions use the earlier language. Project tokens into
today's spelling for the existing validators, never for display or storage.
The actual files, source layers and certification digests stay together.
"""

import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
REGISTER = ROOT / "project" / "translation_process_status.json"
EARLIER = frozenset(
    record["path"]
    for record in json.loads(REGISTER.read_text(encoding="utf-8"))["documents"]
    if record.get("grammar") == "D243"
)
PARTICLES = {"tu": "si", "ku": "na", "hu": "te", "si": "hu", "na": "ku", "te": "tu"}
# A foreign quotation is a single opaque span. None of these particles
# can be name atoms. Substitute all six at once, never through an interim form.
TOKEN = re.compile(r"\bshe\b[^\n]*?\bsho\b|\b(?:tu|ku|hu|si|na|te)\b")


def validation_text(path: Path, text: str) -> str:
    if path.as_posix() not in EARLIER:
        return text
    return TOKEN.sub(lambda m: PARTICLES.get(m[0], m[0]), text)
