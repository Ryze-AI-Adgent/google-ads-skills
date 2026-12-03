"""Regression cases for the local Purchase snapshot CLI."""
import io
import json
from contextlib import redirect_stderr, redirect_stdout
from decimal import Decimal
from pathlib import Path
from runpy import run_path
from unittest import TestCase, main
from unittest.mock import Mock

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parents[1] / "skills/google-ads-audit/scripts/purchase_snapshot.py"
module = run_path(str(SCRIPT))
run, snapshot = module["main"], module["snapshot"]


def report_file(name, text):
    file = Mock(spec=Path)
    file.name = name
    file.open.return_value = io.StringIO(text)
    return file


class PurchaseSnapshot(TestCase):
    def invoke(self, goal="Purchase", assume_zero=True, action_file="campaigns-by-conversion-action.csv"):
        args = [
            str(HERE / "input/campaigns.csv"), str(HERE / "input" / action_file),
            "--goal", goal, "--margin", "0.35", "--currency", "USD",
            "--start-date", "2026-10-27", "--end-date", "2026-11-25",
        ]
        if assume_zero:
            args += [
                "--confirm-zero-result-campaign", "Black Friday 2025 - Old Promo",
                "--confirm-zero-result-campaign", "Search - Winter Jackets (new)",
            ]
        stdout, stderr = io.StringIO(), io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            try:
                run(args)
            except SystemExit as error:
                return error.code, stdout.getvalue(), stderr.getvalue()
        return 0, stdout.getvalue(), stderr.getvalue()

    def test_purchase_cohort_and_benchmarks(self):
        code, stdout, stderr = self.invoke()
        self.assertEqual((code, stderr), (0, ""))
        result = json.loads(stdout)
        self.assertEqual(result["goal"], "Purchase")
        self.assertEqual(result["currency"], "USD")
        self.assertEqual(result["spend"], "19250.00")
        self.assertEqual(result["conversions"], "560.00")
        self.assertEqual(result["conversion_value"], "59700.00")
        self.assertEqual(result["break_even_roas"], "2.86")
        self.assertEqual(result["break_even_cpa"], "37.31")
        self.assertEqual(result["paused_campaign_spend"], "900.00")
        self.assertEqual(result["other_goal_campaigns"], ["Free Running Plan - Newsletter"])
        self.assertEqual(len(result["confirmed_zero_result_campaigns"]), 2)

    def test_campaign_value_conflict_blocks_snapshot(self):
        campaigns = report_file("campaigns.csv", "Campaign,Status,Cost,Conversions,Conv. value\nAlpha,Enabled,20,2,100\n")
        actions = report_file("actions.csv", "Campaign,Conversion action,Conversions,Conv. value\nAlpha,Purchase,2,10000\n")
        with self.assertRaisesRegex(ValueError, "Alpha.*Conv. value.*100.*10000"):
            snapshot(campaigns, actions, "Purchase", Decimal("0.35"), set(), set())

    def test_reconciles_all_actions_and_allows_one_cent_rounding(self):
        campaigns = report_file(
            "campaigns.csv",
            "Campaign,Status,Cost,Conversions,Conv. value\nAlpha,Enabled,20,2,100\nBeta,Enabled,7,3,7.99\n",
        )
        actions = report_file(
            "actions.csv",
            "Campaign,Conversion action,Conversions,Conv. value\nAlpha,Purchase,2,100\nBeta,Signup,2,3\nBeta,Download,1,5\n",
        )
        result = snapshot(campaigns, actions, "Purchase", Decimal("0.35"), set(), set())
        self.assertEqual(result["spend"], "20.00")
        self.assertEqual(result["break_even_cpa"], "17.50")
        self.assertEqual(result["campaign_conversion_value_check"], "matched_within_0.01")

    def test_missing_campaign_value_marks_check_unavailable(self):
        campaigns = report_file("campaigns.csv", "Campaign,Status,Cost,Conversions\nAlpha,Enabled,20,2\n")
        actions = report_file("actions.csv", "Campaign,Conversion action,Conversions,Conv. value\nAlpha,Purchase,2,100\n")
        result = snapshot(campaigns, actions, "Purchase", Decimal("0.35"), set(), set())
        self.assertEqual(result["conversion_value_source"], "campaign-by-action export")
        self.assertEqual(result["campaign_conversion_value_check"], "unavailable_missing_campaign_column")

    def test_missing_action_columns(self):
        code, stdout, stderr = self.invoke(action_file="campaigns.csv")
        self.assertEqual((code, stdout), (2, ""))
        self.assertIn("Conversion action", stderr)

    def test_explicit_goal_is_absent(self):
        code, stdout, stderr = self.invoke(goal="Phone purchase")
        self.assertEqual((code, stdout), (2, ""))
        self.assertIn("No reported conversions for goal 'Phone purchase'", stderr)

    def test_zero_result_campaigns_require_explicit_goal_scope(self):
        code, stdout, stderr = self.invoke(assume_zero=False)
        self.assertEqual((code, stdout), (2, ""))
        self.assertIn("Black Friday 2025 - Old Promo", stderr)
        self.assertIn("Search - Winter Jackets (new)", stderr)
        self.assertIn("--confirm-zero-result-campaign", stderr)


if __name__ == "__main__":
    main()
