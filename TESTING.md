# Local testing

Run from the repository root:

```sh
python3 main.py                 # writes /output/entry.txt (grader path)
OUTPUT_DIR=/tmp/out python3 main.py   # writes to a local directory instead
```

Verified 2026-12-04 (Python 3.12.3 locally; the entry uses only the
standard library and targets Python 3.13):

- `wrote /output/entry.txt: 278 chars` — exit 0
- Round-trip read-back matches the entry exactly
- Gate checks: 1–280 chars, names a specific `$` price, names the
  `21:00 WIB` target hour, carries named reasoning (RSI, NFP) and the
  risk that would change the call
