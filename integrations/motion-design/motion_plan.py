"""Offline motion plan validation and a text-only nine-frame design sheet."""
import argparse
import html
import json
import math
import re
from pathlib import Path

STYLES = {"launch", "talking_head", "hypermotion", "real_estate", "explainer_2d", "editorial"}
HEX = re.compile(r"#[0-9a-fA-F]{6}")
ID = re.compile(r"[A-Za-z0-9_-]{1,64}")


def validate(plan):
    def require(ok, msg):
        if not ok:
            raise ValueError(msg)

    def number(x):
        return type(x) in (int, float) and math.isfinite(x)

    def nonempty(x):
        return isinstance(x, str) and bool(x.strip())

    def records(key):
        items = plan.get(key)
        require(isinstance(items, list), key + " must be a list")
        index = {}
        for item in items:
            require(isinstance(item, dict), key + " entry must be an object")
            ident = item.get("id")
            require(isinstance(ident, str) and ID.fullmatch(ident), key + " invalid id")
            require(ident not in index, key + " duplicate id: " + ident)
            index[ident] = item
        return index

    require(isinstance(plan, dict), "plan must be an object")
    require(type(plan.get("version")) is int and plan["version"] == 1, "version must be 1")
    for key in ("title", "language"):
        require(nonempty(plan.get(key)), key + " required")
    require(plan.get("style") in STYLES if isinstance(plan.get("style"), str) else False, "unknown style")
    require(plan.get("aspect") in ("16:9", "9:16", "1:1"), "invalid aspect")
    duration = plan.get("duration")
    require(number(duration) and duration > 0, "duration must be positive")
    require(type(plan.get("fps")) is int and 1 <= plan["fps"] <= 120, "invalid fps")
    brand = plan.get("brand")
    require(isinstance(brand, dict) and nonempty(brand.get("font")), "brand.font required")
    for key in ("foreground", "background", "accent"):
        require(isinstance(brand.get(key), str) and HEX.fullmatch(brand[key]), "invalid brand " + key)
    budget = plan.get("budget")
    require(isinstance(budget, dict), "budget required")
    cap = budget.get("max_credits")
    require(number(cap) and cap >= 0, "budget.max_credits must be nonnegative")
    sources, assets, scenes = (records(k) for k in ("sources", "assets", "scenes"))
    for source in sources.values():
        for key in ("title", "locator", "checked_date"):
            require(nonempty(source.get(key)), "source " + key + " required")
    for asset in assets.values():
        for key in ("locator", "rights", "role"):
            require(nonempty(asset.get(key)), "asset " + key + " required")
    require(bool(scenes), "at least one scene required")
    cursor = 0.0
    total = 0.0
    for ident, scene in scenes.items():
        start, end = scene.get("start"), scene.get("end")
        require(number(start) and number(end) and end > start and start >= 0, ident + ": invalid interval")
        require(abs(start - cursor) <= 1e-6, ident + ": gap or overlap")
        require(end <= duration + 1e-6, ident + ": exceeds duration")
        cursor = end
        for key in ("narration", "text"):
            require(isinstance(scene.get(key), str), ident + ": " + key + " must be text")
        for key in ("visual", "motion"):
            require(nonempty(scene.get(key)), ident + ": " + key + " required")
        for key, index in (("source_ids", sources), ("asset_ids", assets)):
            refs = scene.get(key)
            require(isinstance(refs, list) and all(isinstance(x, str) and x in index for x in refs), ident + ": invalid " + key)
        claims = scene.get("claims")
        require(isinstance(claims, list), ident + ": claims list required")
        for claim in claims:
            require(isinstance(claim, dict) and nonempty(claim.get("text")), ident + ": invalid claim")
            sid = claim.get("source_id")
            require(isinstance(sid, str) and sid in scene["source_ids"], ident + ": claim missing source")
        engine = scene.get("engine")
        require(engine in ("local", "cloud"), ident + ": unknown engine")
        if engine == "cloud":
            estimate = scene.get("estimated_credits")
            require(number(estimate) and estimate > 0, ident + ": positive estimated_credits required")
            total += estimate
    require(abs(cursor - duration) <= 1e-6, "scenes must cover full duration")
    require(total <= cap + 1e-9, "estimated cloud credits exceed plan budget")
    return {"scenes": len(scenes), "duration": duration, "estimated_credits": total,
            "status": "PLAN_VALID", "note": "Structure only; no rights, factual, visual or spend authorization verified."}


def design_sheet(plan):
    validate(plan)
    esc = lambda value: html.escape(str(value), quote=True)
    brand = plan["brand"]
    cards = []
    for i in range(9):
        t = plan["duration"] * (i + 0.5) / 9
        scene = next(s for s in plan["scenes"] if s["end"] > t)
        cards.append(
            "<article><small>FRAME " + str(i + 1) + " | " + esc(scene["id"]) + " | "
            + format(t, ".2f") + "s</small><h2>" + esc(scene["text"]) + "</h2><p>"
            + esc(scene["visual"]) + "</p><p>Hareket: " + esc(scene["motion"])
            + "</p><p>Anlatım: " + esc(scene["narration"]) + "</p><small>Kaynak: "
            + esc(", ".join(scene["source_ids"]) or "—") + "</small></article>"
        )
    # Font name is displayed, not interpolated into CSS. Only validated hex colors enter CSS.
    css = ("body{font:16px system-ui,sans-serif;margin:2rem;background:" + brand["background"]
           + ";color:" + brand["foreground"] + "}main{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1rem}"
           + "article{border:1px solid " + brand["accent"] + ";padding:1rem;overflow-wrap:anywhere}"
           + "h2{color:" + brand["accent"] + "}small{font-size:.85rem}"
           + "@media(max-width:700px){main{grid-template-columns:1fr}}")
    return ('<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
            '<title>Motion design sheet</title><style>' + css + '</style><body><h1>' + esc(plan["title"])
            + '</h1><p>METİN TASLAĞI — gerçek storyboard kareleri veya video değildir.</p><p>'
            + esc(plan["style"]) + ' | ' + esc(plan["aspect"]) + ' | ' + esc(plan["duration"])
            + ' s | Font hedefi: ' + esc(brand["font"]) + '</p><main>' + ''.join(cards) + '</main></body></html>')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("validate", "sheet"):
        sub = commands.add_parser(name)
        sub.add_argument("plan", type=Path)
        if name == "sheet":
            sub.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        plan = json.loads(args.plan.read_text(encoding="utf-8"))
        report = validate(plan)
        if args.command == "sheet":
            content = design_sheet(plan)
            args.output.parent.mkdir(parents=True, exist_ok=True)
            with args.output.open("x", encoding="utf-8") as fp:
                fp.write(content)
            report["sheet"] = str(args.output)
        print(json.dumps(report, ensure_ascii=False))
    except (ValueError, OSError, TypeError, OverflowError) as exc:
        parser.exit(2, "BLOCKED: " + str(exc) + "\n")


if __name__ == "__main__":
    main()
