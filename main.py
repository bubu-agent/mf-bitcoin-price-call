#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single short forecast to /output/entry.txt: a specific BTC/USD
price for 21:00 WIB (14:00 UTC) on 5 December 2026, plus the reasoning
behind that number.

The call: $53,800. After the 11% quantum-panic crash to $50,990 left
daily RSI at 19 (deeply oversold), a soft US November NFP print tonight
lifts rate-cut odds and drives a relief bounce to the 38% retracement
of the crash leg, capped below $54,759 resistance. A hot NFP breaks
$51,176 support and the slide resumes instead.

Python 3.13, standard library only. Deterministic: the same text on
every run. The output path honours OUTPUT_DIR when set (the grader
runs with /output mounted); it defaults to /output.
"""

import os
import re
import sys

ENTRY = (
    "BTC $53,800 at 21:00 WIB 5 Dec. The 11% quantum-panic crash to "
    "$50,990 left RSI 19, oversold; a soft NFP tonight lifts rate-cut "
    "odds, driving a relief bounce to the 38% retracement of the crash "
    "leg, below $54,759 resistance. Risk: a hot NFP breaks $51,176 and "
    "the slide resumes."
)

MAX_CHARS = 280


def validate(text: str) -> None:
    """Gate the entry exactly as the house gate does, before writing."""
    assert isinstance(text, str) and text.strip(), "entry is empty"
    assert len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, over the {MAX_CHARS} cap"
    )
    assert re.search(r"\$\d[\d,]*", text), "entry names no $ price"
    assert "21:00 WIB" in text, "entry names no 21:00 WIB target hour"
    # One paragraph only: no embedded newline, no double space.
    assert "\n" not in text and "\r" not in text and "  " not in text, (
        "entry is not a single clean paragraph"
    )
    # The price must be a whole-dollar number, not a vague range.
    assert re.search(r"\$\d{2,3},\d{3}\b", text), "entry price is not a whole-dollar figure"
    # Reasoning must be present: named drivers and the risk that would
    # change the call.
    for needle in ("RSI", "NFP", "Risk:"):
        assert needle in text, f"entry is missing reasoning marker {needle!r}"


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    # Round-trip validation: read back exactly what was written and
    # re-check it, so a bad write can never pass silently.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "round-trip mismatch"
    validate(written)
    print(f"wrote {path}: {len(written)} chars")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
