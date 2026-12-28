import unittest, pandas as pd
from pathlib import Path

CAP = Path(__file__).resolve().parents[3] / "mba-analytics-portfolio"

class TestPortfolioDataQuality(unittest.TestCase):
    def test_telco_no_null_ids(self):
        df = pd.read_csv(CAP / "01_saas_retention_unit_economics/data/raw/Telco-Customer-Churn.csv")
        self.assertEqual(df["customerID"].isna().sum(), 0)
        self.assertEqual(len(df), 7043)

    def test_retail_pvm_reconciles_to_zero(self):
        import json
        d = json.loads((CAP / "02_retail_margin_inventory_optimization/data/processed/summary_metrics.json").read_text(encoding="utf-8"))
        self.assertAlmostEqual(d["pvm_bridge"]["reconcile_diff"], 0.0, places=4)

    def test_credit_clean_rows_and_auc(self):
        import json
        d = json.loads((CAP / "03_fintech_credit_risk_portfolio_sim/data/processed/summary_metrics.json").read_text(encoding="utf-8"))
        self.assertGreater(d["policy_summary"]["test_auc"], 0.90)

    def test_ab_srm_passed(self):
        import json
        d = json.loads((CAP / "04_marketing_mix_attribution_ab_test/data/processed/summary_metrics.json").read_text(encoding="utf-8"))
        self.assertTrue(d["ab_test"]["srm_passed"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
