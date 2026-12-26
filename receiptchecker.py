#!/usr/bin/env python3
"""RECEIPT CHECKER - verify a listing's claims against the source record
before money moves.

A listing is a set of claims: a price, a condition, a quantity, a title.
The source record is what is actually true: the seller's own inventory
note, the manufacturer's spec sheet, the earlier verified description -
whatever stands as the original. Receipt Checker puts the two side by
side, claim by claim, and reports which claims the source backs and
which it does not.

The rule it comes from: verify at the source itself, never from a copy
of a copy. And the house honesty rule: if there is no source record to
check against, the verdict is NOT-RUN - a checker measuring nothing
proves nothing. It never guesses a claim into passing.

Usage:
  python3 receiptchecker.py LISTING.json SOURCE.json

LISTING.json - the claims, as published or about to be published:
  {"title": "...", "price": 25.00, "condition": "Used - good",
   "quantity": 1, "claims": ["Original box included", "Tested working"]}

SOURCE.json - the facts at the source:
  {"title": "...", "price": 25.00, "condition": "Used - good",
   "quantity": 1, "facts": ["Original box included"]}

Exit codes: 0 = every claim backed (CLEAR), 1 = at least one claim
unbacked or contradicted (HOLD), 2 = NOT-RUN (nothing could be read).
Pure standard library. No network.
"""

import json
import sys

FIELDS = ("title", "price", "condition", "quantity")


def load(path):
    with open(path) as f:
        return json.load(f)


def norm(value):
    if isinstance(value, str):
        return " ".join(value.lower().split())
    return value


def check(listing, source):
    rows = []
    bad = 0
    for field in FIELDS:
        if field not in listing:
            continue
        claim = listing[field]
        if field not in source:
            verdict = "FAIL"
            evidence = ("claimed %r - no source reading for this field"
                        % (claim,))
            bad += 1
        elif norm(claim) == norm(source[field]):
            verdict = "PASS"
            evidence = "source agrees: %r" % (source[field],)
        else:
            verdict = "FAIL"
            evidence = ("claimed %r - source says %r"
                        % (claim, source[field]))
            bad += 1
        rows.append((field.upper(), verdict, evidence))
    facts = {norm(x) for x in source.get("facts", [])}
    for claim in listing.get("claims", []):
        if norm(claim) in facts:
            verdict = "PASS"
            evidence = "backed at the source: %r" % (claim,)
        else:
            verdict = "FAIL"
            evidence = "not in the source record: %r" % (claim,)
            bad += 1
        rows.append(("CLAIM", verdict, evidence))
    return rows, bad


def not_run(reason):
    """The NOT-RUN report: the reason and the RESULT line.
    Returns the NOT-RUN exit code."""
    print("NOT-RUN: %s" % reason)
    print("RESULT: NOT-RUN - a checker measuring nothing proves nothing")
    return 2


def main(argv):
    if len(argv) != 3:
        print("usage: receiptchecker.py LISTING.json SOURCE.json")
        return 2
    try:
        listing = load(argv[1])
    except Exception as exc:
        print("RECEIPT CHECKER - claim check at the source")
        return not_run("could not read the listing (%s)" % exc)
    try:
        source = load(argv[2])
    except Exception as exc:
        print("RECEIPT CHECKER - claim check at the source")
        return not_run("could not read the source (%s)" % exc)
    if not isinstance(listing, dict) or not isinstance(source, dict):
        print("RECEIPT CHECKER - claim check at the source")
        return not_run("the listing and the source must each be a JSON "
                       "object of fields - one of them is not")
    if "claims" in listing and not isinstance(listing["claims"], list):
        print("RECEIPT CHECKER - claim check at the source")
        return not_run("the listing's claims are not a list - "
                       "claims cannot be read one by one")
    if "facts" in source and not isinstance(source["facts"], list):
        print("RECEIPT CHECKER - claim check at the source")
        return not_run("the source's facts are not a list - "
                       "facts cannot be read one by one")
    if not source:
        print("RECEIPT CHECKER - claim check at the source")
        return not_run("the source record is empty - "
                       "nothing to check against")
    print("RECEIPT CHECKER - claim check at the source")
    rows, bad = check(listing, source)
    if not rows:
        return not_run("the listing makes no checkable claims")
    for name, verdict, evidence in rows:
        print("%-9s %-4s  %s" % (name, verdict, evidence))
    if bad:
        print("RESULT: HOLD - %d claim(s) the source does not back. "
              "Do not let money move on them." % bad)
        return 1
    print("RESULT: CLEAR - every claim is backed at the source")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
