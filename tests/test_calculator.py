import unittest

from uae_property_costs import (
    cash_to_secure,
    dld_fee,
    golden_visa_eligible,
    gross_rental_yield,
    mortgage_payment,
    payment_schedule,
)


class TestCalculator(unittest.TestCase):
    def test_dld_fee_default(self):
        self.assertEqual(dld_fee(2_650_000), 106_000)

    def test_cash_to_secure_townhouse_example(self):
        result = cash_to_secure(2_650_000)
        self.assertEqual(result.down_payment_aed, 132_500)
        self.assertEqual(result.dld_fee_aed, 106_000)
        self.assertEqual(result.total_aed, 238_500)

    def test_payment_schedule_60_40(self):
        schedule = payment_schedule(
            2_650_000, [("Booking", 5), ("Construction", 55), ("Handover", 40)]
        )
        self.assertEqual([s.amount_aed for s in schedule], [132_500, 1_457_500, 1_060_000])

    def test_payment_schedule_must_sum_to_100(self):
        with self.assertRaises(ValueError):
            payment_schedule(1_000_000, [("Booking", 10)])

    def test_golden_visa_threshold(self):
        self.assertTrue(golden_visa_eligible(2_000_000))
        self.assertFalse(golden_visa_eligible(1_999_999))

    def test_gross_rental_yield(self):
        self.assertEqual(gross_rental_yield(1_000_000, 70_000), 7.0)

    def test_mortgage_payment_zero_interest(self):
        self.assertEqual(mortgage_payment(120_000, 0, 10), 1_000)

    def test_invalid_price(self):
        with self.assertRaises(ValueError):
            cash_to_secure(0)


if __name__ == "__main__":
    unittest.main()
