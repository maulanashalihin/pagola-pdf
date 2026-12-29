# Pagola brand assets

**Pagola** is a coined word from *page*. The identity keeps the old rule —
**ink carries the page, red is the accent** — with a page-folded letter: the
"o" of the wordmark is a press-red disc with a folded paper corner. One shape
reads as the letter **o**, a **page**, and a **fold**. The product is
**Pagola**; "PDF" is a descriptor only (tagline, repo `pagola-pdf`, domains
`pagola.dev` + `pagolapdf.com`), never part of the wordmark.

## Files

| File | Use |
|---|---|
| `logo.svg` / `logo.png` | Primary lockup on light backgrounds — ink wordmark, press-red disc, ink fold |
| `logo-dark.svg` / `logo-dark.png` | Lockup for ink/dark backgrounds — cream wordmark, press-red disc, cream fold |
| `mark.svg` / `mark-dark.svg` (+ png) | Standalone folded "o" mark — favicons, avatars, stamps (120×120) |
| `wordmark.svg` / `wordmark-dark.svg` (+ png) | Single-colour wordmark with the plain Inter "o" — embossing, one-colour print, formal uses |
| `icon.svg` / `icon.png` | Ink rounded-square tile with the mark — GitHub org avatar / app icon (512×512) |
| `banner.html` / `banner.png` | 1280×640 GitHub social preview / release banner — flat ink ground with six current gallery pages |
| `readme-light.png` / `readme-dark.png` | 1600×460 README hero banner for light and dark GitHub themes — collages current gallery pages |
| `library.png` | 1920×1080 README library poster: all 14 current gallery pages + brand card (drawn with Pillow by `scripts/draw_library.py`) |
| `OFL-Inter.txt` | License for the Inter typeface used to draw the wordmark outlines and banner text |

SVG is the master; PNGs are generated from the SVGs at 2–1800 px wide with
`scripts/export_brand_pngs.py`. The banner is rendered from `banner.html` with
the product itself (`pagola render brand/banner.html -o /tmp/banner.pdf` →
96 dpi PNG at 1280×640). The README hero banners are drawn from code with
[Bediz](https://github.com/code-a-man/bediz) by `scripts/draw_readme_banner.mjs`,
and the README library poster by `scripts/draw_library.py` — all three read
the **current** `gallery/*.png` first pages, so rerun them after a gallery
rebuild:

```bash
npm install --no-save @code-a-man/bediz   # Node 18+
node scripts/draw_readme_banner.mjs       # rewrites brand/readme-{light,dark}.png
python3 scripts/draw_library.py           # rewrites brand/library.png
pagola render brand/banner.html -o /tmp/banner.pdf && \
  pdftoppm -png -r 96 -singlefile /tmp/banner.pdf brand/banner  # rewrites brand/banner.png
```

The script downloads the Inter variable font once into the OS temp dir
(override with `INTER_FONT_PATH`). The README selects the right banner with
`<picture>` and `prefers-color-scheme`:

```html
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="brand/readme-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="brand/readme-light.png">
    <img src="brand/readme-light.png" alt="pagola — HTML templates + JSON data, rendered to print-ready PDFs" width="100%">
  </picture>
</p>
```

## Colours

| Role | Hex |
|---|---|
| Ink | `#1b1215` |
| Press red | `#c8102e` |
| Paper / cream | `#fbf6ee` |
| Deep burgundy (secondary accents only) | `#7a0c1f` |
| Rose (accent on dark, optional) | `#ff5c74` |

The logo itself is a strict two-tone mark on each ground: ink + press red on
light, cream + press red on dark. Do not recolour the disc or fold
independently.

## Construction

- Wordmark: **Inter ExtraBold** — wght 800, opsz 32, tracking −0.044em
  (same recipe as the old wordmark); outlines are baked into the SVGs so the
  logo renders identically everywhere; no font is required to display it.
  Inter is SIL OFL 1.1 — see `OFL-Inter.txt`.
- The "o" is replaced by the folded disc: circle of the original "o" height
  (centre on the glyph's bbox centre), with the north-east cap between −80°
  and −10° (SVG y-down angles) cut away; the fold is the triangle from the
  two cut ends to the reflected arc midpoint. Light fold = ink; dark fold =
  cream.
- `wordmark.svg` is the exception: it keeps the normal Inter "o" so the name
  can be set in one colour without losing the letter.

## Usage rules

- Keep clear space around the lockup or mark equal to at least **half the
  height of the folded "o"**. Never crowd the mark against text or an edge.
- Minimum sizes: horizontal lockup **120 px / 30 mm** wide on screen/print;
  mark **16 px / 5 mm**. Below 24 px the mark reads as the red disc (the fold
  is a sub-pixel detail). Use `mark.svg` alone below that.
- Do not recolour the disc or the fold independently, stretch the lockup, add
  shadows or outlines, or set the wordmark in another typeface. On dark
  backgrounds always use the `-dark` variants. In the README always ship the
  `<picture>` block with both `readme-light.png` and `readme-dark.png` so the
  banner stays legible in both GitHub themes — never rely on the light lockup
  alone on a transparent background.
- Keep "PDF" out of the wordmark. Pagola is the brand; PDF is a descriptor.
- Pair the logo with `gallery/overview.png` (or the brand promos:
  `banner.png`, `readme-*.png`, `library.png`) when showing the product;
  always refresh those from the current gallery after a template redesign.
