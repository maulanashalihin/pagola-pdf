# Craft rules: what makes a Pagola document look designed

A good document looks like it was made **for its job**, not poured into a
template. Each built-in template has its own art direction — paper, type
and accent chosen for the genre — and a bespoke request should get its own
direction too. There is no house kit: an invoice from one company, a
letter from another, a conference poster and a book should not look like
siblings from the same slide library.

Use the built-in templates as worked examples of range, not as a system to
copy uniformly: their tokens are starting points, not a global palette.

## 0. Anti-slop rules (blocking)

These patterns are what make AI-designed documents obvious. Never ship them:

- **One house style on every document** — same accent red, same square
  mark, same masthead rule, same kicker on every template.
- **The formulaic slide** — every slide the same `kicker + headline +
  lead + 3 bullets + giant stat` card. A deck needs different layouts for
  different jobs (cover, statement, chart, table, quote, next steps).
- **Decorative kitsch** — burgundy gradients, concentric arc clip-art,
  giant outline year watermarks, double-frame certificates with diamond
  ornaments, rotated circular stamps, corner squares, dotted-leader menus
  with red prices, drop shadows, emoji/badges.
- **Fake components** — KPI cards as a default grid; tinted callout boxes
  with coloured left borders; candy progress bars; tags as coloured pills;
  numbered red circles; a callout bar under every heading.
- **Kicker spam** — an uppercase tracked label above every heading when it
  adds no information. Keep labels for real metadata (dates, status,
  categories) and drop the rest.
- **Decoration without a job** — coloured squares/marks in headers, rules
  under every title, side bars, ornaments. If it disappeared, nothing would
  be lost.
- **Generic copy** — "Elevate your business", "Unlock growth", fake
  testimonials, invented awards/ISBNs, or the same fictional universe and
  people across every template in a project.
- **Data that contradicts itself** — a PAID stamp beside "please transfer
  before due date", "Page 2" links on page 2, totals that do not add up.
  Numbers, dates, statuses and references must agree.
- **Same layout on every page** — real decks and magazines vary rhythm and
  structure; every page must not be the same card repeated.

## 1. Choose an art direction

Before styling, write one line: *audience → job → mood* and pick a palette,
type pairing and one signature gesture.

- **Palette:** at most two neutrals (paper + ink) and **one** accent. The
  accent is a scalpel: a single figure, a rule, a status word, a seal.
  Warm paper, cool paper, white, tinted sand and ink grounds are all valid
  — choose what the document's world looks like, not what the last
  template used.
- **Type:** pick one pairing for the whole document. System fonts only:
  `Georgia` (and italic/bold) for editorial/serif voices; `Helvetica Neue` /
  `Arial` for data, labels, tables. Three families is a costume party.
- **Signature:** one memorable move per document — e.g. `book`'s full-bleed
  painting cover, `poster`'s full-bleed artwork + oversized title,
  `infographic`'s hero stat + proportional bar band,
  `certificate`'s left-aligned letterpress composition + guilloche,
  `slides`' varied narrative layouts, `financial-report`'s pine-green editorial
  annual report, `invoice`'s typographic total rule. Do not stack five
  signatures into one page.
- **Built-in directions (for reference, not a law):**

| Template | Direction | Type | Palette |
|---|---|---|---|
| `financial-report` | Pine-green editorial annual report | Georgia figures + Helvetica | ink, warm paper, pine green |
| `report` | Editorial management memo | Georgia + Helvetica | ink, oxblood risk only |
| `proposal` | Consulting proposal, flat navy hero | Georgia + Helvetica | ink, navy, warm paper |
| `invoice` / `quotation` | Quiet accountancy stationery | Helvetica | ink, hairline grey, oxblood accent |
| `letter` | Classic corporate letterhead | Georgia + Helvetica | ink only |
| `resume` | Monochrome editorial CV | Georgia + Helvetica | ink, warm grey |
| `slides` | Editorial annual-results deck, 6 layouts | Georgia + Helvetica | ink, paper, sand, oxblood |
| `book` | Art-led cover + quiet book interior | Georgia + Helvetica | cover art + ink; interior ink |
| `certificate` | Letterpress certificate, guilloche + monogram | Georgia + Helvetica | warm paper, ink, brick red seal |
| `menu` | Bistro editorial menu | Georgia + Helvetica | cream, ink, brick accent |
| `newsletter` | Independent journal / newspaper | Georgia + Helvetica | newsprint, ink, river teal |
| `poster` | Art-led event poster (4 layouts via `layout`) | Helvetica + Georgia | ink, cream, rose, signal red (+ art) |
| `infographic` | Editorial data brief (4 layouts via `layout`) | Helvetica + Georgia | paper, ink, signal red |

