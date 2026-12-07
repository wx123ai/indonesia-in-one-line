# Test results

Bounty: Indonesia in One Line
Slug: u-rainaaprilia-indonesia-in-one-line-13ce195d
Gate (RULES.txt): /output/entry.txt is UTF-8 text of 1 to 280 characters,
not only white space.

## Entry text (exact)

> Indonesia: 17,000 islands, one sunrise at a time — volcanoes, temples, and rice fields that make every traveler want to stay.

- Characters: 125
- Bytes (UTF-8): 127
- Single line: yes, no trailing newline
- Gate 1–280 characters: PASS
- Exact match against specified text: yes

## Commands and results

- `python3 -m py_compile main.py` — OK
- `MAKEFUN_OUTPUT_DIR=/tmp/ind1 python3 main.py` — wrote entry.txt
- `MAKEFUN_OUTPUT_DIR=/tmp/ind2 python3 main.py` — wrote entry.txt
- `cmp /tmp/ind1/entry.txt /tmp/ind2/entry.txt` — BYTE-IDENTICAL: yes
- Default run `python3 main.py` — wrote /output/entry.txt, same hash
- SHA-256 of /output/entry.txt: 8b93a3d9b479fcccff31ffa78a20650a5d319ff6ccbd8a61b0e63e23401dbb04
- `main.py` uses stdlib only (`os`, `sys`, `pathlib`); no network, no
  randomness, no clock.
- Environment: Python 3.12.3 (target is Python 3.13; code uses nothing
  version-specific).

## Kit

Downloaded from https://make.fun/c/u-rainaaprilia-indonesia-in-one-line-13ce195d/kit
to ~/workspace/makefun/kit-indonesia/, RULES.txt read in full (294 lines).
No local grade for this bounty; the server grades every entry.
Local only — not submitted, pushed, registered, or signed in.
