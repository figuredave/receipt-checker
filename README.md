# RECEIPT CHECKER — verify the claims before the money moves

*Technical name: Claim-to-source reconciliation (three-way match).*

![Receipt Checker](receipt-checker.png)


Part of **The Jacket** (David Morales, 2026).

**The family — one system, every piece on its own page:**

- [The Jacket](https://github.com/figuredave/the-jacket-muse) — the whole system these pieces came from
- [Grid Judge](https://github.com/figuredave/grid-judge) — see the exact thumbnail tile phones serve, pass or fail, before you post
- [Never-Twice Bank](https://github.com/figuredave/never-twice-bank) — a content bank that refuses duplicates by record — nothing the same twice
- [Proof Pack Builder](https://github.com/figuredave/proof-pack-builder) — packs the screenshot proof behind a claim, stamped with address and time
- [Profile Doctor](https://github.com/figuredave/profile-doctor) — reads a public profile with cold eyes and flags what a stranger cannot find
- [Marketplace Runner](https://github.com/figuredave/marketplace-runner) — one product to every marketplace, each venue's own rules, at a human pace
- [Town Crier](https://github.com/figuredave/town-crier) — one announcement fitted to every platform, scheduled like a person, not a machine
- [Listing Coldscan](https://github.com/figuredave/listing-coldscan) — the cold eye for sale listings — the gaps a stranger bounces off
- [Served-Page Checker](https://github.com/figuredave/served-page-checker) — reads the page the public is actually served, never the settings copy
- [Handover Diary](https://github.com/figuredave/handover-diary) — the never-trimmed honest record a replacement inherits

## The law it comes from

Verify at the source itself, never from a copy of a copy.

A listing is a set of claims wearing a price tag: this condition, this
quantity, these extras included. Somewhere behind it stands the source
record — the seller's own inventory note, the spec sheet, the earlier
verified description. When the claims and the record disagree, it is
the claims that are wrong, every time. Receipt Checker exists so the
disagreement is found by you, before a buyer's money moves, instead of
by the buyer, after.

## What it does

You give it two files: the listing (the claims) and the source record
(the facts). It compares them claim by claim:

| Reading | What it checks |
|---|---|
| TITLE | The listing's title matches the source's |
| PRICE | The price claimed is the price on record |
| CONDITION | The condition claimed is the condition on record |
| QUANTITY | The quantity claimed is the quantity on record |
| CLAIM | Each extra claim ("tested working", "box included") appears in the source's facts |

Every reading comes back **PASS** or **FAIL** with the evidence printed
next to it. One unbacked claim and the result is **HOLD** — do not let
money move on it. If there is no source record to check against, the
result is **NOT-RUN**: *a checker measuring nothing proves nothing.*

## How to run it

You need Python 3. Nothing to install.

```sh
python3 receiptchecker.py LISTING.json SOURCE.json
```

The listing file holds the claims; the source file holds the facts,
including a `facts` list for the free-text claims. Two worked sample
pairs ship in this folder (`sample-listing.json` / `sample-source.json`
and the `-b` pair). Example output:

```
RECEIPT CHECKER - claim check at the source
PRICE     FAIL  claimed 80.0 - source says 75.0
RESULT: HOLD - 1 claim(s) the source does not back. Do not let money move on them.
```

Exit codes: `0` = CLEAR, `1` = HOLD, `2` = NOT-RUN.

## What it does NOT do

- **It does not fetch anything.** Both files are supplied by you. It
  never goes shopping, never scrapes a marketplace, never touches an
  account.
- **It does not judge the price.** It checks that the price *claimed*
  is the price *on record*. Whether the price is fair is a different
  question.
- **It does not fix claims.** It reports which ones the source backs.
  Correcting the listing is a human act.
- **It does not guess.** No source record, no verdict — NOT-RUN, said
  out loud.

## Where it sits in the Jacket

The Gatekeeper decides what may be posted; Receipt Checker is its
marketplace cousin — the same law, pointed at a price tag: nothing
moves until the claims check out at the source.
