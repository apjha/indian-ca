#!/usr/bin/env python3
"""Income tax on slab income for resident individuals, both regimes.

Covers: slab rates, rebate under section 87A (with marginal relief in the new
regime), surcharge with marginal relief, and 4% health and education cess.
Does NOT cover special-rate income (capital gains under 111A, 112, 112A,
lottery winnings and similar), AMT, or non-residents. Compute those
separately.

Input is taxable slab income: after deductions and, for salary, after the
standard deduction (Rs 75,000 new regime / Rs 50,000 old regime for FY 2025-26).

Rates live in RATES below, each with its status tag. Check them against the
current Finance Act before relying on the output.

--compare runs both regimes on the same taxable income. Old-regime taxable
income is usually lower because of deductions, so for a real comparison run
each regime separately with its own taxable income.

Examples:
    python3 slab_tax.py --income 1275000 --year 2025-26 --regime new
    python3 slab_tax.py --income 1500000 --year 2025-26 --compare --age 62
"""
from __future__ import annotations

import argparse
import json
import sys
from decimal import Decimal, ROUND_HALF_UP

INF = None  # open-ended top slab

NEW_REGIME = {
    "status": "[S 2026-12-23: Moneylife, Taxguru] FY 2025-26 rates, unchanged for FY 2026-27 by Budget 2026",
    "slabs": [(400000, 0), (800000, 5), (1200000, 10), (1600000, 15),
              (2000000, 20), (2400000, 25), (INF, 30)],
    "rebate_limit": 1200000, "rebate_max": 60000, "rebate_marginal_relief": True,
    "surcharge": [(5000000, 10), (10000000, 15), (20000000, 25)],  # capped at 25%
}

OLD_BASIC = {"below-60": 250000, "60-79": 300000, "80-plus": 500000}


def _old_regime(age: str) -> dict:
    basic = OLD_BASIC[age]
    slabs = [(basic, 0)]
    if basic < 500000:
        slabs.append((500000, 5))
    slabs += [(1000000, 20), (INF, 30)]
    return {
        "status": "[U] FY 2025-26 old regime rates",
        "slabs": slabs,
        "rebate_limit": 500000, "rebate_max": 12500, "rebate_marginal_relief": False,
        "surcharge": [(5000000, 10), (10000000, 15), (20000000, 25), (50000000, 37)],
    }


SUPPORTED_YEARS = {"2025-26", "2026-27"}  # FY; 2026-27 = Tax Year 2026-27 under the 2025 Act
CESS_PERCENT = Decimal("4")


def _d(x) -> Decimal:
    return Decimal(str(x))


def slab_tax(income: Decimal, slabs: list) -> Decimal:
    tax, lower = Decimal("0"), Decimal("0")
    for upper, rate in slabs:
        top = income if upper is INF else min(income, _d(upper))
        if top > lower:
            tax += (top - lower) * _d(rate) / 100
        if upper is INF or income <= _d(upper):
            break
        lower = _d(upper)
    return tax


def _surcharge_rate(income: Decimal, bands: list) -> Decimal:
    rate = Decimal("0")
    for threshold, r in bands:
        if income > _d(threshold):
            rate = _d(r)
    return rate


def _tax_after_rebate(income: Decimal, cfg: dict) -> Decimal:
    tax = slab_tax(income, cfg["slabs"])
    limit = _d(cfg["rebate_limit"])
    if income <= limit:
        return max(Decimal("0"), tax - min(tax, _d(cfg["rebate_max"])))
    if cfg["rebate_marginal_relief"]:
        return min(tax, income - limit)
    return tax


def _tax_with_surcharge(income: Decimal, cfg: dict) -> tuple:
    """Returns (tax, surcharge, marginal_relief)."""
    tax = _tax_after_rebate(income, cfg)
    rate = _surcharge_rate(income, cfg["surcharge"])
    surcharge = tax * rate / 100
    relief = Decimal("0")
    if rate:
        threshold = max(_d(t) for t, _ in cfg["surcharge"] if income > _d(t))
        t_tax = _tax_after_rebate(threshold, cfg)
        t_total = t_tax * (1 + _surcharge_rate(threshold, cfg["surcharge"]) / 100)
        cap = t_total + (income - threshold)
        if tax + surcharge > cap:
            relief = tax + surcharge - cap
    return tax, surcharge, relief


def compute(income, year: str = "2025-26", regime: str = "new", age: str = "below-60") -> dict:
    if year not in SUPPORTED_YEARS:
        raise ValueError(f"year must be one of {sorted(SUPPORTED_YEARS)}")
    if regime not in ("new", "old"):
        raise ValueError("regime must be 'new' or 'old'")
    if age not in OLD_BASIC:
        raise ValueError(f"age must be one of {sorted(OLD_BASIC)}")
    income = _d(income)
    if income < 0:
        raise ValueError("income cannot be negative")
    cfg = NEW_REGIME if regime == "new" else _old_regime(age)
    gross = slab_tax(income, cfg["slabs"])
    tax, surcharge, relief = _tax_with_surcharge(income, cfg)
    before_cess = tax + surcharge - relief
    cess = before_cess * CESS_PERCENT / 100
    total = before_cess + cess
    rounded = (total / 10).quantize(Decimal("1"), rounding=ROUND_HALF_UP) * 10  # section 288B
    q = lambda v: str(v.quantize(Decimal("0.01")))
    return {
        "year": year, "regime": regime, "age": age, "income": q(income),
        "slab_tax": q(gross), "rebate_87a": q(gross - tax), "tax_after_rebate": q(tax),
        "surcharge": q(surcharge), "surcharge_marginal_relief": q(relief),
        "cess": q(cess), "total_tax": q(total), "total_tax_rounded": str(rounded),
        "rates_status": cfg["status"],
    }


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--income", required=True, type=Decimal, help="taxable slab income in rupees")
    p.add_argument("--year", default="2025-26", help="financial year, e.g. 2025-26")
    p.add_argument("--regime", default="new", choices=["new", "old"])
    p.add_argument("--age", default="below-60", choices=sorted(OLD_BASIC))
    p.add_argument("--compare", action="store_true", help="show both regimes")
    p.add_argument("--json", action="store_true")
    args = p.parse_args(argv)
    try:
        regimes = ["new", "old"] if args.compare else [args.regime]
        results = [compute(args.income, args.year, r, args.age) for r in regimes]
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(results, indent=2))
        return 0
    for r in results:
        print(f"FY {r['year']}, {r['regime']} regime, age {r['age']}, slab income Rs {r['income']}")
        for k in ("slab_tax", "rebate_87a", "surcharge", "surcharge_marginal_relief", "cess", "total_tax"):
            print(f"  {k.replace('_', ' ')}: Rs {r[k]}")
        print(f"  total tax rounded (s.288B): Rs {r['total_tax_rounded']}")
        print(f"  rates: {r['rates_status']}")
    print("Special-rate income (capital gains, lottery) is not included. Verify rates before relying on this.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
