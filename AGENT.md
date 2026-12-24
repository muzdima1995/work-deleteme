# AGENT.md

Working notes for agents (and humans) continuing this project.

## Task

Build static design pages for the **Державна митна служба України** (State Customs
Service of Ukraine) website, matching the reference screenshots `a1`–`a4` in the repo
root. Requirements:

- HTML only — each page is a small HTML file that only **links local files**:
  no CDN, no external requests, no inline framework code. The only binaries are
  the local building photos `bg1.jpeg` / `bg2.jpeg`.
- **Bootstrap 4** is the only framework; it is kept as **local files** and included
  via `<link>`/`<script src>` (`assets/bootstrap/bootstrap.min.css`,
  `assets/bootstrap/bootstrap.bundle.min.js`). No other libraries, no web fonts
  (except the Material Symbols icon font, also local).
- **Icons are Material Symbols Outlined**, not inline SVG: a local copy of the
  variable woff2 + a small base CSS live in `result/assets/` (`material-symbols.css`
  → `fonts/material-symbols-outlined.woff2`). Usage: `<i class="material-symbols-outlined">name</i>`
  (ligature names). Note: not every legacy Material Icon name exists in the current
  font build (e.g. `highway` is missing — `road` is used instead); a browser render
  is the reliable way to verify a ligature.
- Custom theme CSS is **injected into the HTML** (`<style>` blocks), not external stylesheets.
- Different layout versions are welcome (they map to the different screenshots).
- Results go to `result/`. Scratch/build files go to `artifact/`.
- A **local git repo** tracks the work.
- Quality check: render each HTML to PNG (headless Chromium) and visually compare
  against the reference screenshots.

Reference screenshots (repo root):

| File | Design |
|---|---|
| `a1.jpeg` | Desktop landing: dark navy hero over the customs-house building (bg1), 4 service cards, "Митниця у цифрах" stats column |
| `a2.jpeg` | Light "Єдине вікно" cabinet: official top bar, dark header with gold rule, quick-services 2×2 grid, right-side login panel |
| `a3.jpeg` | Same as a1 but the winter building photo (bg2, snow + Santa sleigh) |
| `a4.jpeg` | Mobile view of the a1/a3 landing (hamburger menu, stacked rows, 2×2 stats) |

## Current progress

**Done:**

- [x] Local git repo initialized (2 commits: tooling, then the result pages).
- [x] Bootstrap 4.6.2 (`bootstrap.min.css`, `bootstrap.bundle.min.js`) downloaded to
      `artifact/bootstrap/` and **copied to `result/assets/bootstrap/`** by `build.py`;
      templates link it with `<link>`/`<script src>` (no inline injection).
- [x] Icons switched from hand-rolled inline SVG to **Material Symbols Outlined**:
      local `artifact/material-symbols/` (woff2 + base css, source: Google Fonts),
      copied to `result/assets/` by `build.py`; all CSS `... svg{...}` sizing rules
      converted to `.material-symbols-outlined{font-size:...}`.
- [x] 4 reference versions built and visually verified against a1–a4:
      - `result/v1-home.html` — a1, uses **bg1**
      - `result/v2-cabinet.html` — a2, CSS grid-pattern hero, no photo
      - `result/v3-home-winter.html` — a3, uses **bg2** (derived from the v1 template
        by `build.py` swapping the background + title)
      - `result/v4-home-mobile.html` — a4, uses **bg2**
- [x] `result/v5-home-responsive.html` — combined desktop + mobile page: one file,
      Bootstrap layout — desktop gets the v1 look (inline nav, 4-up service cards,
      stacked stats sidebar); below `lg` it switches to the v4 behaviour (hamburger
      collapse menu, single-column cards, 2×2 stats boxes). The hero keeps the dark
      radial text-shadow at every width (including very small screens). Rendered at
      1440 / 768 / 390 for verification.
- [x] `result/bg1.jpeg`, `result/bg2.jpeg` copied in so the result folder is
      self-contained (together with `result/assets/`).
