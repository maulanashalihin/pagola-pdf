# Document catalogue — when to use which template

14 built-in templates cover every paper class in `AGENTS.md`. Each one has
its own art direction (see `craft.md` §1) — they are starting points, not
one house style. Read the template file for the exact placeholder schema
and copy the matching `examples/<name>.json` (installed at
`~/.local/share/pagola/examples/`).

| Template | Paper | Example pages | Use for | Art direction / key anchors |
|---|---|---|---|---|
| `financial-report` | A4 / Letter | 3 | Financial reports: KPIs, income statement, segments, balance sheet, ratios, cash flow | Pine-green editorial annual report: Georgia title/figures, KPI ledger with micro sparklines, ruled quarterly chart, hairline financial tables (no tinted/filled rows except grand rules) |
| `report` | A4 | 2 | General business / project / activity reports (non-financial) | Editorial management memo: serif title + standfirst, 4-metric ledger, numbered findings with hairlines, thin ink progress rules (risk in oxblood), quiet table |
| `proposal` | A4 | 3 | Project or business proposals with scope, timeline, investment, sign-off | Consulting proposal: flat navy hero panel, Georgia title, objectives list, Gantt bars in navy tints, ruled total, signature lines |
| `invoice` | A4 / Letter | 1 | Payment demands with line items | Quiet accountancy stationery: large light "Invoice", metadata strip, line-item table, typographic total on an ink rule, plain status text, payment block (no stamp/box) |
| `quotation` | A4 | 1 | Price quotations / offers before an order | Matching stationery family: scope table, ruled estimated total, numbered terms, signature lines |
| `letter` | A4 / Letter | 1 | Formal correspondence (letters) | Classic ink letterhead: serif body, reference + date, recipient block, bold "Re:" subject, signature block, attachment line; no decorative colour |
| `resume` | A4 | 1 | CV / résumé (one page) | Monochrome editorial CV: 34pt Georgia name + italic headline, contact row, profile + experience in main column, hairline-divided education/skills/languages sidebar |
| `slides` | 16:9 (338.7×190.5mm) | 6 | Quick narrative decks with a fixed six-slide arc (no Pitch style) | Six different layouts per deck: dark cover, serif statement + metric ledger, horizontal bar chart, comparison table, full-bleed pull quote, dark closing priorities. For any-length mixed decks — image slides, 7 chart types, flowcharts/diagrams — use `pagola deck` (`references/slides.md`) |
| `book` | A5 (148×210mm) | 4 | Books / booklets with chapters | Title Zone art cover (`references/book-cover.md`); quiet book interior — calm chapter opener, epigraph, raised ink initial, indented justified prose (`references/book-interior.md`); full books use `references/interiors/01-novel-front.html` + `01-novel-body.html` |
| `certificate` | A4 landscape (297×210mm) | 1 | Certificates of completion / achievement | Letterpress editorial: left-aligned Georgia composition, guilloche rosette line art, brick-red monogram seal, signature stacks; no frame/double border |
| `menu` | A4 | 1 | Restaurant / café menu | Bistro editorial: left-aligned serif masthead, section labels in brick accent with hairlines, dish + italic description, prices in ink (no dotted leaders) |
| `newsletter` | A4 | 2 | Editorial newsletter / magazine brief | Independent journal: newspaper masthead, cover story with drop cap + quiet contents/quote rail; page 2 "Dispatches" with real briefs, read times, closing note |
| `poster` | A3 (297×420mm) | 1 | Event posters / announcements | Art-led event poster with 4 layouts via `layout` field (`scrim` / `band` / `window` / `split`): artwork, oversized uppercase title, italic serif subtitle, date/venue/CTA grid, footer (`references/poster.md`) |
| `infographic` | A4 (210×297mm) | 1 | Data infographics / explainer one-pagers | Editorial data brief with 4 layouts via `layout` field (`pulse` / `hero` / `bars` / `timeline`): title + deck, hero stat, bar band/ranking/timeline, stat ledger, source footer (`references/infographic.md`) |

## Choosing the right template

- **Financial statements** → `financial-report`. **Any other report** → `report`. Do
  not force a marketing or project report into `financial-report`'s accounting
  schema.
- **Payment request** → `invoice`. **Pre-purchase offer** → `quotation`.
  A quote becomes an invoice only after acceptance; never reuse invoice
  text for a quote. Make status and payment copy agree (an unpaid invoice
  is "Due"; a paid one says so and drops transfer instructions).
- **Letter** → `letter` (formal, serif, one page). For a memo or internal
  notice, adapt `letter` (shorter letterhead, "MEMORANDUM") or `report`.
- **One-page personal profile** → `resume`. Academic CVs with publications
  can extend `resume` or be written as freeform HTML.
- **Landscape slides** → `slides` for the quick fixed six-slide narrative;
  for a full deck of any length (image-led slides, charts, flowcharts,
  timelines, matrices, funnels, Gantt) use `pagola deck` — read
  `slides.md` and start from the sample `deck.json` schema. Never stretch an
  A4 template to 16:9. Keep varied narrative layouts; do not turn every
  slide into a headline + bullets card.
- **Event poster / announcement** → `poster` (art-led, A3; read
  `references/poster.md`). Pick `layout` (`scrim`, `band`, `window`,
  `split`) and real artwork; for a simple A4 flyer, adapt the poster
  hierarchy rather than shrinking the A3 artwork.
- **Data infographic / explainer one-pager** → `infographic` (A4, 1 page;
  read `references/infographic.md`); pick `layout` (`pulse`, `hero`,
  `bars`, `timeline`), real sourced data with a source footer. Do not use
  `poster` for charts or `infographic` as an event poster.
- **Reading material** → `book` for A5 chapters; a full book (cover +
  half-title, title page, imprint, epigraph, contents + flowing chapters)
  uses the `references/interiors/01-novel-*.html` layouts and the merge
  recipe in `references/interiors/INDEX.md`; `newsletter` for 2-page
  editorial pieces with multiple stories.
- **Formal recognition** → `certificate` (landscape); avoid frames and
  stock seals — keep the letterpress composition.
- **Food & drink lists** → `menu`; adapt the cream/ink/serif direction for
  wine lists or event programme cards.

## Template sizes & defaults

- Template paper hints are declared as `<!-- pagola:paper ... -->`;
  `pagola render` uses them when `--paper` is not passed.
- A4/Letter templates (`financial-report`, `invoice`, `letter` plus A4 `report`,
  `proposal`, `resume`, `quotation`, `menu`, `newsletter`, `infographic`) are
  designed for portrait A4; `--paper Letter` works on `financial-report`,
  `invoice`, `letter` (QA-rendered both sizes). If you pass Letter to other A4 templates,
  re-check page breaks — Letter is 18mm shorter.
- Landscape/other classes: `slides` 16:9, `book` A5, `certificate` A4
  landscape, `poster` A3. Do not force these into another size without
  re-designing the layout for the new canvas (for A3 print of an
  infographic, rescale and re-check type).

## Extending or customizing

- Copy a template to a project folder, copy `templates/assets/` beside it
  if it uses assets, edit copy/layout/CSS freely, and render with
  `pagola render ./my-template.html --data data.json -o out.pdf`.
- Change palette and typography deliberately for the client — choose one
  accent and one type pairing, keep tokens in `:root`, don't scatter raw
  hex values. Each template's tokens are its own; there is no global theme
  to preserve.
- Bespoke documents (invitations, forms, academic CVs, certificates in
  other languages) are best written as freeform HTML following the
  techniques in `references/techniques/` and the anti-slop rules in
  `references/craft.md`.
