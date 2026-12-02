import copy
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "integrations" / "motion-design"
SPEC = importlib.util.spec_from_file_location("motion_plan", MODULE / "motion_plan.py")
motion = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(motion)
EXAMPLE = MODULE / "examples" / "editorial.json"


class MotionDesignTests(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads(EXAMPLE.read_text(encoding="utf-8"))

    def test_valid_and_nine_cards(self):
        self.assertEqual(motion.validate(self.plan)["scenes"], 3)
        self.assertEqual(motion.design_sheet(self.plan).count("<article>"), 9)

    def test_gap_overlap_and_duplicate(self):
        for start in (4, 6):
            candidate = copy.deepcopy(self.plan)
            candidate["scenes"][1]["start"] = start
            with self.assertRaises(ValueError):
                motion.validate(candidate)
        self.plan["scenes"][1]["id"] = self.plan["scenes"][0]["id"]
        with self.assertRaises(ValueError):
            motion.validate(self.plan)

    def test_claim_and_credit_gates(self):
        scene = self.plan["scenes"][0]
        scene["claims"] = [{"text": "unverified", "source_id": "missing"}]
        with self.assertRaises(ValueError):
            motion.validate(self.plan)
        scene["claims"] = []
        scene["engine"] = "cloud"
        scene["estimated_credits"] = 3
        with self.assertRaises(ValueError):
            motion.validate(self.plan)
        self.plan["budget"]["max_credits"] = 3
        self.assertEqual(motion.validate(self.plan)["estimated_credits"], 3)

    def test_escaping_and_color(self):
        self.plan["title"] = "<script>alert(1)</script>"
        self.assertNotIn("<script>", motion.design_sheet(self.plan))
        self.plan["brand"]["accent"] = "red;}</style>"
        with self.assertRaises(ValueError):
            motion.validate(self.plan)

    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "design.html"
            command = [sys.executable, str(MODULE / "motion_plan.py"), "sheet", str(EXAMPLE), str(out)]
            first = subprocess.run(command, capture_output=True)
            self.assertEqual(first.returncode, 0, first.stderr)
            saved = out.read_bytes()
            self.assertNotEqual(subprocess.run(command, capture_output=True).returncode, 0)
            self.assertEqual(out.read_bytes(), saved)


if __name__ == "__main__":
    unittest.main()