- [x] `result/README.md` with a version overview.

Icon mapping used (Material Symbols ligature names):
brand badge `account_balance`; language chevron `expand_more`; search `search`;
CTA/links `arrow_forward`; v1/v4 service cards `fact_check`, `inventory_2`,
`assessment`, `verified_user`; v2 quick services `find_in_page`, `calculate`,
`import_contacts`, `road` (a.k.a. border status); v2 auth panel `lock`, `draw` (КЕП),
`check_circle` (Дія.Підпис), `account_balance` (BankID НБУ), `call`, `mail`.

**Known tweaks / ideas if continuing:**

- v1/v3 hero overlay is a radial gradient dark on the left (text side) fading right.
  If the building should read brighter on the right, tune the stops in `.hero::after`.
- v2 hero grid pattern density: `background-size:52px 52px` in `.cab-hero`.
- Language dropdowns are decorative (UK → UA/RU/EN items) — no i18n wiring needed for
  a static design mock.
- All links are `#` placeholders; a content pass would wire real URLs.

## Directories

```
work/
├── a1..a4.jpeg        Reference design screenshots (source of truth)
├── bg1.jpeg           Customs-house building, night — used by v1
├── bg2.jpeg           Same building, winter (snow + Santa) — used by v3, v4
├── AGENT.md           This file
├── .gitignore         Ignores artifact/renders/ (generated PNGs)
├── artifact/          Build/scratch area (not user-facing output)
│   ├── tpl/           HTML templates (final form: link local assets, use the
│   │                  Material Symbols `<i>` icons; no build-time injection left)
│   │   ├── v1-home.html
│   │   ├── v2-cabinet.html
│   │   ├── v4-home-mobile.html     (v3 is derived from v1 by build.py — no tpl)
│   │   └── v5-home-responsive.html (desktop+mobile combined, own template)
│   ├── bootstrap/     Downloaded Bootstrap 4.6.2 css/js (copy source)
│   ├── material-symbols/  Downloaded Material Symbols Outlined woff2 + base css
│   │                  (copy source for result/assets/)
│   ├── build.py       tpl/*.html → result/*.html (+ v3 variant) and copies
│   │                  local assets to result/assets/ (bootstrap + material-symbols)
│   ├── render.py      result/*.html → renders/*.png via playwright chromium
│   │                   (viewports: 1440×1000 desktop, 390×844 mobile;
│   │                   v5 is rendered at both, second one named *-mobile.png)
│   └── renders/       Generated verification PNGs (git-ignored)
└── result/            Deliverable: v1–v5 html + bg1/bg2 + assets/ + README.md
                        (assets/bootstrap/*, assets/material-symbols.css,
                         assets/fonts/material-symbols-outlined.woff2)
```

## Rebuilding from scratch

```bash
python artifact/build.py            # regenerate all result/*.html from templates
python artifact/render.py           # re-render all 4 pages to artifact/renders/
python artifact/render.py v1-home.html   # single page only
```

Then open the PNGs in `artifact/renders/` and compare with `a1`–`a4`.

## Gotchas

- **Git ownership:** the repo lives under user `muzdima`; the agent process runs as
  `pi-sandbox`. If git reports "dubious ownership", run
  `git config --global --add safe.directory C:/Users/muzdima/source/repos/work`
  (already set for the sandbox user).
- Repo-local identity `muzdima <muzdima@local>` is set for commits (no global identity
  exists for the sandbox user).
- Windows git prints harmless `LF will be replaced by CRLF` warnings on commit.
- Playwright chromium is installed under the sandbox user's profile
  (`C:\Users\pi-sandbox\AppData\Local\ms-playwright`); `python -m playwright install
  chromium` if it goes missing.
- **Don't reference CDNs from `result/`** — everything must stay local. The
  Material Symbols font ships as a local woff2 under `result/assets/fonts/`; new
  icon names should be checked in a browser render (some legacy names are absent
  from the current font build).
