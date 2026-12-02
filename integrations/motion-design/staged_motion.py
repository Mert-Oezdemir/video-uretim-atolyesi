"""Offline four-route motion production packet; no provider or render calls."""
import argparse
import hashlib
import json
import re
from pathlib import Path

ROUTES = {
    "explainer_2d": ("brief", "assets", "design", "animation", "audio", "review"),
    "talking_head": ("brief", "source_lock", "angle_preview", "angle_final", "graphics", "audio", "review"),
    "product_3d": ("brief", "design", "geometry", "motion_preview", "picture_lock", "audio", "review"),
    "launch": ("brief", "brand_kit", "design", "assets", "animation", "audio", "review"),
}
ID = re.compile(r"[A-Za-z0-9_-]{1,64}")
HASH = re.compile(r"[0-9a-f]{64}")

def require(ok, message):
    if not ok:
        raise ValueError(message)

def integer(value, minimum=0):
    return type(value) is int and value >= minimum

def records(value, label):
    require(isinstance(value, list), label + " must be a list")
    result = {}
    for item in value:
        require(isinstance(item, dict), label + " item must be object")
        key = item.get("id")
        require(isinstance(key, str) and ID.fullmatch(key) and key not in result, label + ": invalid or duplicate id")
        result[key] = item
    return result

def validate(packet):
    require(isinstance(packet, dict) and type(packet.get("version")) is int and packet["version"] == 1, "version 1 required")
    route = packet.get("route")
    require(isinstance(route, str) and route in ROUTES, "unknown route")
    fps, frames = packet.get("fps"), packet.get("duration_frames")
    require(integer(fps, 1) and fps <= 120 and integer(frames, 1), "invalid timeline")
    cap = packet.get("budget_cap_credits")
    require(integer(cap), "integer nonnegative credit cap required")
    stages = records(packet.get("stages"), "stages")
    require(tuple(stages) == ROUTES[route], "stage sequence differs from route")
    pending = False
    for name, stage in stages.items():
        status = stage.get("status")
        require(status in ("pending", "reviewed"), name + ": invalid status")
        evidence = stage.get("evidence")
        require(isinstance(evidence, list), name + ": evidence list required")
        if status == "reviewed":
            require(not pending and bool(evidence), name + ": earlier stage pending or evidence missing")
        else:
            pending = True
        for entry in evidence:
            require(isinstance(entry, dict), name + ": invalid evidence")
            locator, digest = entry.get("path"), entry.get("sha256")
            require(isinstance(locator, str) and locator.strip() and isinstance(digest, str) and HASH.fullmatch(digest), name + ": path and sha256 required")
    shots = records(packet.get("shots"), "shots")
    require(bool(shots), "at least one shot required")
    total, cursor = 0, 0
    for key, shot in shots.items():
        start, end = shot.get("start_frame"), shot.get("end_frame")
        require(integer(start) and integer(end, 1) and start == cursor and start < end <= frames, key + ": gap, overlap or invalid interval")
        cursor = end
        engine = shot.get("engine")
        require(engine in ("local", "cloud"), key + ": unknown engine")
        passes = shot.get("passes")
        require(isinstance(passes, list), key + ": passes list required")
        if engine == "local":
            require(not passes, key + ": local shot cannot have cloud quotes")
        else:
            require(bool(passes), key + ": missing cloud quote")
            kinds = []
            for p in passes:
                require(isinstance(p, dict), key + ": invalid pass")
                kind = p.get("kind")
                require(kind in ("preview", "final", "asset", "audio"), key + ": invalid pass kind")
                kinds.append(kind)
                for field in ("quote_credits", "variants", "max_attempts"):
                    require(integer(p.get(field), 0 if field == "quote_credits" else 1), key + ": invalid " + field)
                require(isinstance(p.get("provider"), str) and p["provider"].strip() and isinstance(p.get("model"), str) and p["model"].strip(), key + ": provider/model required")
                total += p["quote_credits"] * p["variants"] * p["max_attempts"]
                if kind in ("preview", "final"):
                    require(integer(p.get("height"), 1), key + ": resolution required")
            if route == "talking_head" and ("preview" in kinds or "final" in kinds):
                require("preview" in kinds and "final" in kinds and kinds.index("preview") < kinds.index("final"), key + ": preview before final required")
                preview = next(p for p in passes if p["kind"] == "preview")
                final = next(p for p in passes if p["kind"] == "final")
                require(preview["height"] < final["height"], key + ": preview must be lower resolution")
    require(cursor == frames, "shots must cover timeline")
    require(total <= cap, "worst-case cloud quote exceeds budget")
    cues = records(packet.get("audio_cues"), "audio_cues")
    for key, cue in cues.items():
        require(integer(cue.get("frame")) and cue["frame"] < frames, key + ": cue outside timeline")
        require(isinstance(cue.get("purpose"), str) and cue["purpose"].strip(), key + ": purpose required")
    revision = packet.get("revision", "initial")
    require(revision in ("initial", "graphics_only", "audio_only", "picture"), "invalid revision")
    if revision in ("graphics_only", "audio_only"):
        digest = packet.get("locked_picture_sha256")
        require(isinstance(digest, str) and HASH.fullmatch(digest), "locked picture hash required")
        require(all(p["kind"] == "audio" and revision == "audio_only" for s in shots.values() for p in s["passes"]), "layer-only revision cannot re-quote picture generation")
    return {"status": "STRUCTURE_VALID", "route": route, "frames": frames, "fps": fps,
            "worst_case_credits": total, "next_stage": next((k for k,v in stages.items() if v["status"] == "pending"), None),
            "note": "Quotes and recorded reviews are not live prices, spend permission, or visual approval."}

def verify_evidence(packet, workspace):
    """Check local files against declared hashes; reject paths outside workspace."""
    validate(packet)
    base = workspace.resolve(strict=True)
    require(base.is_dir(), "workspace must be directory")
    count = 0
    for stage in packet["stages"]:
        for entry in stage["evidence"]:
            rel = Path(entry["path"])
            require(not rel.is_absolute() and ".." not in rel.parts, "unsafe evidence path")
            path = (base / rel).resolve(strict=True)
            require(path.is_relative_to(base) and path.is_file(), "evidence outside workspace or not file")
            digest = hashlib.sha256()
            with path.open("rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(chunk)
            require(digest.hexdigest() == entry["sha256"], "evidence hash mismatch: " + entry["path"])
            count += 1
    return {"status": "HASHES_VERIFIED", "files": count, "note": "Hash match is not visual approval or authorization."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packet", type=Path)
    parser.add_argument("--workspace", type=Path)
    args = parser.parse_args()
    try:
        packet = json.loads(args.packet.read_text(encoding="utf-8"))
        report = validate(packet)
        if args.workspace is not None:
            report["evidence"] = verify_evidence(packet, args.workspace)
        print(json.dumps(report, ensure_ascii=False))
    except (ValueError, OSError, TypeError, OverflowError) as exc:
        parser.exit(2, "BLOCKED: " + str(exc) + "\n")

if __name__ == "__main__":
    main()
