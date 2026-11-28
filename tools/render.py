#!/usr/bin/env python3
"""Render tools/frontpage.html to entry.png (1024x1024) with headless Chromium.

Build-time tool only: the grader never runs it (main.ts copies entry.png).
Run from the repository root:  python3 tools/render.py
Also writes /tmp/news-check-300.png: the image shown at 300px wide, to check
small-size legibility.
"""

import struct
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
HTML = HERE / "frontpage.html"
OUT = ROOT / "entry.png"
CHECK_300 = Path("/tmp/news-check-300.png")
MAX_BYTES = 1_048_576


def png_size(path: Path) -> tuple[int, int]:
    with path.open("rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path} is not a PNG")
    w, h = struct.unpack(">II", head[16:24])
    return w, h


def main() -> int:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1024, "height": 1024},
                                device_scale_factor=1)
        page.goto(HTML.as_uri())
        page.wait_for_load_state("load")
        # Overflow check: nothing may spill past the 1024x1024 page.
        overflow = page.evaluate("""() => {
            const bad = [];
            if (document.documentElement.scrollWidth > 1024) bad.push('page too wide');
            if (document.documentElement.scrollHeight > 1024) bad.push('page too tall');
            document.querySelectorAll('.card').forEach((c, i) => {
                if (c.scrollHeight > c.clientHeight + 1) bad.push('card ' + i + ' text overflows');
                if (c.scrollWidth > c.clientWidth + 1) bad.push('card ' + i + ' too wide');
            });
            return bad;
        }""")
        if overflow:
            print("render.py: OVERFLOW:", overflow, file=sys.stderr)
            browser.close()
            return 1
        page.screenshot(path=str(OUT))
        # Small-size legibility view: open the PNG itself in a 360px-wide
        # viewport; the browser scales it to fit, i.e. ~300px across.
        viewer = browser.new_page(viewport={"width": 360, "height": 360},
                                  device_scale_factor=1)
        viewer.goto(OUT.as_uri())
        viewer.wait_for_load_state("load")
        viewer.wait_for_timeout(300)
        viewer.screenshot(path=str(CHECK_300))
        browser.close()

    w, h = png_size(OUT)
    n = OUT.stat().st_size
    print(f"render.py: wrote {OUT} ({n} bytes, {w}x{h})")
    print(f"render.py: wrote {CHECK_300} (300px legibility view)")
    problems = []
    if n > MAX_BYTES:
        problems.append(f"{n} bytes exceeds {MAX_BYTES}")
    if w > 1024 or h > 1024:
        problems.append(f"{w}x{h} exceeds 1024x1024")
    if problems:
        print("render.py: gate would refuse it:", "; ".join(problems), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
