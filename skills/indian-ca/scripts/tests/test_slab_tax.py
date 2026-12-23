import os
import sys
import unittest
from decimal import Decimal

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import slab_tax  # noqa: E402


def total(income, **kw):
    return Decimal(slab_tax.compute(income, **kw)["total_tax"])


class NewRegimeTests(unittest.TestCase):
    def test_nil_up_to_12_lakh(self):
        r = slab_tax.compute(1200000)
        self.assertEqual(r["slab_tax"], "60000.00")
        self.assertEqual(r["rebate_87a"], "60000.00")
        self.assertEqual(Decimal(r["total_tax"]), 0)

    def test_rebate_marginal_relief(self):
        # slab tax 61,500 limited to income above 12 lakh = 10,000; cess 400
        self.assertEqual(total(1210000), Decimal("10400"))

    def test_marginal_relief_ends(self):
        # 71,250 slab tax is below the 75,000 excess, so no relief; cess 2,850
        self.assertEqual(total(1275000), Decimal("74100"))

    def test_24_lakh(self):
        self.assertEqual(total(2400000), Decimal("312000"))

    def test_surcharge_no_relief(self):
        # tax 12,30,000 + 10% surcharge 1,23,000; cess 4% on 13,53,000
        self.assertEqual(total(5500000), Decimal("1407120"))

    def test_surcharge_marginal_relief(self):
        r = slab_tax.compute(5010000)
        self.assertEqual(r["surcharge_marginal_relief"], "101300.00")
        self.assertEqual(Decimal(r["total_tax"]), Decimal("1133600"))

    def test_surcharge_capped_at_25(self):
        r = slab_tax.compute(60000000)
        tax = Decimal(r["tax_after_rebate"])
        self.assertEqual(Decimal(r["surcharge"]), tax * Decimal("0.25"))


class OldRegimeTests(unittest.TestCase):
    def test_rebate_up_to_5_lakh(self):
        self.assertEqual(total(500000, regime="old"), 0)

    def test_10_lakh(self):
        self.assertEqual(total(1000000, regime="old"), Decimal("117000"))

    def test_senior_basic_exemption(self):
        # 60-79: nil to 3 lakh, 5% to 5 lakh (10,000), 20% to 10 lakh (1,00,000)
        self.assertEqual(slab_tax.compute(1000000, regime="old", age="60-79")["slab_tax"], "110000.00")
        self.assertEqual(slab_tax.compute(1000000, regime="old", age="80-plus")["slab_tax"], "100000.00")

    def test_37_percent_surcharge(self):
        r = slab_tax.compute(60000000, regime="old")
        self.assertEqual(Decimal(r["surcharge"]), Decimal(r["tax_after_rebate"]) * Decimal("0.37"))


class InputTests(unittest.TestCase):
    def test_bad_inputs(self):
        with self.assertRaises(ValueError):
            slab_tax.compute(100, year="2024-25")
        with self.assertRaises(ValueError):
            slab_tax.compute(-1)
        with self.assertRaises(ValueError):
            slab_tax.compute(100, regime="mid")

    def test_rounding(self):
        r = slab_tax.compute(1210000)
        self.assertEqual(r["total_tax_rounded"], "10400")


if __name__ == "__main__":
    unittest.main()
