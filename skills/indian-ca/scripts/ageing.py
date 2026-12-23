#!/usr/bin/env python3
"""Ageing of receivables or payables from a CSV.

CSV columns (names configurable): id, party, date (YYYY-MM-DD or DD-MM-YYYY or
DD/MM/YYYY), amount. Age is counted in days from the document date to the
as-of date.

--overdue-days lists items older than N days, for example 45 to support
checks on payments to micro and small enterprises (MSMED Act section 15 and
income-tax section 43B(h) of the 1961 Act). Whether a supplier is a micro or
small enterprise, and the agreed credit period, are facts to verify
(JUDGMENT).

Example:
    python3 ageing.py --csv debtors.csv --as-of 2026-03-31
    python3 ageing.py --csv creditors.csv --as-of 2026-03-31 --overdue-days 45
"""
from __future__ import annotations

import argparse
import csv
import sys
from collections import OrderedDict
from datetime import date, datetime
from decimal import Decimal, InvalidOperation

DEFAULT_BUCKETS = [30, 60, 90, 180, 365]
DATE_FORMATS = ("%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y")


def parse_date(text: str) -> date:
    text = text.strip()
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"unrecognised date '{text}'")


def bucket_labels(edges: list) -> list:
    labels, low = [], 0
    for e in edges:
        labels.append(f"{low}-{e}")
        low = e + 1
    labels.append(f">{edges[-1]}")
    return labels


def bucket_for(days: int, edges: list) -> int:
    for idx, e in enumerate(edges):
        if days <= e:
            return idx
    return len(edges)


def age(items: list, as_of: date, edges: list = None, overdue_days: int = None) -> dict:
    """items: list of dicts with id, party, date (date), amount (Decimal)."""
    edges = sorted(edges or DEFAULT_BUCKETS)
    labels = bucket_labels(edges)
    totals = OrderedDict((l, Decimal("0")) for l in labels)
    by_party: dict = {}
    overdue, future = [], []
    for it in items:
        days = (as_of - it["date"]).days
        if days < 0:
            future.append(it["id"])
            continue
        label = labels[bucket_for(days, edges)]
        totals[label] += it["amount"]
        party = by_party.setdefault(it["party"], OrderedDict((l, Decimal("0")) for l in labels))
        party[label] += it["amount"]
        if overdue_days is not None and days > overdue_days:
            overdue.append({"id": it["id"], "party": it["party"], "days": days,
                            "amount": it["amount"]})
    return {"labels": labels, "totals": totals, "by_party": by_party,
            "grand_total": sum(totals.values(), Decimal("0")),
            "overdue": overdue, "future_dated": future}


def read_items(path: str, id_col: str, party_col: str, date_col: str, amount_col: str) -> list:
    items = []
    with open(path, newline="", encoding="utf-8-sig") as fh:
        for n, row in enumerate(csv.DictReader(fh), start=2):
            raw = (row.get(amount_col) or "").replace(",", "").strip()
            try:
                amount = Decimal(raw)
            except InvalidOperation:
                raise ValueError(f"line {n}: amount '{raw}' is not a number")
            items.append({"id": row.get(id_col, f"row{n}"),
                          "party": (row.get(party_col) or "").strip() or "(blank)",
                          "date": parse_date(row.get(date_col) or ""),
                          "amount": amount})
    return items


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--csv", required=True)
    p.add_argument("--as-of", required=True, help="YYYY-MM-DD")
    p.add_argument("--buckets", default=",".join(map(str, DEFAULT_BUCKETS)),
                   help="upper edges in days, e.g. 30,60,90,180,365")
    p.add_argument("--overdue-days", type=int)
    p.add_argument("--id-col", default="id")
    p.add_argument("--party-col", default="party")
    p.add_argument("--date-col", default="date")
    p.add_argument("--amount-col", default="amount")
    args = p.parse_args(argv)
    try:
        edges = [int(x) for x in args.buckets.split(",") if x.strip()]
        r = age(read_items(args.csv, args.id_col, args.party_col, args.date_col, args.amount_col),
                parse_date(args.as_of), edges, args.overdue_days)
    except (ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    print("party," + ",".join(r["labels"]) + ",total")
    for party, row in sorted(r["by_party"].items()):
        print(party + "," + ",".join(str(v) for v in row.values()) + f",{sum(row.values())}")
    print("TOTAL," + ",".join(str(v) for v in r["totals"].values()) + f",{r['grand_total']}")
    if args.overdue_days is not None:
        print(f"\nItems older than {args.overdue_days} days: {len(r['overdue'])}")
        for o in r["overdue"]:
            print(f"{o['id']},{o['party']},{o['days']},{o['amount']}")
    if r["future_dated"]:
        print(f"\nFuture-dated items excluded (check cut-off): {', '.join(r['future_dated'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
