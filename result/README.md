# Державна митна служба України — design versions

Static HTML pages built from the reference screenshots (`a1`–`a4` in the repo root).
Each version is a **single self-contained HTML file**: Bootstrap 4.6.2 CSS and
`bootstrap.bundle.min.js` are injected inline, plus a small custom theme in a
`<style>` block. No other libraries, no external requests — only the local
`bg1.jpeg` / `bg2.jpeg` building photos.

| File | Based on | Layout | Background |
|---|---|---|---|
| `v1-home.html` | `a1` | Desktop landing: dark navy hero, key services cards, "Митниця у цифрах" stats | `bg1.jpeg` (building, night) |
| `v2-cabinet.html` | `a2` | Light "Єдине вікно" cabinet: official top bar, quick services grid, login panel (КЕП/ЕЦП, Дія.Підпис, BankID НБУ) | grid pattern (CSS) |
| `v3-home-winter.html` | `a3` | Winter/seasonal edition of the v1 landing | `bg2.jpeg` (building, snow + Santa) |
| `v4-home-mobile.html` | `a4` | Mobile landing: hamburger menu (Bootstrap collapse), stacked service rows, 2×2 stats grid | `bg2.jpeg` |

Notes:
- Interactivity is limited to Bootstrap 4 JS: language dropdowns and the mobile
  navbar collapse. Everything else is plain HTML + CSS.
- Fonts are system only (Georgia for serif headings, Arial for body) — no web fonts.
- Icons are inline SVGs.
