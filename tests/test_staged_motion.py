import copy
import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

MODULE = Path(__file__).resolve().parents[1] / "integrations" / "motion-design"
SPEC = importlib.util.spec_from_file_location("staged_motion", MODULE / "staged_motion.py")
motion = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(motion)

class StagedMotionTests(unittest.TestCase):
    def setUp(self):
        self.packet = json.loads((MODULE / "examples" / "staged-talking-head.json").read_text(encoding="utf-8"))

    def test_four_routes(self):
        for route, stages in motion.ROUTES.items():
            p = copy.deepcopy(self.packet)
            p["route"] = route
            p["stages"] = [{"id": x, "status": "pending", "evidence": []} for x in stages]
            self.assertEqual(motion.validate(p)["next_stage"], stages[0])

    def test_cost_and_resolution(self):
        self.assertEqual(motion.validate(self.packet)["worst_case_credits"], 18)
        self.packet["budget_cap_credits"] = 17
        with self.assertRaises(ValueError):
            motion.validate(self.packet)
        self.packet["budget_cap_credits"] = 18
        self.packet["shots"][0]["passes"][0]["height"] = 2160
        with self.assertRaises(ValueError):
            motion.validate(self.packet)

    def test_stage_order_and_timing(self):
        p = copy.deepcopy(self.packet)
        p["stages"][1].update(status="reviewed", evidence=[{"path":"a", "sha256":"a"*64}])
        with self.assertRaises(ValueError):
            motion.validate(p)
        p = copy.deepcopy(self.packet)
        p["audio_cues"][0]["frame"] = p["duration_frames"]
        with self.assertRaises(ValueError):
            motion.validate(p)
        self.packet["shots"][0]["start_frame"] = 1
        with self.assertRaises(ValueError):
            motion.validate(self.packet)

    def test_layer_only_cannot_regenerate(self):
        self.packet.update(revision="graphics_only", locked_picture_sha256="a"*64)
        with self.assertRaises(ValueError):
            motion.validate(self.packet)
        self.packet["shots"][0].update(engine="local", passes=[])
        self.assertEqual(motion.validate(self.packet)["worst_case_credits"], 0)

    def test_hash_and_escape(self):
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp)
            (base / "a.txt").write_bytes(b"sample")
            entry = {"path":"a.txt", "sha256":hashlib.sha256(b"sample").hexdigest()}
            self.packet["stages"][0].update(status="reviewed", evidence=[entry])
            self.assertEqual(motion.verify_evidence(self.packet, base)["files"], 1)
            (base / "a.txt").write_bytes(b"changed")
            with self.assertRaises(ValueError):
                motion.verify_evidence(self.packet, base)
            entry["path"] = "../a.txt"
            with self.assertRaises(ValueError):
                motion.verify_evidence(self.packet, base)

if __name__ == "__main__":
    unittest.main()
