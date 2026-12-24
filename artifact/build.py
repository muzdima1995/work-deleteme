# Builds result/*.html from artifact/tpl/*.html, injecting Bootstrap 4 CSS/JS inline.
# v3 (winter) is derived from v1 by swapping bg1 -> bg2.
import pathlib, shutil, sys

BASE = pathlib.Path(__file__).resolve().parent
TPL = BASE / "tpl"
OUT = BASE.parent / "result"
BS_CSS = (BASE / "bootstrap" / "bootstrap.min.css").read_text(encoding="utf-8")
BS_JS = (BASE / "bootstrap" / "bootstrap.bundle.min.js").read_text(encoding="utf-8")

# safety: ensure no tag-terminating sequences break the html
assert "</style" not in BS_CSS.lower()
if "</script" in BS_JS.lower():
    BS_JS = BS_JS.replace("</script", "<\\/script")

def build(src: pathlib.Path, dst: pathlib.Path, extra_repl=()):
    html = src.read_text(encoding="utf-8")
    html = html.replace("/*__BOOTSTRAP_CSS__*/", BS_CSS)
    html = html.replace("/*__BOOTSTRAP_JS__*/", BS_JS)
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

# keep result folder self-contained: copy needed backgrounds next to the html
shutil.copy2(BASE.parent / "bg1.jpeg", OUT / "bg1.jpeg")
shutil.copy2(BASE.parent / "bg2.jpeg", OUT / "bg2.jpeg")
print("done")
