import importlib.util
import tempfile
import os
import subprocess
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("camera", Path(__file__).resolve().parents[1] / "camera.py")
camera = importlib.util.module_from_spec(spec)
spec.loader.exec_module(camera)


class CameraTest(unittest.TestCase):
    def args(self, root, **kw):
        data = dict(job=root, name="shot", move="crane_arc", duration=5,
                    fov=35, fps=24, aspect="9:16", allow_network=False)
        data.update(kw)
        return SimpleNamespace(**data)

    def test_catalog(self):
        self.assertEqual(len(camera.MOVES), 12)
        self.assertEqual(camera.SIZES["9:16"], (720, 1280))

    def test_list_with_legacy_console_encoding(self):
        result = subprocess.run([sys.executable, str(Path(camera.__file__)), "list"],
                                env={**os.environ, "PYTHONIOENCODING": "cp1252"},
                                capture_output=True, check=True)
        self.assertIn("Yavaş yaklaşma", result.stdout.decode("utf-8"))

    def test_no_network_default(self):
        with tempfile.TemporaryDirectory() as root, patch.object(camera.subprocess, "run") as run:
            with self.assertRaisesRegex(ValueError, "allow-network"):
                camera.render(self.args(root))
            run.assert_not_called()
            self.assertEqual(list(Path(root).iterdir()), [])

    def test_invalid(self):
        with tempfile.TemporaryDirectory() as root:
            for change in ({"name": "../evil"}, {"duration": float("nan")},
                           {"duration": 30}, {"fov": 100}, {"move": "bad"}):
                with self.subTest(change=change), self.assertRaises(ValueError):
                    camera.validate(self.args(root, **change))

    def test_existing_shot(self):
        with tempfile.TemporaryDirectory() as root:
            shot = Path(root) / "camera-motion" / "shot"
            shot.mkdir(parents=True)
            (shot / "reference.mp4").write_bytes(b"keep")
            with self.assertRaises(ValueError):
                camera.validate(self.args(root))
            self.assertEqual((shot / "reference.mp4").read_bytes(), b"keep")

    def test_mock_render_isolated_and_manifest(self):
        with tempfile.TemporaryDirectory() as root:
            def fake_run(cmd, **kw):
                Path(cmd[cmd.index("--out") + 1]).write_bytes(b"mock")
            with patch.object(camera, "doctor", return_value=dict(ffmpeg="x", ffprobe="x", camsketch_pinned=True)), \
                    patch.object(camera.subprocess, "run", side_effect=fake_run), \
                    patch.object(camera, "probe", return_value={"mock": True}):
                shot = camera.render(self.args(root, allow_network=True))
            self.assertEqual((shot / "reference.mp4").read_bytes(), b"mock")
            self.assertIn("NOT_RUN", (shot / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(list(shot.parent.iterdir()), [shot])


if __name__ == "__main__":
    unittest.main()
