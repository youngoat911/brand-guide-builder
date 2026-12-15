#!/usr/bin/env python3
"""Render brand HTML files to PNG and PDF, and check them for overflow.

Order of attempts:
  1. Playwright (pip install playwright && playwright install chromium)
  2. A local Chrome, Chromium or Edge in headless mode
  3. Neither found: print manual export steps and exit 3

Page size comes from the HTML file itself:
  <meta name="render-size" content="1080x1440">   PNG viewport in CSS pixels
  @page { size: ... }                              PDF page size (CSS)
Override the PNG size with --width and --height.

Overflow check: templates in this skill set data-overflow="N" on <html>
after load (N = elements whose text spills out of their box). render.py
reads it and reports any file with N > 0. Exit 4 if overflow is found.

Examples:
    python render.py out/social-portrait.html
    python render.py out/*.html --out out/renders --pdf
    python render.py out/business-card.html --png --scale 4
    python render.py out/brand-guide.html --pdf --browser /path/to/chrome

Exit status: 0 ok, 2 bad input, 3 no renderer found, 4 overflow found.
Playwright is optional; everything else is standard library. Python 3.9+.
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SIZE_META = re.compile(r'<meta\s+name="render-size"\s+content="(\d+)x(\d+)"', re.I)
OVERFLOW_ATTR = re.compile(r'<html[^>]*\sdata-overflow="(\d+)"', re.I)

# Generic install locations only; set CHROME_PATH or --browser for anything else.
BROWSER_NAMES = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
                 "microsoft-edge", "microsoft-edge-stable", "msedge", "chrome"]
BROWSER_PATHS = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]

MANUAL_STEPS = """No renderer found. Export by hand:
  1. Open the HTML file in Chrome, Edge or any Chromium browser.
  2. PDF: press Ctrl/Cmd+P, choose "Save as PDF", set Margins to "None",
     tick "Background graphics", and keep the page size from the file.
  3. PNG: open DevTools (F12), toggle the device toolbar, set the size from
     the file's render-size meta tag, then use the menu > "Capture screenshot".
  4. Check that no text is cut off or runs past its box.
