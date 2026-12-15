#!/usr/bin/env python3
"""Check WCAG 2.x contrast for every allowed text pair in a brand palette.

Reads a brand.json (see examples/brand.example.json). Each entry in
"text_pairs" names a foreground colour id, a background colour id and a use:

    body   normal-size text                 needs 4.5:1  (WCAG AA)
    large  headings 24px+, or 18.66px+ bold needs 3.0:1  (WCAG AA large)
    ui     icons, borders, button outlines  needs 3.0:1  (WCAG 1.4.11)

Exit status:
    0  every pair passes its own threshold
    1  at least one pair used for body text is below 4.5:1
    2  bad input (missing file, unknown colour id, bad HEX)
A large or ui pair that fails is reported as FAIL but only body failures set
exit 1, because body text is where low contrast does the most harm.

Use --matrix to print every foreground/background combination, which helps
when choosing which pairs to allow.

Examples:
    python contrast_check.py brand.json
    python contrast_check.py examples/brand.example.json --matrix
    python contrast_check.py --pair "#1C1F24" "#F5F2EC"
    python contrast_check.py brand.json --json

Standard library only. Python 3.9+.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

THRESHOLDS = {"body": 4.5, "large": 3.0, "ui": 3.0}


def parse_hex(value: str) -> tuple[int, int, int]:
    v = value.strip().lstrip("#")
    if len(v) == 3:
        v = "".join(c * 2 for c in v)
    if len(v) != 6:
        raise ValueError(f"not a HEX colour: {value!r}")
    return int(v[0:2], 16), int(v[2:4], 16), int(v[4:6], 16)


def luminance(rgb: tuple[int, int, int]) -> float:
    def chan(c: int) -> float:
        s = c / 255
        return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4

    r, g, b = rgb
    return 0.2126 * chan(r) + 0.7152 * chan(g) + 0.0722 * chan(b)


def ratio(fg: str, bg: str) -> float:
    a, b = luminance(parse_hex(fg)), luminance(parse_hex(bg))
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


def grade(r: float) -> str:
    if r >= 7:
        return "AAA"
    if r >= 4.5:
        return "AA"
    if r >= 3:
        return "AA large"
    return "fail"


def load_brand(path: Path) -> tuple[dict[str, dict], list[dict]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    colours = {c["id"]: c for c in data.get("colours", [])}
    if not colours:
        raise ValueError("brand file has no 'colours' list")
    for c in colours.values():
        parse_hex(c["hex"])
    return colours, data.get("text_pairs", [])


def check_pairs(colours: dict[str, dict], pairs: list[dict]) -> list[dict]:
    results = []
    for p in pairs:
        use = p.get("use", "body")
        if use not in THRESHOLDS:
            raise ValueError(f"unknown use {use!r} in pair {p}; use body, large or ui")
        for key in ("fg", "bg"):
            if p.get(key) not in colours:
                raise ValueError(f"text pair refers to unknown colour id {p.get(key)!r}")
        fg, bg = colours[p["fg"]], colours[p["bg"]]
        r = ratio(fg["hex"], bg["hex"])
        need = THRESHOLDS[use]
        results.append({
            "fg": p["fg"], "bg": p["bg"], "use": use,
            "fg_hex": fg["hex"].upper(), "bg_hex": bg["hex"].upper(),
            "ratio": round(r, 2), "needs": need, "grade": grade(r),
            "pass": r >= need,
        })
    return results


def print_matrix(colours: dict[str, dict]) -> None:
    ids = list(colours)
    width = max(8, max(len(i) for i in ids) + 1)
    print("Contrast matrix (rows = text colour, columns = background):")
    print(" " * width + "".join(f"{i:>{width}}" for i in ids))
    for fg in ids:
        cells = []
        for bg in ids:
            cells.append(f"{'-':>{width}}" if fg == bg else f"{ratio(colours[fg]['hex'], colours[bg]['hex']):>{width}.2f}")
        print(f"{fg:<{width}}" + "".join(cells))
    print("4.5+ body text, 3.0+ large text and UI, below 3.0 decoration only.\n")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        description="WCAG contrast check for every allowed text pair in brand.json. "
                    "Exits 1 if a body-text pair is below 4.5:1.")
    p.add_argument("brand", nargs="?", help="path to brand.json")
    p.add_argument("--pair", nargs=2, metavar=("FG", "BG"), help="check one pair of HEX colours and exit")
    p.add_argument("--matrix", action="store_true", help="also print every colour combination")
    p.add_argument("--json", action="store_true", help="print JSON results")
    args = p.parse_args(argv)

    if args.pair:
        try:
            r = ratio(*args.pair)
        except ValueError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 2
        print(f"{args.pair[0]} on {args.pair[1]}: {r:.2f}:1 ({grade(r)})")
        return 0 if r >= 4.5 else 1

    if not args.brand:
        p.error("give a brand.json path, or --pair FG BG")
    try:
        colours, pairs = load_brand(Path(args.brand))
        results = check_pairs(colours, pairs)
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    body_fail = any(not r["pass"] and r["use"] == "body" for r in results)

    if args.json:
        print(json.dumps({"pairs": results, "body_text_passes": not body_fail}, indent=2))
        return 1 if body_fail else 0

    if args.matrix:
        print_matrix(colours)
    if not results:
        print("No text_pairs in the brand file. Add the pairs you allow, then run again.")
        return 0
    print(f"{'Text':<12} {'Background':<12} {'Use':<6} {'Ratio':>7} {'Needs':>6}  Result")
    for r in results:
        status = "PASS" if r["pass"] else "FAIL"
        print(f"{r['fg']:<12} {r['bg']:<12} {r['use']:<6} {r['ratio']:>6.2f}:1 {r['needs']:>5}:1  {status} ({r['grade']})")
    fails = [r for r in results if not r["pass"]]
    print()
    if body_fail:
        print("FAILED: at least one body-text pair is below 4.5:1. Darken the text, lighten the background, "
              "or remove the pair from text_pairs.")
    elif fails:
        print("Body text passes. Some large/ui pairs fail: use them for decoration only or fix them.")
    else:
        print(f"All {len(results)} pairs pass.")
    return 1 if body_fail else 0


if __name__ == "__main__":
    sys.exit(main())
