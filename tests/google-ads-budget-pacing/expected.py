"""Check the pacing calculator against fixed fixture answers."""
from datetime import date
from decimal import Decimal
from pathlib import Path
from runpy import run_path
from unittest import TestCase, main

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parents[1] / "skills/google-ads-budget-pacing/scripts/pacing.py"
calculate = run_path(str(SCRIPT))["calculate"]


class BudgetPacing(TestCase):
    def calculate(self, fixture, as_of):
        return calculate(
            HERE / fixture / "daily-spend.csv",
            date.fromisoformat(as_of),
            Decimal("2800"),
            "USD",
            {"101", "202"},
        )

    def test_complete_closed_days(self):
        report = self.calculate("input", "2026-02-07")
        self.assertEqual(report["days_elapsed"], 7)
        self.assertEqual(report["days_in_month"], 28)
        self.assertEqual(report["days_remaining"], 21)
        self.assertEqual(report["percent_elapsed"], Decimal("25.00"))
        self.assertEqual(report["spend"], Decimal("840"))
        self.assertEqual(report["percent_target_spent"], Decimal("30.00"))
        self.assertEqual(report["linear_target"], Decimal("700.00"))
        self.assertEqual(report["variance"], Decimal("140.00"))
        self.assertEqual(report["target_remaining"], Decimal("1960"))
        self.assertEqual(report["required_daily_spend"], Decimal("93.33"))
        self.assertEqual(report["excluded_rows"], 0)

    def test_incomplete_and_conflicting_rows(self):
        with self.assertRaises(ValueError) as error:
            self.calculate("negative", "2026-02-02")
        message = str(error.exception)
        self.assertIn("duplicate 2026-02-01 / 101: line 2 has '70' 'USD', line 3 has '170' 'EUR'", message)
        self.assertIn("missing 2026-02-01 / 202", message)
        self.assertIn("expected USD, found EUR", message)
        self.assertIn("excluded 1 row(s) after 2026-02-02", message)

    def test_reject_future_cutoff_with_otherwise_complete_data(self):
        with self.assertRaisesRegex(ValueError, "2099-02-01 cannot be a closed day"):
            calculate(
                HERE / "future/daily-spend.csv",
                date(2099, 2, 1),
                Decimal("2800"),
                "USD",
                {"101"},
            )

    def test_exclude_rows_after_confirmed_cutoff(self):
        report = self.calculate("input", "2026-02-06")
        self.assertEqual(report["spend"], Decimal("720"))
        self.assertEqual(report["excluded_rows"], 2)


if __name__ == "__main__":
    main()
