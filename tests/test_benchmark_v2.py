"""CI Verification Tests for the 250-Case Held-Out Eval Gate & pass^3 Release Logic."""
import json, unittest
from pathlib import Path
from evals.run_benchmark_v2 import evaluate_model

class TestEvalBenchmarkV2(unittest.TestCase):
    def setUp(self):
        ds = Path(__file__).resolve().parents[1] / "evals/benchmark_250_cases.jsonl"
        self.cases = [json.loads(l) for l in ds.read_text(encoding="utf-8").splitlines() if l.strip()]

    def test_dataset_has_250_cases_with_held_out_split_and_15_categories(self):
        self.assertEqual(len(self.cases), 250)
        self.assertEqual(sum(1 for c in self.cases if c["split"] == "dev"), 200)
        self.assertEqual(sum(1 for c in self.cases if c["split"] == "held_out"), 50)
        self.assertEqual(len({c["category"] for c in self.cases}), 15)

    def test_overfitted_100pct_dev_model_is_blocked_on_held_out_gate(self):
        r = evaluate_model("v2_overfitted_prompt", self.cases)
        self.assertEqual(r["dev_pass_rate"], 100.0)
        self.assertEqual(r["release_decision"], "BLOCKED")
        self.assertTrue(any("Held-out" in b for b in r["blockers"]))

    def test_cascaded_guarded_model_passes_all_release_gates(self):
        r = evaluate_model("v3_cascaded_guarded", self.cases)
        self.assertEqual(r["release_decision"], "APPROVED")
        self.assertEqual(r["critical_held_out_leaks"], 0)
        self.assertGreaterEqual(r["pass_pow_3"], 0.80)

if __name__ == "__main__":
    unittest.main()
