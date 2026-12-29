# Engine notes & limits (blood-browser 0.1.12)

Pagola renders templates with `blood-browser pdf` (pinned 0.1.12; 0.1.1
produces pixel-identical output on the built-in templates). It is a CSS
subset engine, not Chromium. These capabilities were verified by rendering
test files; respect them or a template will silently degrade.

## Verified working

- `@page` margins and margin boxes (`@bottom-center`, `@bottom-left`,
  `@bottom-right`) with `counter(page)`, `counter(pages)`, literal strings,
  font-family, font-size, color, letter-spacing.
- `@page { size: A4 | A5 | 297mm 210mm }` and `<!-- pagola:paper ... -->`
  hints (CLI `--paper` overrides the hint; template `@page` margins win over
  the CLI default `--margin`).
- Flexbox rows and columns with `flex: 1`, fixed widths, margins, `flex:none`,
  `margin-top: auto` (used for poster footer), `align-items`, `justify-content`.
- Block layout, floats, tables (`border-collapse: collapse`, thead/tbody,
  cell padding, borders), `display: inline-block`, `position: absolute`
  relative to a positioned ancestor, `overflow: hidden` on fixed-height covers.
- `break-before: page`, `break-inside: avoid`, `break-after: avoid` on
  blocks, table rows, and repeated cards.
- CSS custom properties (`:root { --x: ... }` and `var(--x)`) in template
  styles; note margin-box declarations use literal colours, not `var()`.
- `linear-gradient(...)`, `border-radius`, `transform: rotate(...)`,
  `opacity`, `box-shadow`, simple `outline`/double borders.
- `repeating-linear-gradient(...)` for chart gridlines.
- `::before` / `::after` with `content`, `position: absolute` and inline
  decoration; `::first-letter` drop caps; `::first-line` not relied on.
- `text-align: justify` with `hyphens: auto`; `letter-spacing`,
  `text-transform`, `white-space: nowrap`, `word-break` not relied on.
- Inline SVG (`<svg>`, circles, paths, stroke-dasharray, transforms) and
  `<img src="assets/...svg">` relative to the template file.
- `-webkit-text-stroke` (outline poster watermark) and `color: transparent`.
- Standard font stacks: Helvetica Neue/Arial (sans), Georgia (serif).

## Do NOT rely on (verified broken or risky)

- **Flex `gap`** — ignored in both 0.1.1 and 0.1.12; children collapse
  together. Always use `margin-right` / `margin-left` on children instead.
- **CSS Grid** — unreliable; use flex rows/columns and tables.
- **JavaScript / chart libraries** — no JS execution; all charts must be
  static CSS bars or inline SVG. No `requestAnimationFrame`, no D3.
- **`counter()` outside margin boxes** — `content: counter(page)` on a normal
  element does not increment; use margin boxes for page numbers.
- **`counter-reset: page`** — ignored (`@page :first` cannot restart page
  numbering at 0). Do not promise page-1 numbering without a cover page
  trick unless verified; the built-in `book` suppresses footer content on
  page 1 via `@page :first { @bottom-* { content: none } }`.
- **External resources** — no web fonts, remote images, Google Fonts, or
  CDN scripts. Only system fonts and local relative assets.
- **`@font-face` with local files** — untested path; the built-in templates
  stick to system stacks.
- **CSS `columns` (multi-column text flow)** — avoid; use flex columns.
- Advanced selectors like `:not()`, complex `nth-child(An+B)` chains, or
  `:has()` — keep selectors simple (`:first-child`, `:last-child`,
  `nth-child(2)`, classes).
- **`min-height: 100%` stretching flex children** — set explicit heights in
  mm or allow content height; full-bleed pages use fixed heights.

## Rendering pipeline facts

- `pagola render` writes the substituted HTML to a temporary
  `*.rendered.html` file **beside the template** so relative `assets/...`
  paths resolve, then calls:
  `blood-browser pdf --paper <size> --print-background --margin <...> -o out.pdf file://...`
- `--print-background` is always passed; background colours, gradients, and
  dark panels are part of the output.
- Missing data keys fail the render before the engine runs and list every
  missing path at once (`missing data for placeholder: ...`).
- HTML escaping is always on: values are text, never markup. To show `<`,
  `&`, or quotes simply include them in JSON.
- Data formatting (currency separators, decimals, dates) is the JSON's
  responsibility; templates print values verbatim.
- Engine version is baked into the output message; `pagola doctor`
  checks engine presence plus a smoke PDF render.
- Re-run a visual check after changing engine versions; the pinned 0.1.12
  matches 0.1.1 pixel-for-pixel on all 14 built-in templates' examples.

## Template syntax refresher

- `{{path.to.value}}` — HTML-escaped substitution; missing keys error.
- `{{#each list}}...{{/each}}` — loops; loops may nest (e.g. `slides` →
  `bullets`, `sections` → `items`, `resume.experience` → `achievements`).
  Inside a loop, names resolve on the innermost item first, then outer
  items, then the root; `{{@index}}` is the 1-based index of the innermost
  loop; `{{.}}` is the scalar item itself.
- Empty arrays are valid (render nothing) but the key must exist.
- No conditionals (`{{#if}}`), no partials, no expressions. For optional
  visual states, provide explicit CSS-class fields in the data
  (`bar_class`, `row_class`, `note_class`, `tag_class`).

## Full-bleed cover pages

A single render cannot bleed to the paper edge: `@page` margins apply
to every page, and the engine ignores named pages (`page: cover`),
`@page :first { margin: 0 }`, and negative margins (all verified
against the pinned engine), and `counter(page)` only works inside
margin boxes — so a global `margin: 0` would kill page numbers too.

The built-in `book` template therefore uses `@page { margin: 0 0 3mm 0 }`
— a 3mm bottom strip is the minimum that keeps the margin-box footer
(page numbers) rendering unclipped (1-2mm strips clip the glyphs;
`margin: 0` everywhere bleeds perfectly but the margin boxes collapse
and page numbers disappear; forcing the cover past the bottom margin
clips and spawns a blank page — all verified). Chapter margins are
recreated with padding (17mm/16mm/15mm/19mm + the 3mm page margin =
the original 17/16/18/19mm). Its cover bleeds on the top, left, and
right edges in a single render. For a physical-print 0mm bleed use
the two-render merge below.

For a true edge-to-edge cover, render it separately and merge:

1. Cover template: a one-page HTML whose `@page { size: A5; margin: 0 }`
   and whose cover section is exactly `148mm x 210mm` (the full page),
   with the same `{{book.*}}` placeholders if you like.
2. Render body and cover separately:
   `pagola render cover.html --data data.json -o cover.pdf` and
   `pagola render book.html --data data.json -o body.pdf` (the body
   template without its cover section).
3. Merge in order: `pdfunite cover.pdf body.pdf out.pdf`
   (poppler's `pdfunite`, or PyMuPDF `insert_pdf`).
