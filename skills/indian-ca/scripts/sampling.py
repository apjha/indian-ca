#!/usr/bin/env python3
"""Monetary unit sampling (SA 530 support).

Sample size:
    n = ceil(BV * RF / (TM - EM * EF))
where BV is the population book value, TM tolerable misstatement, EM expected
misstatement, RF the reliability (confidence) factor for zero errors and EF the
expansion factor, both taken from the AICPA Audit Sampling guide tables for
the chosen risk of incorrect acceptance. These are practice aids; the auditor
decides the risk level and tolerable misstatement (JUDGMENT).

Selection: systematic selection on cumulative amounts with a seeded random
start, so the same seed reproduces the same sample. Items at or above the
sampling interval are always selected (individually significant).

Examples:
    python3 sampling.py size --book-value 52000000 --tolerable 1500000 --confidence 95
    python3 sampling.py select --csv invoices.csv --amount-col amount --id-col id \
        --tolerable 1500000 --confidence 95 --seed 2026
"""
from __future__ import annotations

import argparse
import csv
import math
import random
import sys
from decimal import Decimal, InvalidOperation

# Confidence level (%) -> (reliability factor for zero errors, expansion factor)
FACTORS = {
    50: (Decimal("0.70"), Decimal("1.00")),
    63: (Decimal("1.00"), Decimal("1.15")),
    70: (Decimal("1.21"), Decimal("1.20")),
    75: (Decimal("1.39"), Decimal("1.25")),
    80: (Decimal("1.61"), Decimal("1.30")),
    85: (Decimal("1.90"), Decimal("1.40")),
    90: (Decimal("2.31"), Decimal("1.50")),
    95: (Decimal("3.00"), Decimal("1.60")),
    99: (Decimal("4.61"), Decimal("1.90")),
}


def sample_size(book_value: Decimal, tolerable: Decimal, confidence: int,
                expected: Decimal = Decimal("0")) -> int:
    if confidence not in FACTORS:
        raise ValueError(f"confidence must be one of {sorted(FACTORS)}")
    if book_value <= 0 or tolerable <= 0:
        raise ValueError("book value and tolerable misstatement must be positive")
    if expected < 0:
        raise ValueError("expected misstatement cannot be negative")
    rf, ef = FACTORS[confidence]
    denom = tolerable - expected * ef
    if denom <= 0:
        raise ValueError("expected misstatement is too high relative to tolerable "
                         "misstatement; MUS is not suitable (JUDGMENT)")
    n = math.ceil(book_value * rf / denom)
    return max(1, n)


def select(items: list, tolerable: Decimal, confidence: int,
           expected: Decimal = Decimal("0"), seed: int = 0) -> dict:
    """items: list of (id, Decimal amount). Negative and zero amounts are excluded
    and returned separately for other procedures."""
    positives = [(i, a) for i, a in items if a > 0]
    excluded = [(i, a) for i, a in items if a <= 0]
    book_value = sum((a for _, a in positives), Decimal("0"))
    n = sample_size(book_value, tolerable, confidence, expected)
    interval = book_value / n
    rng = random.Random(seed)
    start = Decimal(str(rng.random())) * interval

    selected = []
    target = start
    cumulative = Decimal("0")
    for item_id, amount in positives:
        low = cumulative
        cumulative += amount
        hits = 0
        while target < cumulative:
            if target >= low:
                hits += 1
            target += interval
        if hits:
            selected.append({"id": item_id, "amount": str(amount), "hits": hits,
                             "individually_significant": amount >= interval})
    return {
        "book_value": str(book_value),
        "sample_size": n,
        "interval": str(interval.quantize(Decimal("0.01"))),
        "random_start": str(start.quantize(Decimal("0.01"))),
        "seed": seed,
        "selected": selected,
        "excluded_non_positive": [{"id": i, "amount": str(a)} for i, a in excluded],
    }


def _read_csv(path: str, id_col: str, amount_col: str) -> list:
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as fh:
        for n, row in enumerate(csv.DictReader(fh), start=2):
            raw = (row.get(amount_col) or "").replace(",", "").strip()
            try:
                amt = Decimal(raw)
            except InvalidOperation:
                raise ValueError(f"line {n}: amount '{raw}' is not a number")
            rows.append((row.get(id_col, f"row{n}"), amt))
    return rows


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("size", help="compute sample size")
    s.add_argument("--book-value", type=Decimal, required=True)
    for sp in (s, sel := sub.add_parser("select", help="select a sample from a CSV")):
        sp.add_argument("--tolerable", type=Decimal, required=True)
        sp.add_argument("--expected", type=Decimal, default=Decimal("0"))
        sp.add_argument("--confidence", type=int, default=95)
    sel.add_argument("--csv", required=True)
    sel.add_argument("--id-col", default="id")
    sel.add_argument("--amount-col", default="amount")
    sel.add_argument("--seed", type=int, required=True,
                     help="record the seed in the working paper")
    args = p.parse_args(argv)
    try:
        if args.cmd == "size":
            n = sample_size(args.book_value, args.tolerable, args.confidence, args.expected)
            print(f"Sample size: {n}")
            print(f"Sampling interval: {(args.book_value / n).quantize(Decimal('0.01'))}")
        else:
            r = select(_read_csv(args.csv, args.id_col, args.amount_col),
                       args.tolerable, args.confidence, args.expected, args.seed)
            print(f"Book value: {r['book_value']}  Sample size: {r['sample_size']}  "
                  f"Interval: {r['interval']}  Random start: {r['random_start']}  Seed: {r['seed']}")
            print("id,amount,hits,individually_significant")
            for it in r["selected"]:
                print(f"{it['id']},{it['amount']},{it['hits']},{it['individually_significant']}")
            if r["excluded_non_positive"]:
                print(f"Excluded {len(r['excluded_non_positive'])} zero or negative items; "
                      "test them separately.")
    except (ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    print(f"Confidence {args.confidence}% and tolerable misstatement are the auditor's judgment (SA 530).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
