"""Unit tests for utils.date_utils."""

import unittest
from datetime import date, datetime

from utils.date_utils import days_between, format_date, is_valid_date, is_weekend


class TestDateUtils(unittest.TestCase):
    def test_format_date_with_date(self):
        self.assertEqual(format_date(date(2026, 3, 15)), "2026-03-15")
        self.assertEqual(format_date(date(2026, 3, 15), "%d/%m/%Y"), "15/03/2026")

    def test_format_date_with_datetime(self):
        self.assertEqual(format_date(datetime(2026, 3, 15, 9, 30)), "2026-03-15")

    def test_format_date_with_string(self):
        self.assertEqual(format_date("2026-03-15", "%b %d, %Y"), "Mar 15, 2026")

    def test_format_date_invalid_type(self):
        with self.assertRaises(TypeError):
            format_date(12345)  # type: ignore[arg-type]

    def test_is_weekend_true_for_saturday_and_sunday(self):
        self.assertTrue(is_weekend(date(2026, 12, 26)))  # Saturday
        self.assertTrue(is_weekend(date(2026, 12, 27)))  # Sunday
        self.assertTrue(is_weekend("2026-12-26"))
        self.assertTrue(is_weekend(datetime(2026, 12, 27, 10, 0)))

    def test_is_weekend_false_for_weekdays(self):
        self.assertFalse(is_weekend(date(2026, 12, 28)))  # Monday
        self.assertFalse(is_weekend("2026-12-30"))        # Wednesday

    def test_is_weekend_invalid_type(self):
        with self.assertRaises(TypeError):
            is_weekend(None)  # type: ignore[arg-type]

    def test_is_valid_date(self):
        self.assertTrue(is_valid_date("2026-02-28"))
        self.assertTrue(is_valid_date("15/03/2026", "%d/%m/%Y"))
        self.assertFalse(is_valid_date("2026-02-30"))
        self.assertFalse(is_valid_date("not-a-date"))
        self.assertFalse(is_valid_date(123))  # type: ignore[arg-type]

    def test_days_between(self):
        self.assertEqual(days_between(date(2026, 1, 1), date(2026, 1, 10)), 9)
        self.assertEqual(days_between("2026-01-10", "2026-01-01"), -9)
        self.assertEqual(days_between("2026-01-05", date(2026, 1, 5)), 0)


if __name__ == "__main__":
    unittest.main()
