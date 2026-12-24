# Builds result/*.html from artifact/tpl/*.html.
# Templates reference local assets (no CDN, no inline bootstrap):
#   assets/bootstrap/bootstrap.min.css
#   assets/bootstrap/bootstrap.bundle.min.js
#   assets/material-symbols.css  ->  assets/fonts/material-symbols-outlined.woff2
# This script copies those local assets next to the output html.
# v3 (winter) is derived from v1 by swapping bg1 -> bg2.
import pathlib, shutil

BASE = pathlib.Path(__file__).resolve().parent
TPL = BASE / "tpl"
OUT = BASE.parent / "result"

def build(src: pathlib.Path, dst: pathlib.Path, extra_repl=()):
    html = src.read_text(encoding="utf-8")
    for old, new in extra_repl:
        html = html.replace(old, new)
    dst.write_text(html, encoding="utf-8")
    print(f"built {dst.name}: {dst.stat().st_size/1024:.0f} KB")

OUT.mkdir(exist_ok=True)
names = sorted(p.name for p in TPL.glob("*.html") if p.name != "v3-home-winter.html")
for name in names:
    if name == "v1-home.html":
        # winter edition derived from v1 (a3 screenshot)
        build(TPL / "v1-home.html", OUT / "v3-home-winter.html",
              (("url('bg1.jpeg')", "url('bg2.jpeg')"),
               ("<title>Державна митна служба України — Ефективна митниця",
                "<title>Державна митна служба України — Зима в митниці")))
    build(TPL / name, OUT / name)

# keep result folder self-contained: copy local assets next to the html
assets = OUT / "assets"
bs = assets / "bootstrap"
bs.mkdir(parents=True, exist_ok=True)
for f in ("bootstrap.min.css", "bootstrap.bundle.min.js"):
    shutil.copy2(BASE / "bootstrap" / f, bs / f)
ms = BASE / "material-symbols"
shutil.copy2(ms / "material-symbols.css", assets / "material-symbols.css")
fonts = assets / "fonts"
fonts.mkdir(exist_ok=True)
shutil.copy2(ms / "material-symbols-outlined.woff2", fonts / "material-symbols-outlined.woff2")

# keep result folder self-contained: copy needed backgrounds next to the html
shutil.copy2(BASE.parent / "bg1.jpeg", OUT / "bg1.jpeg")
shutil.copy2(BASE.parent / "bg2.jpeg", OUT / "bg2.jpeg")
print("done")
