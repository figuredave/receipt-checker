# SMOKE TEST — Receipt Checker, real runs, 2026-12-25

Every output below is pasted from an actual run of `receiptchecker.py` on the day it was built. Nothing is mocked. All people, items and prices in the samples are invented examples.

## Run 1 — every claim backed at the source: CLEAR (exit 0)

```
RECEIPT CHECKER - claim check at the source
TITLE     PASS  source agrees: 'Vintage desk lamp, brass'
PRICE     PASS  source agrees: 45.0
CONDITION PASS  source agrees: 'Used - good'
QUANTITY  PASS  source agrees: 1
CLAIM     PASS  backed at the source: 'Original shade included'
CLAIM     PASS  backed at the source: 'Tested working'
CLAIM     PASS  backed at the source: 'Free local pickup'
RESULT: CLEAR - every claim is backed at the source
```

Exit code: 0

## Run 2 — price and condition contradict the source: HOLD (exit 1)

```
RECEIPT CHECKER - claim check at the source
TITLE     PASS  source agrees: 'Oak bookshelf, tall'
PRICE     FAIL  claimed 80.0 - source says 75.0
CONDITION FAIL  claimed 'Like new' - source says 'Used - fair'
QUANTITY  PASS  source agrees: 2
CLAIM     PASS  backed at the source: 'Solid oak'
RESULT: HOLD - 2 claim(s) the source does not back. Do not let money move on them.
```

Exit code: 1

## Run 3 — source record missing: NOT-RUN (exit 2)

```
RECEIPT CHECKER - claim check at the source
NOT-RUN: could not read the source ([Errno 2] No such file or directory: 'missing.json')
RESULT: NOT-RUN - a checker measuring nothing proves nothing
```

Exit code: 2

## Notes from the build

- Claims are compared field by field (title, price, condition, quantity) plus free-text claims against the source's fact list; string comparison ignores case and extra whitespace.
- An empty or unreadable source record reports NOT-RUN rather than failing every claim - no source, no verdict.
