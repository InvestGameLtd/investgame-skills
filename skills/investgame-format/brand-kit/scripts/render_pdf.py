#!/usr/bin/env python3
"""Render an InvestGame HTML deck to PDF at the exact slide canvas.

The templates set `@page { size: <W>px <H>px; margin: 0 }` and a print
stylesheet, so the renderer just needs to honour CSS page size. Two backends are
tried in order: Playwright (best fidelity, `preferCSSPageSize`), then headless
Chrome/Chromium (`--print-to-pdf`).

Usage:
    python render_pdf.py input.html [output.pdf]

Notes:
- Charts drawn with Chart.js need a moment to paint; a short wait is built in.
- Chart.js is read from `assets/vendor/`, so charts draw without a network.
- If neither backend is installed: `pip install playwright && playwright install
  chromium`, or install Google Chrome / Chromium.
"""

import re
import shutil
import subprocess
import sys
from contextlib import contextmanager
from pathlib import Path

VENDOR = Path(__file__).resolve().parent.parent / "assets" / "vendor"
CHART_SCRIPTS = re.compile(
    r"https://cdn\.jsdelivr\.net/npm/[^\"']+/dist/(chart\.umd|chartjs-plugin-datalabels)(?:\.min)?\.js"
)


@contextmanager
def with_local_charts(html: Path):
    """A copy beside the page, so its relative paths work, with Chart.js read from the kit."""
    text = html.read_text(encoding="utf-8")
    copy = html.with_name(f".{html.stem}.render.html")
    try:
        copy.write_text(CHART_SCRIPTS.sub(lambda m: (VENDOR / f"{m[1]}.min.js").as_uri(), text), encoding="utf-8")
    except OSError:  # a read-only folder: the page itself, with its charts from the network
        yield html
        return
    try:
        yield copy
    finally:
        copy.unlink()


def render_with_playwright(html: Path, pdf: Path) -> bool:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return False
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch()
        except Exception as exc:  # Playwright installed without its browser
            print(f"Playwright could not launch ({exc}); trying system Chrome.", file=sys.stderr)
            return False
        page = browser.new_page()
        page.goto(html.resolve().as_uri())
        page.emulate_media(media="print")
        page.wait_for_timeout(900)  # let Chart.js finish painting
        page.pdf(path=str(pdf), prefer_css_page_size=True, print_background=True)
        browser.close()
    return True


def render_with_chrome(html: Path, pdf: Path) -> bool:
    candidates = [
        "google-chrome",
        "google-chrome-stable",
        "chromium",
        "chromium-browser",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
    ]
    chrome = next((c for c in candidates if shutil.which(c) or Path(c).exists()), None)
    if not chrome:
        return False
    subprocess.run(
        [
            chrome,
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf}",
            "--virtual-time-budget=2000",
            html.resolve().as_uri(),
        ],
        check=True,
    )
    return True


def main():
    if len(sys.argv) < 2:
        print("Usage: python render_pdf.py input.html [output.pdf]")
        sys.exit(1)
    html = Path(sys.argv[1])
    pdf = Path(sys.argv[2]) if len(sys.argv) > 2 else html.with_suffix(".pdf")
    with with_local_charts(html) as page:
        rendered = render_with_playwright(page, pdf) or render_with_chrome(page, pdf)
    if rendered:
        print(f"Rendered {pdf}")
        return
    print(
        "No renderer found. Install Playwright (pip install playwright && "
        "playwright install chromium) or Google Chrome / Chromium."
    )
    sys.exit(1)


if __name__ == "__main__":
    main()
