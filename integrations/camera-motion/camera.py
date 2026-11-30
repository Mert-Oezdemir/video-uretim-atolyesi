"""Opt-in local camera-reference adapter. No provider calls."""
from __future__ import annotations

import argparse
import importlib.metadata as metadata
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

UPSTREAM = "https://github.com/johnhaofu/camsketch"
REVISION = "f0b9e6497e2046c4fa66199c37e190101bf45303"
MOVES = {
    "slow_dolly_in": "Yavaş yaklaşma",
    "slow_dolly_out": "Yavaş uzaklaşma",
    "reverse_dolly": "Yürüyen kişiden geri çekilme",
    "orbit_left": "Sola yörünge",
    "orbit_right": "Sağa yörünge",
    "crane_up": "Yükselen kamera",
    "crane_arc": "Yükselen yay",
    "arc_around": "Özne etrafında yay",
    "handheld_follow": "Elde takip",
    "parallax_pan_lr": "Paralaks kaydırma",
    "tilt_up": "Yukarı tilt",
    "vertigo_zoom": "Dolly zoom",
}
SIZES = {"16:9": (1280, 720), "9:16": (720, 1280)}


def pinned_install():
    try:
        dist = metadata.distribution("camsketch")
        info = json.loads(dist.read_text("direct_url.json") or "{}")
        return (info.get("url", "").removesuffix(".git") == UPSTREAM
                and info.get("vcs_info", {}).get("commit_id") == REVISION)
    except (metadata.PackageNotFoundError, ValueError, OSError, AttributeError):
        return False


def doctor():
    return {
        "python": sys.version.split()[0],
        "ffmpeg": shutil.which("ffmpeg"),
        "ffprobe": shutil.which("ffprobe"),
        "camsketch_pinned": pinned_install(),
        "chromium_and_webgl": "NOT_VERIFIED",
        "cdn_access": "NOT_VERIFIED",
        "cloud_model": "NOT_VERIFIED",
    }


def validate(args):
    if args.move not in MOVES:
        raise ValueError("Unknown camera move.")
    if not math.isfinite(args.duration) or not 1 <= args.duration <= 15:
        raise ValueError("Duration must be 1–15 seconds.")
    if not math.isfinite(args.fov) or not 20 <= args.fov <= 80:
        raise ValueError("FOV must be 20–80 degrees.")
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}", args.name):
        raise ValueError("Use a simple shot name (letters, digits, _ or -).")
    job = Path(args.job).resolve(strict=True)
    if not job.is_dir():
        raise ValueError("Job must be an existing directory.")
    parent = job / "camera-motion"
    if parent.is_symlink() or (parent.exists() and not parent.is_dir()):
        raise ValueError("Unsafe camera-motion directory.")
    target = parent / args.name
    if target.exists() or target.is_symlink():
        raise ValueError("Shot already exists; choose a new name.")
    return target


def probe(path, width, height, duration, fps):
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=codec_name,width,height,avg_frame_rate:format=duration",
         "-of", "json", str(path)],
        check=True, capture_output=True, text=True, timeout=30)
    data = json.loads(result.stdout)
    video = data["streams"][0]
    num, den = map(int, video["avg_frame_rate"].split("/"))
    seconds = float(data["format"]["duration"])
    if (video["codec_name"] != "h264" or (video["width"], video["height"]) != (width, height)
            or den <= 0 or abs(num / den - fps) > .01
            or not math.isfinite(seconds) or abs(seconds - duration) > max(.15, 2 / fps)):
        raise RuntimeError("Unexpected MP4 properties: " + json.dumps(data))
    return data


def render(args):
    target = validate(args)
    if not args.allow_network:
        raise ValueError("CamSketch loads Three.js from esm.sh. Explicit --allow-network is required.")
    report = doctor()
    if not all(report[k] for k in ("ffmpeg", "ffprobe", "camsketch_pinned")):
        raise RuntimeError("Run doctor; install the pinned CamSketch and FFmpeg/FFprobe first.")
    w, h = SIZES[args.aspect]
    target.parent.mkdir(exist_ok=True)
    # Upstream deletes frame files with a matching stem. Isolate every run.
    with tempfile.TemporaryDirectory(prefix=".camera-", dir=target.parent) as tmp:
        path = Path(tmp) / "reference.mp4"
        command = [sys.executable, "-m", "camsketch.cli", "render",
                   "--move", args.move, "--duration", str(args.duration),
                   "--fov", str(args.fov), "--fps", str(args.fps),
                   "--width", str(w), "--height", str(h), "--out", str(path)]
        subprocess.run(command, check=True, timeout=900, cwd=tmp,
                       env={**os.environ, "PYTHONIOENCODING": "utf-8"})
        checked = probe(path, w, h, args.duration, args.fps)
        manifest = {"backend": "camsketch", "revision": REVISION,
                    "move": args.move, "aspect": args.aspect,
                    "duration": args.duration, "fps": args.fps, "fov": args.fov,
                    "probe": checked, "cloud_generation": "NOT_RUN",
                    "review": "REQUIRED"}
        # mkdir is exclusive: existing shots cannot be overwritten.
        target.mkdir()
        try:
            shutil.copyfile(path, target / "reference.mp4")
            (target / "manifest.json").write_text(
                json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        except BaseException:
            # Remove only files created in this new, exclusively created directory.
            for name in ("reference.mp4", "manifest.json"):
                (target / name).unlink(missing_ok=True)
            target.rmdir()
            raise
    return target


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("doctor")
    sub.add_parser("list")
    r = sub.add_parser("render")
    r.add_argument("--job", required=True)
    r.add_argument("--name", required=True)
    r.add_argument("--move", choices=MOVES, required=True)
    r.add_argument("--aspect", choices=SIZES, default="16:9")
    r.add_argument("--duration", type=float, default=5)
    r.add_argument("--fps", type=int, choices=(24, 30), default=24)
    r.add_argument("--fov", type=float, default=35)
    r.add_argument("--allow-network", action="store_true")
    args = parser.parse_args(argv)
    try:
        if args.cmd == "doctor":
            print(json.dumps(doctor(), ensure_ascii=False, indent=2))
        elif args.cmd == "list":
            print(json.dumps(MOVES, ensure_ascii=False, indent=2))
        else:
            print(render(args))
    except (ValueError, RuntimeError, OSError, subprocess.SubprocessError, KeyError, IndexError) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    # Windows redirected consoles may default to cp1252, not Turkish UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    raise SystemExit(main())
