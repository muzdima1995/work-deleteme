# Державна митна служба України — design versions

Static HTML pages built from the reference screenshots (`a1`–`a4` in the repo root),
plus a responsive all-in-one version (`v5`). Each page is a small HTML file that
**links local files only** (no CDN, no external requests): Bootstrap 4.6.2 from
`assets/bootstrap/`, the Material Symbols Outlined icon font from `assets/fonts/`,
a small custom theme in a `<style>` block, plus the local `bg1.jpeg` / `bg2.jpeg`
building photos. Everything lives inside this folder.

Layout: `v1`–`v5` HTML files, `bg1.jpeg`, `bg2.jpeg`, and `assets/`:
`assets/bootstrap/` (bootstrap.min.css, bootstrap.bundle.min.js),
`assets/material-symbols.css` + `assets/fonts/material-symbols-outlined.woff2`.

| File | Based on | Layout | Background |
|---|---|---|---|
| `v1-home.html` | `a1` | Desktop landing: dark navy hero, key services cards, "Митниця у цифрах" stats | `bg1.jpeg` (building, night) |
| `v2-cabinet.html` | `a2` | Light "Єдине вікно" cabinet: official top bar, quick services grid, login panel (КЕП/ЕЦП, Дія.Підпис, BankID НБУ) | grid pattern (CSS) |
| `v3-home-winter.html` | `a3` | Winter/seasonal edition of the v1 landing | `bg2.jpeg` (building, snow + Santa) |
| `v4-home-mobile.html` | `a4` | Mobile landing: hamburger menu (Bootstrap collapse), stacked service rows, 2×2 stats grid | `bg2.jpeg` |
| `v5-home-responsive.html` | v1 + v4 | One page, both breakpoints: `≥lg` = v1 desktop (inline nav, 4-up cards, stacked stats sidebar); `<lg` = v4 mobile (hamburger collapse, 1-col cards, 2×2 stats). The dark radial hero text-shadow is kept at every width, incl. very small screens. Layout is Bootstrap grid/collapse | `bg1.jpeg` |

Notes:
- Interactivity is limited to Bootstrap 4 JS: language dropdowns and the mobile
  navbar collapse. Everything else is plain HTML + CSS.
- Fonts are system only (Georgia for serif headings, Arial for body) — the only
  web font is the local Material Symbols Outlined icon font.
- Icons are **Material Symbols Outlined** (ligatures):
  `<i class="material-symbols-outlined">icon_name</i>`, sized per context via
  `font-size` in the page CSS.
