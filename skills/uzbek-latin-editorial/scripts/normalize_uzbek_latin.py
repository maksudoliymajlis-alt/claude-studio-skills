"""Deterministic Unicode apostrophe normalizer for Uzbek Latin text."""

import re
import sys

TURNED_COMMA = "\u02bb"  # ʻ for oʻ and gʻ
MOD_APOSTROPHE = "\u02bc"  # ʼ for tutuq belgisi

ALL_APOS = r"['`\u2018\u2019\u02bb\u02bc]"
NON_TURNED_APOS = r"['`\u2018\u2019\u02bc]"


def normalize_uzbek_apostrophes(text: str) -> str:
    """Normalize o'/g' digraphs to U+02BB and internal glottal stops to U+02BC while skipping URLs/@handles."""
    tokens = re.split(r"(https?://\S+|@[A-Za-z0-9_]+)", text)
    out = []
    for idx, tok in enumerate(tokens):
        if idx % 2 == 1:
            out.append(tok)
            continue
        tok = re.sub(rf"([OoGg]){ALL_APOS}", rf"\1{TURNED_COMMA}", tok)
        tok = re.sub(rf"(?<=[A-Za-z]){NON_TURNED_APOS}(?=[A-Za-z])", MOD_APOSTROPHE, tok)
        out.append(tok)
    return "".join(out)


if __name__ == "__main__":
    raw = sys.stdin.read()
    sys.stdout.write(normalize_uzbek_apostrophes(raw))
