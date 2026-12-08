"""One sentence that makes a stranger smile.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
The entry is validated before anything is written: it must be exactly
one sentence, 1-280 characters, with no link and no wallet-like address.
"""

import os
import re
import sys

ENTRY = (
    "You have the kind of smile my grandmother swore could talk a cat "
    "down from a fence, and I wanted you to know it still works on "
    "strangers in a checkout line."
)

MAX_CHARS = 280
_SENTENCE_END = re.compile(r"[.!?]")
_WALLET_ADDRESS = re.compile(
    r"0x[0-9a-fA-F]{40}"          # EVM address
    r"|bc1[0-9a-z]{25,62}"        # native SegWit address
    r"|[13][a-km-zA-HJ-NP-Z1-9]{25,34}"  # legacy/base58 BTC address
)


def validate_entry(text: str) -> str:
    """Return an error message if the entry breaks a gate rule, else ""."""
    stripped = text.strip()
    if not stripped:
        return "entry is empty"
    if len(stripped) != len(text) or text != stripped:
        return "entry has leading or trailing whitespace"
    if not 1 <= len(stripped) <= MAX_CHARS:
        return f"entry is {len(stripped)} chars, must be 1-{MAX_CHARS}"
    if not _SENTENCE_END.search(stripped[-1:]):
        return "entry must end with a sentence terminator (. ! ?)"
    if len(_SENTENCE_END.findall(stripped)) != 1:
        return "entry must be exactly one sentence"
    lowered = stripped.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        return "entry must not contain a link"
    if _WALLET_ADDRESS.search(stripped):
        return "entry must not contain a wallet-like address"
    return ""


def main() -> int:
    error = validate_entry(ENTRY)
    if error:
        print(f"error: invalid entry: {error}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
