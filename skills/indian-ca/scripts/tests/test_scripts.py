import csv
import os
import sys
import tempfile
import unittest
from datetime import date
from decimal import Decimal

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import ageing  # noqa: E402
import materiality  # noqa: E402
import sampling  # noqa: E402


class MaterialityTests(unittest.TestCase):
    def test_basic(self):
        r = materiality.compute("profit-before-tax", Decimal("48500000"), Decimal("5"))
        self.assertEqual(r.overall_materiality, "2425000")
        self.assertEqual(r.performance_materiality, "1818750")
        self.assertEqual(r.clearly_trivial_threshold, "121250")
        self.assertEqual(r.warnings, [])

    def test_rounding_half_up(self):
        r = materiality.compute("revenue", Decimal("1000050"), Decimal("1"))
        self.assertEqual(r.overall_materiality, "10001")  # 10000.5 -> 10001

    def test_out_of_range_warns(self):
        r = materiality.compute("revenue", Decimal("100000000"), Decimal("5"))
        self.assertTrue(any("outside the range" in w for w in r.warnings))

    def test_loss_rejected(self):
        with self.assertRaises(ValueError):
            materiality.compute("profit-before-tax", Decimal("-10"), Decimal("5"))

    def test_bad_percent(self):
        with self.assertRaises(ValueError):
            materiality.compute("revenue", Decimal("100"), Decimal("0"))

    def test_indian_format(self):
        self.assertEqual(materiality.indian_format("123"), "123")
        self.assertEqual(materiality.indian_format("1234"), "1,234")
        self.assertEqual(materiality.indian_format("12500000"), "1,25,00,000")
        self.assertEqual(materiality.indian_format("-123456789"), "-12,34,56,789")


class SamplingTests(unittest.TestCase):
    def test_size_zero_expected(self):
        # 52,00,000 * 3.00 / 15,00,000 = 10.4 -> 11
        self.assertEqual(sampling.sample_size(Decimal("5200000"), Decimal("1500000"), 95), 11)

    def test_size_with_expected(self):
        # 10,00,000 * 3.00 / (50,000 - 10,000*1.6) = 3,000,000 / 34,000 = 88.2 -> 89
        self.assertEqual(sampling.sample_size(Decimal("1000000"), Decimal("50000"), 95,
                                              Decimal("10000")), 89)

    def test_expected_too_high(self):
        with self.assertRaises(ValueError):
            sampling.sample_size(Decimal("1000000"), Decimal("50000"), 95, Decimal("40000"))

    def test_bad_confidence(self):
        with self.assertRaises(ValueError):
            sampling.sample_size(Decimal("1000"), Decimal("100"), 93)

    def test_select_reproducible_and_large_items(self):
        items = [(f"inv{i}", Decimal(1000 + i * 10)) for i in range(200)]
        items.append(("big", Decimal("500000")))
        items.append(("credit", Decimal("-500")))
        a = sampling.select(items, Decimal("40000"), 90, seed=7)
        b = sampling.select(items, Decimal("40000"), 90, seed=7)
        self.assertEqual(a, b)
        ids = [s["id"] for s in a["selected"]]
        self.assertIn("big", ids)
        big = next(s for s in a["selected"] if s["id"] == "big")
        self.assertTrue(big["individually_significant"])
        self.assertEqual(sum(s["hits"] for s in a["selected"]), a["sample_size"])
        self.assertEqual(a["excluded_non_positive"], [{"id": "credit", "amount": "-500"}])

    def test_select_different_seed_changes_start(self):
        items = [(str(i), Decimal(5000)) for i in range(100)]
        a = sampling.select(items, Decimal("20000"), 95, seed=1)
        b = sampling.select(items, Decimal("20000"), 95, seed=2)
        self.assertNotEqual(a["random_start"], b["random_start"])


class AgeingTests(unittest.TestCase):
    def setUp(self):
        self.as_of = date(2026, 3, 31)
        self.items = [
            {"id": "a", "party": "P1", "date": date(2026, 3, 31), "amount": Decimal("100")},  # 0
            {"id": "b", "party": "P1", "date": date(2026, 3, 1), "amount": Decimal("200")},   # 30
            {"id": "c", "party": "P2", "date": date(2026, 1, 30), "amount": Decimal("300")},  # 60
            {"id": "d", "party": "P2", "date": date(2025, 3, 30), "amount": Decimal("400")},  # 366
            {"id": "e", "party": "P3", "date": date(2026, 4, 5), "amount": Decimal("50")},    # future
        ]

    def test_buckets(self):
        r = ageing.age(self.items, self.as_of)
        self.assertEqual(r["labels"], ["0-30", "31-60", "61-90", "91-180", "181-365", ">365"])
        self.assertEqual(r["totals"]["0-30"], Decimal("300"))
        self.assertEqual(r["totals"]["31-60"], Decimal("300"))
        self.assertEqual(r["totals"][">365"], Decimal("400"))
        self.assertEqual(r["grand_total"], Decimal("1000"))
        self.assertEqual(r["future_dated"], ["e"])

    def test_overdue(self):
        r = ageing.age(self.items, self.as_of, overdue_days=45)
        self.assertEqual([o["id"] for o in r["overdue"]], ["c", "d"])

    def test_dates_and_csv(self):
        self.assertEqual(ageing.parse_date("31/03/2026"), date(2026, 3, 31))
        self.assertEqual(ageing.parse_date("31-03-2026"), date(2026, 3, 31))
        with self.assertRaises(ValueError):
            ageing.parse_date("March 31")
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "x.csv")
            with open(path, "w", newline="") as fh:
                w = csv.writer(fh)
                w.writerow(["id", "party", "date", "amount"])
                w.writerow(["1", "Acme", "2026-02-15", "1,25,000"])
            items = ageing.read_items(path, "id", "party", "date", "amount")
            self.assertEqual(items[0]["amount"], Decimal("125000"))


if __name__ == "__main__":
    unittest.main()
