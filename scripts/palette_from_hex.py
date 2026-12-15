#!/usr/bin/env python3
"""Turn up to six HEX colours into a brand palette with roles and shares.

For each colour it reports: role, share of layout, HEX, RGB and an
approximate CMYK conversion. CMYK here is a naive device-independent
estimate: it is a starting point for a printer, never a final print value.

Roles and default shares (percent of a typical layout):
    base 40, primary 30, secondary 12, ink 8, support 6, accent 4

By default roles are assigned automatically:
    lightest colour      -> base     (backgrounds, paper)
    darkest colour       -> ink      (body text)
    most saturated left  -> accent   (one call to action per layout)
    the rest, in the order given -> primary, secondary, support
Use --keep-order to assign roles in the order the colours are given instead.

Examples:
    python palette_from_hex.py "#F5F2EC" "#1F4E5A" "#8FA89B" "#1C1F24" "#D9D3C7" "#C2410C"
    python palette_from_hex.py F5F2EC 1F4E5A 1C1F24 --json
    python palette_from_hex.py F5F2EC 1F4E5A 8FA89B 1C1F24 D9D3C7 C2410C --shares 50,25,10,8,4,3

Standard library only. Python 3.9+.
"""
from __future__ import annotations

import argparse
import colorsys
import json
import sys

ROLE_ORDER = ["base", "primary", "secondary", "ink", "support", "accent"]
DEFAULT_SHARES = {"base": 40, "primary": 30, "secondary": 12, "ink": 8, "support": 6, "accent": 4}
ROLE_USE = {
    "base": "Backgrounds and paper. The calm field everything sits on.",
    "primary": "The colour people remember. Large blocks, headers, covers.",
    "secondary": "Supports primary. Panels, illustrations, secondary blocks.",
    "ink": "Body text, icons and fine lines.",
    "support": "Dividers, table rows, quiet backgrounds.",
    "accent": "One call to action or highlight per layout. Never a background.",
}


def parse_hex(value: str) -> str:
    """Return a normalised #RRGGBB string or raise ValueError."""
    v = value.strip().lstrip("#")
    if len(v) == 3:
        v = "".join(c * 2 for c in v)
    if len(v) != 6 or any(c not in "0123456789abcdefABCDEF" for c in v):
        raise ValueError(f"not a HEX colour: {value!r}")
    return "#" + v.upper()


def hex_to_rgb(hex_value: str) -> tuple[int, int, int]:
    v = hex_value.lstrip("#")
    return int(v[0:2], 16), int(v[2:4], 16), int(v[4:6], 16)


def rgb_to_cmyk(r: int, g: int, b: int) -> tuple[int, int, int, int]:
    """Naive RGB -> CMYK in whole percent. Approximate only."""
    rf, gf, bf = r / 255, g / 255, b / 255
    k = 1 - max(rf, gf, bf)
    if k >= 1:
        return 0, 0, 0, 100
    c = (1 - rf - k) / (1 - k)
    m = (1 - gf - k) / (1 - k)
    y = (1 - bf - k) / (1 - k)
    return tuple(round(x * 100) for x in (c, m, y, k))  # type: ignore[return-value]


def relative_luminance(r: int, g: int, b: int) -> float:
    def chan(c: int) -> float:
        s = c / 255
        return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4

    return 0.2126 * chan(r) + 0.7152 * chan(g) + 0.0722 * chan(b)


def saturation(r: int, g: int, b: int) -> float:
    _, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    # Weight by distance from mid-grey lightness so near-white/black tints
    # do not win the accent slot.
    return s * (1 - abs(2 * l - 1))


def assign_roles(colours: list[str], keep_order: bool) -> list[str]:
    """Return one role per colour, in the same order as the input."""
    n = len(colours)
    if keep_order:
        return ROLE_ORDER[:n]
    rgb = [hex_to_rgb(c) for c in colours]
    lum = [relative_luminance(*x) for x in rgb]
    idx = list(range(n))
    base = max(idx, key=lambda i: lum[i])
    ink = min((i for i in idx if i != base), key=lambda i: lum[i])
    rest = [i for i in idx if i not in (base, ink)]
    roles: dict[int, str] = {base: "base", ink: "ink"}
    if n >= 4:
        accent = max(rest, key=lambda i: saturation(*rgb[i]))
        roles[accent] = "accent"
        rest.remove(accent)
    for i, role in zip(rest, ["primary", "secondary", "support"]):
        roles[i] = role
    return [roles[i] for i in idx]


def build_palette(colours: list[str], shares: dict[str, float], keep_order: bool) -> list[dict]:
    roles = assign_roles(colours, keep_order)
    total = sum(shares[r] for r in roles)
    rows = []
    for hex_value, role in zip(colours, roles):
        r, g, b = hex_to_rgb(hex_value)
        rows.append({
            "role": role,
            "share": round(shares[role] * 100 / total),
            "hex": hex_value,
            "rgb": [r, g, b],
            "cmyk_approx": list(rgb_to_cmyk(r, g, b)),
            "luminance": round(relative_luminance(r, g, b), 4),
            "use": ROLE_USE[role],
        })
    rows.sort(key=lambda x: ROLE_ORDER.index(x["role"]))
    # Fix rounding drift so shares always add to 100.
    drift = 100 - sum(x["share"] for x in rows)
    rows[0]["share"] += drift
    return rows


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        description="Assign roles and layout shares to up to six HEX colours; print RGB and approximate CMYK.",
        epilog="CMYK values are approximate. Ask the printer for a proof before a print run.",
    )
    p.add_argument("hex", nargs="+", help="two to six HEX colours, with or without #")
    p.add_argument("--keep-order", action="store_true",
                   help="assign roles in the order given: base, primary, secondary, ink, support, accent")
    p.add_argument("--shares", help="six comma-separated numbers for base,primary,secondary,ink,support,accent "
                                    "(default 40,30,12,8,6,4)")
    p.add_argument("--json", action="store_true", help="print JSON instead of a table")
    args = p.parse_args(argv)

    if not 2 <= len(args.hex) <= 6:
        p.error("give between two and six colours (six is the maximum for a brand palette)")
    try:
        colours = [parse_hex(h) for h in args.hex]
    except ValueError as exc:
        p.error(str(exc))
    if len(set(colours)) != len(colours):
        p.error("the same colour is listed twice")

    shares = dict(DEFAULT_SHARES)
    if args.shares:
        try:
            vals = [float(x) for x in args.shares.split(",")]
        except ValueError:
            p.error("--shares must be six numbers separated by commas")
        if len(vals) != 6:
            p.error("--shares needs exactly six numbers")
        shares = dict(zip(ROLE_ORDER, vals))

    rows = build_palette(colours, shares, args.keep_order)

    if args.json:
        print(json.dumps({"colours": rows, "note": "cmyk_approx is a naive conversion; proof before printing"}, indent=2))
        return 0

    print(f"{'Role':<10} {'Share':>5}  {'HEX':<8} {'RGB':<15} {'CMYK (approx)':<17} Use")
    for x in rows:
        rgb = ",".join(str(v) for v in x["rgb"])
        cmyk = ",".join(str(v) for v in x["cmyk_approx"])
        print(f"{x['role']:<10} {x['share']:>4}%  {x['hex']:<8} {rgb:<15} {cmyk:<17} {x['use']}")
    print("\nCMYK values are approximate. Ask the printer for a proof before a print run.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