## 2. Colour with intent

- Body text is never the accent colour. Accent carries short labels,
  one figure, a status, or a small mark — usually ≤10–15% of the page.
- Semantic colours only: risk/overdue in the accent or oxblood; positive
  deltas in pine or plain ink; never colour numbers randomly.
- Text on dark panels must be light (cream/white), secondary text slightly
  muted — verify contrast by eye at full size.
- No gradients unless the art is the point (cover/poster artwork). Flat colour
  fields read as more confident and print reliably.
- Tints are optional; use them for a table subtotal break or a quiet band
  only when the structure needs it — never as a default callout box.

## 3. Type with a clear scale

| Role | Sans | Serif | Notes |
|---|---|---|---|
| Display / hero | 28–52pt | 30–62pt | Tight tracking (−0.3 to −1.2px) at large sizes; line-height 0.95–1.1 |
| Page title | 24–38pt | 26–38pt | One per page; don't outline every heading |
| Section heading | 10–14pt | 12–17pt | Bold; a hairline rule or label carries structure |
| Body | 9–10.5pt | 9.8–11.5pt | Sans line-height 1.45–1.55; serif 1.5–1.65 |
| Labels / meta | 6.5–8pt | — | UPPERCASE tracked labels only for real metadata (dates, status, axes, folios); never below 7pt |

Rules:
- Never track body text. Justify only prose (books, newsletters) with
  `hyphens: auto`; reports, letters, tables and slides are ragged-right.
- At most 4 visible sizes per page; hierarchy comes from scale, weight and
  space — not colour or bars.
- Drop caps, pull quotes and numbered markers are editorial devices: use
  one, where it belongs, not on every page.
- Bullets: a small muted mark or hanging indent; no coloured dashes/squares
  as decoration. No bullet lists where a table or chart is clearer.

## 4. Layout, space, and rules

- Margins: A4/Letter 15–18mm; A5 books mirrored 17mm outer / 19mm inner,
  17mm top / 19mm bottom; certificates/posters/slides/infographics with
  their own grid.
- **Hairlines organise; boxes are the exception.** Use 1px rules, alignment
  and whitespace for structure. Reserve fills/borders for tables, small
  metadata tags, or a deliberate full-bleed art panel.
- No card grids by default: metrics can be a ledger row on a rule, a
  sidebar can be a hairline-divided column, a callout can be a serif
  standfirst. Reach for a card only when the content is truly modular.
- Avoid repeating the same composition on every page/slide. Vary density
  and layout by role (statement, data, comparison, quote, closing).
- Vertical rhythm: section margin 5–8mm, heading→content 2–4mm. Don't leave
  a page half-empty without intent; don't cramp a page to fit — edit
  content or reduce one density first.
- Two columns use flex with explicit width/padding — never rely on flex
  `gap` (unsupported; see `engine-limits.md`).
- Footers: one quiet line (page number and/or doc ref). Letters, invoices,
  certificates and one-page docs carry no "Page 1 of 1" footer.

## 5. Tables and numbers

- Text left, numbers right; no centred number columns unless short status
  codes. Tabular alignment by consistent decimal/comma data.
- Headers: small tracked uppercase muted on a 1px ink rule — not a filled
  band unless the genre needs one.
- Row rules 1px hairline (or light alternating none). Subtotals bold;
  grand total set off by a stronger top rule or weight — not a black box
  by default.
- Parentheses for negatives; muted for prior-year columns; colour only for
  explicit deltas/status. Never colour every number.
- Keep rows `break-inside: avoid`. Max 5–6 columns on A4; put detail on a
  second line.
- Check the arithmetic: subtotals, tax and total must add up.

## 6. Charts and data displays

- A chart is the argument, not decoration. If numbers are few, a table or
  typographic statement is often sharper than a chart.
- Horizontal bars: track light neutral, fill ink/accent (reserve the accent
  for the highlighted series or risk), label left, value/share right.
- Vertical bars: one baseline rule, value labels above, category labels
  below; vary shade only with meaning (last/peak/current).
- Progress: thin 1.5–2mm track, fill ink; risk in oxblood with a text
  status — never rely on colour alone.
- KPI rows: ledger of label + figure + note on shared rules; no floating
  cards with drop shadows or tinted boxes.
