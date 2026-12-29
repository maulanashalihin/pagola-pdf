# Technique library

Tested, copy-ready recipes for the blood-browser engine (pinned 0.1.12).
Each recipe below has been rendered and visually verified in the built-in
templates; code lives in the named template if you want the full context.

## How to choose a signature

Pick **one signature idea per document** — the thing the reader remembers
— plus 1–3 quiet supporting devices. Never stack every technique on one
page, and never apply the same signature combination to every document.
The built-in directions (see `../craft.md` §1 and `../document-types.md`)
show the current range; older decorative recipes remain in the library as
options, not defaults.

| Document | Signature | Supporting |
|---|---|---|
| financial-report | Georgia annual-report title + pine KPI ledger | Ruled quarterly chart, hairline tables, ledger grand rules |
| report | Serif title + editorial standfirst | Metric ledger, numbered findings, thin ink progress rules |
| proposal | Flat navy hero panel | Objectives list, navy Gantt, ruled total, signatures |
| invoice / quotation | Typographic "Invoice"/"Quotation" + ruled total | Metadata strip, line-item table, payment/terms blocks |
| letter | Classic ink letterhead | Reference/date row, serif body, signature block |
| resume | 34pt Georgia name + italic headline | Two-column hairline layout, hanging bullets |
| slides | Six narrative layouts (cover, statement, chart, compare, quote, close) | Serif display + Helvetica data, flat ink/oxblood/paper |
| pagola deck | Varied role-per-slide deck with photo slides, SVG charts and diagrams (`slides.md`) | Serif display + Helvetica data, paper/ink + one accent |
| book | Title Zone art cover + quiet prose interior | Epigraph, raised initial, indented justified prose, running heads |
| certificate | Left-aligned letterpress + guilloche + monogram seal | Hairline rules, signature stacks |
| menu | Bistro serif masthead + hairline section rules | Italic descriptions, ink prices, quiet footer |
| newsletter | Newspaper masthead + cover story + quiet rail | Drop cap, page-2 dispatches, read-time metadata |
| poster | Full-bleed artwork + solid ink band (4 layouts) | Oversized title, date/venue/CTA grid, footer |
| infographic | Hero stat + proportional bar band | Deck, 3-stat ledger, source footer |

## Recipe index

| Technique | File | Use when |
|---|---|---|
| Page setup, runners, footers and page numbers | layout.md | Every multi-page or paged document |
| Masthead with mark and rule | layout.md | Reports, proposals, invoices, quotations |
| Two-column flex body with sidebar | layout.md | Résumés, newsletters, letters with side notes |
| Section breaks and keep rules | layout.md | Multi-page documents (avoid stranded headings/rows) |
| Numbered lists without `<ol>` markers | layout.md | Objectives, terms, findings, story lists |
| Signature blocks and sign-off lines | layout.md | Letters, quotations, proposals, certificates |
| Menu rows (plain or dotted-leader) | layout.md | Menus, price lists, indexes |
| Full-bleed frame and fixed-height sheets | layout.md | Certificate, poster, slides, menu |
| Drop cap and pull-quote | layout.md | Books, newsletters, editorial pages |
| Sticky footer via flex column | layout.md | Posters, certificates, closing bands |
| Timeline / Gantt bars | data-viz.md | Project plans, roadmaps |
| KPI ledger with micro sparklines | data-viz.md | Financial reports, dashboards |
| Vertical and horizontal bar charts | data-viz.md | Quarterly revenue / segment comparisons |
| Progress rules with status text | data-viz.md | Program / workstream progress |
| Accounting tables and ruled totals | data-viz.md | Financial statements, invoices, quotations |
| Circular status stamp (optional/legacy) | data-viz.md | Use only if the document really calls for a stamp |
| Hairline-and-field certificate (current) | certificate.html | Certificates — see the rendered template |
| Guilloche SVG line art + monogram seal | certificate.html | Certificates, letterpress marks |
| Proportional bar band | infographic.html | Data infographics, editorial graphics |
| Book cover playbook: 6 reference layouts, art shelf, rubric | [../book-cover.md](../book-cover.md) | Any book cover |
| Book interior playbook + novel front/body templates | [../book-interior.md](../book-interior.md) | Any book interior |
| Poster playbook: 4 art-led A3 layouts + shared media shelf | [../poster.md](../poster.md) | Any event poster |
| Infographic playbook: 4 data-led A4 layouts + data rules | [../infographic.md](../infographic.md) | Any data infographic |
| Slide-deck playbook + 18 layouts, 7 chart types, 5 diagrams, media workflow | [../slides.md](../slides.md) | Any presentation deck (PDF 16:9) — use `pagola deck` |

## Rules that apply to every recipe

- Never use flex `gap`; put `margin-right`/`margin-left` on children.
- No CSS grid, no JavaScript, no external fonts/images.
- Use `:root` tokens rather than raw hex values inside the page CSS.
- Keep page-specific CSS at the top of the file and the markup below it.
- A recipe is a tool, not a mandate: if it does not serve the content,
  leave it out. After adding a technique, render and look at the page
  (see `../review.md`).