Or install Playwright:  pip install playwright && playwright install chromium"""


def find_browser(explicit: str | None) -> str | None:
    for cand in [explicit, os.environ.get("CHROME_PATH")]:
        if cand and Path(cand).exists():
            return cand
    for name in BROWSER_NAMES:
        found = shutil.which(name)
        if found:
            return found
    for path in BROWSER_PATHS:
        if Path(path).exists():
            return path
    return None


def page_size(html: Path, width: int | None, height: int | None) -> tuple[int, int]:
    text = html.read_text(encoding="utf-8", errors="replace")
    m = SIZE_META.search(text)
    w, h = (int(m.group(1)), int(m.group(2))) if m else (1240, 1754)
    return width or w, height or h


def render_playwright(files, out, do_png, do_pdf, scale, width, height) -> dict[Path, int]:
    from playwright.sync_api import sync_playwright  # optional dependency

    overflow: dict[Path, int] = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for f in files:
            w, h = page_size(f, width, height)
            page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=scale)
            page.goto(f.resolve().as_uri(), wait_until="networkidle")
            page.evaluate("document.fonts.ready")
            overflow[f] = int(page.evaluate("document.documentElement.dataset.overflow || '0'"))
            if do_png:
                page.screenshot(path=str(out / (f.stem + ".png")), full_page=False)
            if do_pdf:
                page.pdf(path=str(out / (f.stem + ".pdf")), print_background=True, prefer_css_page_size=True)
            page.close()
        browser.close()
    return overflow


def render_chrome(browser, files, out, do_png, do_pdf, scale, width, height) -> dict[Path, int]:
    overflow: dict[Path, int] = {}
    with tempfile.TemporaryDirectory() as profile:
        base = [browser, "--headless=new", "--disable-gpu", "--no-first-run", "--hide-scrollbars",
                "--no-default-browser-check", f"--user-data-dir={profile}",
                "--run-all-compositor-stages-before-draw", "--virtual-time-budget=4000"]
        for f in files:
            uri = f.resolve().as_uri()
            w, h = page_size(f, width, height)
            dom = subprocess.run(base + [f"--window-size={w},{h}", "--dump-dom", uri],
                                 capture_output=True, text=True, timeout=120)
            m = OVERFLOW_ATTR.search(dom.stdout or "")
            overflow[f] = int(m.group(1)) if m else 0
            if do_png:
                subprocess.run(base + [f"--window-size={w},{h}", f"--force-device-scale-factor={scale}",
                                       f"--screenshot={(out / (f.stem + '.png')).resolve()}", uri],
                               capture_output=True, timeout=120, check=False)
            if do_pdf:
                subprocess.run(base + ["--no-pdf-header-footer", "--print-to-pdf-no-header",
                                       f"--print-to-pdf={(out / (f.stem + '.pdf')).resolve()}", uri],
                               capture_output=True, timeout=180, check=False)
    return overflow


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Render HTML to PNG and/or PDF with Playwright or headless Chrome/Edge, "
                                            "and report text overflow.")
    p.add_argument("html", nargs="+", help="HTML files to render")
    p.add_argument("--out", help="output folder (default: next to each HTML file)")
    p.add_argument("--png", action="store_true", help="PNG only")
    p.add_argument("--pdf", action="store_true", help="PDF only")
    p.add_argument("--scale", type=float, default=1.0, help="device scale factor for PNG (default 1; use 2-4 for print previews)")
    p.add_argument("--width", type=int, help="override PNG width in CSS px")
    p.add_argument("--height", type=int, help="override PNG height in CSS px")
    p.add_argument("--browser", help="path to a Chrome, Chromium or Edge executable")
    p.add_argument("--engine", choices=["auto", "playwright", "chrome"], default="auto")
    args = p.parse_args(argv)

    files = [Path(h) for h in args.html]
    missing = [str(f) for f in files if not f.is_file()]
    if missing:
        print("error: not found: " + ", ".join(missing), file=sys.stderr)
        return 2
    do_png = args.png or not args.pdf
    do_pdf = args.pdf or not args.png

    groups: dict[Path, list[Path]] = {}
    for f in files:
        out = Path(args.out) if args.out else f.parent
        out.mkdir(parents=True, exist_ok=True)
        groups.setdefault(out, []).append(f)

    overflow: dict[Path, int] = {}
    engine_used = None
    if args.engine in ("auto", "playwright"):
        try:
            for out, fs in groups.items():
                overflow.update(render_playwright(fs, out, do_png, do_pdf, args.scale, args.width, args.height))
            engine_used = "playwright"
        except ImportError:
            if args.engine == "playwright":
                print("error: Playwright is not installed (pip install playwright && playwright install chromium)",
                      file=sys.stderr)
                return 3
        except Exception as exc:  # browser binaries missing, etc.
            print(f"Playwright failed ({exc}); trying Chrome/Edge.", file=sys.stderr)
    if engine_used is None:
        browser = find_browser(args.browser)
        if not browser:
            print(MANUAL_STEPS)
            return 3
        for out, fs in groups.items():
            overflow.update(render_chrome(browser, fs, out, do_png, do_pdf, args.scale, args.width, args.height))
        engine_used = Path(browser).name

    status = 0
    for out, fs in groups.items():
        for f in fs:
            made = [str(out / (f.stem + ext)) for ext, on in ((".png", do_png), (".pdf", do_pdf))
                    if on and (out / (f.stem + ext)).exists()]
            note = f"  OVERFLOW: {overflow.get(f, 0)} element(s) spill out" if overflow.get(f, 0) else "  no overflow"
            print(f"{f.name}: {', '.join(made) or 'nothing written'}{note}")
            if overflow.get(f, 0):
                status = 4
    print(f"engine: {engine_used}")
    return status


if __name__ == "__main__":
    sys.exit(main())
