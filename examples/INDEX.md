# Examples index

Every built-in template ships with a complete example JSON and a rendered
PDF. Open `../gallery/overview.png` for the whole family at a glance, or
`../gallery/<name>.png` for the first page of a single example. All example
data is fictional; copy a JSON file, replace the values, and render.

| Preview | Template | Paper · pages | Use when | Data | PDF |
|---|---|---|---|---|---|
| [financial-report](../gallery/financial-report.png) | `financial-report` | A4 / Letter · 3 | Pine-green editorial annual financial report (KPI ledger, statements, segments, ratios, cash flow) | [financial-report.json](financial-report.json) | [financial-report.pdf](financial-report.pdf) |
| [report](../gallery/report.png) | `report` | A4 · 2 | Editorial management report: standfirst, metric ledger, findings, progress, next steps | [report.json](report.json) | [report.pdf](report.pdf) |
| [proposal](../gallery/proposal.png) | `proposal` | A4 · 3 | Consulting proposal: navy hero, objectives, scope, Gantt timeline, investment, signatures | [proposal.json](proposal.json) | [proposal.pdf](proposal.pdf) |
| [invoice](../gallery/invoice.png) | `invoice` | A4 / Letter · 1 | Quiet accountancy invoice: line items, ruled total, plain status, payment instructions | [invoice.json](invoice.json) | [invoice.pdf](invoice.pdf) |
| [quotation](../gallery/quotation.png) | `quotation` | A4 · 1 | Price quotation: scope table, ruled total, numbered terms, signature lines | [quotation.json](quotation.json) | [quotation.pdf](quotation.pdf) |
| [letter](../gallery/letter.png) | `letter` | A4 / Letter · 1 | Ink-only classic letterhead letter: reference/date, serif body, signature, attachment | [letter.json](letter.json) | [letter.pdf](letter.pdf) |
| [resume](../gallery/resume.png) | `resume` | A4 · 1 | Monochrome editorial CV: Georgia name, profile + experience, hairline sidebar | [resume.json](resume.json) | [resume.pdf](resume.pdf) |
| [newsletter](../gallery/newsletter.png) | `newsletter` | A4 · 2 | Editorial journal: newspaper masthead, cover story, contents rail, page-2 dispatches | [newsletter.json](newsletter.json) | [newsletter.pdf](newsletter.pdf) |
| [menu](../gallery/menu.png) | `menu` | A4 · 1 | Bistro editorial menu: serif masthead, hairline sections, italic descriptions, ink prices | [menu.json](menu.json) | [menu.pdf](menu.pdf) |
| [certificate](../gallery/certificate.png) | `certificate` | A4 landscape · 1 | Letterpress certificate: left-aligned composition, guilloche rosette, monogram seal | [certificate.json](certificate.json) | [certificate.pdf](certificate.pdf) |
| [slides](../gallery/slides.png) | `slides` | 16:9 · 6 | Narrative deck with six different layouts: cover, statement, bar chart, table, quote, priorities | [slides.json](slides.json) | [slides.pdf](slides.pdf) |
| [book](../gallery/book.png) | `book` | A5 · 4 | Book with Title Zone art cover, quiet prose chapters (epigraph, raised initial, indented paragraphs) | [book.json](book.json) | [book.pdf](book.pdf) |
| [poster](../gallery/poster.png) | `poster` | A3 · 1 | Art-led event poster: 4 layouts via `layout` field (scrim, band, window, split); example uses `band` | [poster.json](poster.json) | [poster.pdf](poster.pdf) |
| [infographic](../gallery/infographic.png) | `infographic` | A4 · 1 | Data infographic: 4 layouts via `layout` field (pulse, hero, bars, timeline); example uses `pulse` | [infographic.json](infographic.json) | [infographic.pdf](infographic.pdf) |

## Deck generator example (`pagola deck`)

The deck generator is not a 15th template — it is the `pagola deck` command
that builds any-length 16:9 PDF decks from one JSON file (18 slide layouts,
7 inline-SVG chart types, 5 diagram types, photo slides).

| Preview | Command | Paper · slides | Use when | Data | PDF |
|---|---|---|---|---|---|
| [deck](../gallery/deck.png) | `pagola deck` | 16:9 · 21 | Operating review with photo slides, column/line/donut/stacked/waterfall charts, table, flow, funnel, timeline, matrix, Gantt, quote and closing | [deck.json](deck.json) (images in [`assets/deck/`](assets/deck/SOURCES.md)) | [deck.pdf](deck.pdf) |

See [`../references/slides.md`](../references/slides.md) for the playbook,
schema, limits and QA rubric, and
[`../references/slides/sheet-1.jpg`](../references/slides/sheet-1.jpg) for
all 21 slides at a glance. The six-slide `slides` template example is in
the built-in table above.

## How examples relate to the templates

- The JSON files are complete, valid inputs for their template — the
  placeholder names in `templates/<name>.html` are the schema.
- Page counts above are for the example data; longer content can flow to
  more pages on the multi-page templates. The one-page documents are
  designed to stay on one page with normal-length content.
- Missing keys fail with a single combined list of every missing path; fix
  them all at once and re-render.
- For freeform documents, copy a template (plus `templates/assets/` if used)
  and edit the HTML/CSS; `pagola render ./path.html --data data.json`
  works with any HTML file.
