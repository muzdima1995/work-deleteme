# Renders result/*.html to PNGs in artifact/renders/ with headless Chromium (playwright).
import pathlib, sys
from playwright.sync_api import sync_playwright

BASE = pathlib.Path(__file__).resolve().parent
RES = BASE.parent / "result"
OUT = BASE / "renders"
OUT.mkdir(exist_ok=True)

targets = [
    # (file, width, height[, out_name])
    ("v1-home.html",            1440, 1000),
    ("v2-cabinet.html",         1440, 1000),
    ("v3-home-winter.html",     1440, 1000),
    ("v4-home-mobile.html",      390,  844),
    ("v5-home-responsive.html", 1440, 1000),
    ("v5-home-responsive.html", 390,  844, "v5-home-responsive-mobile"),
]

only = sys.argv[1] if len(sys.argv) > 1 else None

with sync_playwright() as p:
    browser = p.chromium.launch()
    for t in targets:
        name, w, h = t[0], t[1], t[2]
        outname = t[3] if len(t) > 3 else pathlib.PurePath(name).stem
        if only and name != only:
            continue
        src = RES / name
        if not src.exists():
            print(f"missing {name}")
            continue
        page = browser.new_page(viewport={"width": w, "height": h})
        page.goto("file:///" + src.as_posix())
        page.wait_for_timeout(600)
        out = OUT / (outname + ".png")
        page.screenshot(path=str(out), full_page=True)
        page.close()
        print(f"rendered {name} ({w}x{h}) -> {out.name}")
    browser.close()
