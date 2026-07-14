import json
import unittest
from pathlib import Path

from security_intel_advisor.engine import CONTROLS, assess, render_markdown, validate


ROOT = Path(__file__).resolve().parents[1]


class SecurityAssessmentTests(unittest.TestCase):
    def setUp(self):
        self.payload = json.loads((ROOT / "fixtures" / "sample_assessment.json").read_text())

    def test_assessment_is_deterministic(self):
        self.assertEqual(assess(self.payload), assess(self.payload))

    def test_risk_is_bounded(self):
        result = assess(self.payload)
        self.assertGreaterEqual(result["risk"]["score"], 0)
        self.assertLessEqual(result["risk"]["score"], 100)

    def test_invalid_evidence_value_is_rejected(self):
        self.payload["observations"][0]["directness"] = 99
        with self.assertRaises(ValueError):
            validate(self.payload)

    def test_output_contract_is_bounded_and_controls_are_category_derived(self):
        result = assess(self.payload)
        self.assertEqual(
            set(result),
            {
                "subject", "context", "risk", "observations", "assets",
                "constraints", "defensive_controls", "assessment_limits",
            },
        )
        categories = sorted({item["category"] for item in self.payload["observations"]})
        expected_controls = [
            control for category in categories for control in CONTROLS[category]
        ]
        self.assertEqual(result["defensive_controls"], expected_controls)
        self.assertTrue(all(isinstance(control, str) and control.endswith(".") for control in expected_controls))
        self.assertEqual(
            result["assessment_limits"],
            [
                "Observations are user-supplied and remain unverified.",
                "This assessment does not identify an actor or establish intent.",
                "Consequential decisions require qualified human review.",
            ],
        )
        for observation in result["observations"]:
            self.assertEqual(
                set(observation),
                {"category", "statement", "evidence_score", "impact", "weighted_score"},
            )

    def test_markdown_contains_evidence_and_limits(self):
        brief = render_markdown(assess(self.payload))
        self.assertIn("## Evidence register", brief)
        self.assertIn("## Assessment limits", brief)

    def test_committed_examples_are_current(self):
        result = assess(self.payload)
        committed_json = json.loads(
            (ROOT / "examples" / "security_assessment.json").read_text(encoding="utf-8")
        )
        committed_markdown = (
            ROOT / "examples" / "security_brief.md"
        ).read_text(encoding="utf-8")
        self.assertEqual(result, committed_json)
        self.assertEqual(render_markdown(result), committed_markdown)


if __name__ == "__main__":
    unittest.main()
