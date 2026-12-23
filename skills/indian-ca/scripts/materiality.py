#!/usr/bin/env python3
"""Materiality calculator (SA 320 / SA 450 support).

The auditor chooses the benchmark and percentages. The defaults and typical
ranges below are common practice, not requirements of SA 320, which leaves
the choice to professional judgment.

Example:
    python3 materiality.py --benchmark profit-before-tax --amount 48500000 \
        --percent 5 --pm-percent 75 --trivial-percent 5
"""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass, asdict
from decimal import Decimal, ROUND_HALF_UP

# Typical ranges used in practice (percent of benchmark). Guidance only.
TYPICAL_RANGES = {
    "profit-before-tax": (Decimal("3"), Decimal("10")),
    "revenue": (Decimal("0.5"), Decimal("2")),
    "total-assets": (Decimal("0.5"), Decimal("2")),
    "equity": (Decimal("1"), Decimal("5")),
    "total-expenses": (Decimal("0.5"), Decimal("2")),
}
PM_RANGE = (Decimal("50"), Decimal("75"))
TRIVIAL_RANGE = (Decimal("3"), Decimal("5"))


@dataclass
class Result:
    benchmark: str
    benchmark_amount: str
    overall_percent: str
    overall_materiality: str
    performance_percent: str
    performance_materiality: str
    trivial_percent: str
    clearly_trivial_threshold: str
    warnings: list


def _rupees(value: Decimal) -> Decimal:
    return value.quantize(Decimal("1"), rounding=ROUND_HALF_UP)


def _check(label: str, value: Decimal, rng: tuple, warnings: list) -> None:
    low, high = rng
    if not (low <= value <= high):
        warnings.append(
            f"{label} of {value}% is outside the range commonly used in practice "
            f"({low}% to {high}%). Document the reason (JUDGMENT)."
        )


def compute(benchmark: str, amount: Decimal, percent: Decimal,
            pm_percent: Decimal = Decimal("75"),
            trivial_percent: Decimal = Decimal("5")) -> Result:
    if amount <= 0:
        raise ValueError("Benchmark amount must be positive. For a loss-making "
                         "entity choose another benchmark (JUDGMENT).")
    for name, val in (("percent", percent), ("pm_percent", pm_percent),
                      ("trivial_percent", trivial_percent)):
        if not (Decimal("0") < val <= Decimal("100")):
            raise ValueError(f"{name} must be above 0 and at most 100")

    warnings: list = []
    if benchmark in TYPICAL_RANGES:
        _check("Overall materiality percentage", percent,
               TYPICAL_RANGES[benchmark], warnings)
    else:
        warnings.append(f"No typical range recorded for benchmark '{benchmark}'.")
    _check("Performance materiality percentage", pm_percent, PM_RANGE, warnings)
    _check("Clearly trivial percentage", trivial_percent, TRIVIAL_RANGE, warnings)

    overall = _rupees(amount * percent / 100)
    performance = _rupees(overall * pm_percent / 100)
    trivial = _rupees(overall * trivial_percent / 100)
    return Result(benchmark, str(_rupees(amount)), str(percent), str(overall),
                  str(pm_percent), str(performance), str(trivial_percent),
                  str(trivial), warnings)


def indian_format(value: str) -> str:
    """Format an integer string with Indian digit grouping: 12,34,56,789."""
    neg = value.startswith("-")
    digits = value.lstrip("-")
    if len(digits) <= 3:
        out = digits
    else:
        head, tail = digits[:-3], digits[-3:]
        groups = []
        while len(head) > 2:
            groups.insert(0, head[-2:])
            head = head[:-2]
        if head:
            groups.insert(0, head)
        out = ",".join(groups + [tail])
    return ("-" if neg else "") + out


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--benchmark", required=True,
                   help="e.g. profit-before-tax, revenue, total-assets, equity, total-expenses")
    p.add_argument("--amount", required=True, type=Decimal, help="Benchmark amount in rupees")
    p.add_argument("--percent", required=True, type=Decimal,
                   help="Overall materiality as % of benchmark")
    p.add_argument("--pm-percent", type=Decimal, default=Decimal("75"),
                   help="Performance materiality as % of overall (default 75)")
    p.add_argument("--trivial-percent", type=Decimal, default=Decimal("5"),
                   help="Clearly trivial threshold as % of overall (default 5)")
    p.add_argument("--json", action="store_true", help="Print JSON")
    args = p.parse_args(argv)
    try:
        r = compute(args.benchmark, args.amount, args.percent,
                    args.pm_percent, args.trivial_percent)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(asdict(r), indent=2))
        return 0
    print(f"Benchmark: {r.benchmark} = Rs {indian_format(r.benchmark_amount)}")
    print(f"Overall materiality ({r.overall_percent}%): Rs {indian_format(r.overall_materiality)}")
    print(f"Performance materiality ({r.performance_percent}% of overall): "
          f"Rs {indian_format(r.performance_materiality)}")
    print(f"Clearly trivial threshold ({r.trivial_percent}% of overall): "
          f"Rs {indian_format(r.clearly_trivial_threshold)}")
    for w in r.warnings:
        print(f"Warning: {w}")
    print("Percentages are the auditor's judgment (SA 320). Document the rationale.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