- Gantt: thin bars on a light track, explicit offsets/widths, scale labels
  and period column; weekday headings small.
- Sparklines are optional micro-detail (thin bars or a simple line), not a
  card's centrepiece.
- Slides carry real charts/tables; no hero-stat + bullet formula.
  `pagola deck` computes column/bar/line/area/donut/stacked/waterfall
  geometry from raw numbers and draws inline SVG — never hand-draw chart
  geometry or fake a chart with bullets.

## 7. Genre expectations

| Document | Paper | First-impression anchor | Tone |
|---|---|---|---|
| `financial-report` | A4 / Letter, 3 pp | Georgia annual-report title, pine KPI ledger, quarterly chart | Disciplined, audited |
| `report` | A4, 2 pp | Masthead, serif title, standfirst, metric ledger, findings | Clear, factual |
| `proposal` | A4, 3 pp | Flat navy hero panel, objectives, scope/timeline, investment | Persuasive, structured |
| `invoice` | A4 / Letter, 1 p | Large "Invoice", metadata strip, table, ruled total | Precise, quiet |
| `quotation` | A4, 1 p | Matching stationery, scope lines, ruled total, terms/signatures | Formal offer |
| `letter` | A4 / Letter, 1 p | Ink letterhead, recipient, subject, serif body, signature | Quiet, formal |
| `resume` | A4, 1 p | 34pt Georgia name, italic headline, contact row, two-column hairline | Personal, confident |
| `slides` | 16:9, 6 slides | Six different layouts: dark cover, statement, chart, table, quote, next steps | Narrative, varied |
| `pagola deck` | 16:9, any length | Cover/statement/KPI + photo slides + charts + flowcharts/diagrams (see `slides.md`) | Narrative, varied |
| `book` | A5 | Title Zone art cover; quiet prose interior (`book-interior.md`) | Literary, calm |
| `certificate` | A4 landscape, 1 p | Left-aligned letterpress title, 52pt Georgia recipient, guilloche + red monogram seal | Ceremonial, modern |
| `menu` | A4, 1 p | Bistro masthead, hairline section rules, names + italic descriptions, ink prices | Appetising, editorial |
| `newsletter` | A4, 2 pp | Newspaper masthead + cover story + quiet contents rail; page 2 dispatches | Journalistic, dense |
| `poster` | A3, 1 p | Full-bleed artwork + solid ink band/scrim + oversized title | Loud, graphic |
| `infographic` | A4, 1 p | Hero stat + proportional bar band + source footer | Editorial, factual |

Do not make a letter look like a pitch deck or an invoice look like a
certificate. Restraint in a letter is a feature.

## 8. First impression & print craft

- **Three-second test:** rasterise page 1, shrink to thumbnail. Can you
  name the focal point instantly? Is it free of clip-art, random marks
  and decoration? If it reads as a house template, redesign before moving.
- One focal point per page; page 1 is strongest.
- `break-inside: avoid` on table rows, callouts, quote/signature blocks,
  progress rows. `break-after: avoid` on headings.
- Use `break-before: page` only for deliberate section openers; never leave
  a blank or near-empty page (a page must end naturally or be designed).
- Verify page counts after any CSS change: 1-page docs (invoice,
  quotation, letter, résumé, certificate, menu) stay 1; `report` 2,
  `newsletter` 2, `financial-report` 3, `proposal` 3, `slides` 6, `book` 4.
- A4/Letter templates must render clean on both sizes; never stretch a
  template to a paper class it was not designed for.
- No placeholder text, lorem ipsum or unanswered `{{tokens}}`. Keep
  fictional example disclaimers only where the example itself is delivered.
- When copying a template into a project, it is fine to change palette,
  type scale and layout — keep the content hierarchy semantic and the
  render verified.

## 9. Assets

- `templates/assets/book-cover.webp` — bundled Title Zone illustration for
  the `book` cover (replace with the book's own art).
- `templates/assets/poster-art.webp` — bundled sample artwork for the
  `poster` template (replace with the event's own art; `posters/assets/`
  holds one fresh Pexels photo per reference layout).
- `templates/assets/cover-art.svg`, `seal.svg`, `ornament.svg` — legacy
  decorative assets; optional only, not part of the current default
  directions.
- Relative `src`/`url()` resolve against the template file. When copying a
  template elsewhere, copy the asset files beside it.
- No stock photos or external URLs by default. For book covers and event
  posters, use the shared art shelf and licensing workflow in `media.md`.
  Infographics use real sourced data (optional supporting art from
  `media.md`); never invent numbers.
