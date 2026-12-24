# Renders result/*.html to PNGs in artifact/renders/ with headless Chromium (playwright).
import pathlib, sys
from playwright.sync_api import sync_playwright

BASE = pathlib.Path(__file__).resolve().parent
RES = BASE.parent / "result"
OUT = BASE / "renders"
OUT.mkdir(exist_ok=True)

targets = {
    "v1-home.html":      dict(width=1440, height=1000),
    "v2-cabinet.html":   dict(width=1440, height=1000),
    "v3-home-winter.html": dict(width=1440, height=1000),
    "v4-home-mobile.html": dict(width=390, height=844),
}

only = sys.argv[1] if len(sys.argv) > 1 else None

with sync_playwright() as p:
    browser = p.chromium.launch()
    for name, opt in targets.items():
        if only and name != only:
            continue
        src = RES / name
        if not src.exists():
            print(f"missing {name}")
            continue
        page = browser.new_page(viewport={"width": opt["width"], "height": opt["height"]})
        page.goto("file:///" + src.as_posix())
        page.wait_for_timeout(600)
        out = OUT / (pathlib.Path(name).stem + ".png")
        page.screenshot(path=str(out), full_page=True)
        page.close()
        print(f"rendered {name} -> {out.name}")
    browser.close()
