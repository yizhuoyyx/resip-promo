# -*- coding: utf-8 -*-
"""Render infographic HTML files to PNG using a system browser (Edge/Chrome)."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

SRC = Path(r"D:\NewPortfolio\CodeTest\resip-promo\src-html")
OUT = Path(r"D:\NewPortfolio\CodeTest\resip-promo\images")

TARGETS = [
    ("ip-quality.html", "ip-quality.png"),
    ("clash-flow.html", "clash-flow.png"),
    ("pricing.html", "pricing.png"),
]


def main() -> int:
    with sync_playwright() as p:
        browser = None
        for channel in ("chrome", "msedge"):
            try:
                browser = p.chromium.launch(channel=channel)
                print(f"launched browser channel: {channel}")
                break
            except Exception as e:
                print(f"channel {channel} unavailable: {e}")
        if browser is None:
            print("no system browser found", file=sys.stderr)
            return 1

        page = browser.new_page(viewport={"width": 1200, "height": 300}, device_scale_factor=2)
        for html_name, png_name in TARGETS:
            url = (SRC / html_name).as_uri()
            page.goto(url)
            page.wait_for_timeout(600)
            page.screenshot(path=str(OUT / png_name), full_page=True)
            print(f"rendered {png_name}")
        browser.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
