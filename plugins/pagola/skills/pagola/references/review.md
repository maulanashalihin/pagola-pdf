# Look-and-fix review (PDF edition)

You cannot judge a document you have not seen. After every render, turn the
PDF pages into images and look at them properly before reporting done.

## How to look

1. Render the PDF with the CLI:
   ```bash
   pagola render <template> --data <data.json> -o out.pdf
   ```
2. Rasterise every page to PNG in a scratch folder using whatever is on the
   machine — in order of preference:
   ```bash
   scripts/preview.sh out.pdf /tmp/preview 110        # helper in this skill
   # or: pdftoppm -png -r 110 out.pdf /tmp/preview/page
   # or: mutool draw -r 110 -o /tmp/preview/page-%d.png out.pdf
   # or: python3 -c "import fitz; d=fitz.open('out.pdf'); [p.get_pixmap(dpi=110).save(f'/tmp/preview/p{i+1}.png') for i,p in enumerate(d)]"
   ```
3. Open the PNGs and inspect **every page** (for a deck, all slides). Also
   view page 1 reduced to a thumbnail: it must survive the three-second
   shelf test without looking like a stock template.
4. Cross-check text and structure:
   ```bash
   pdftotext out.pdf - | grep -n "{{\|}}"      # no placeholders
   pdftotext -f 1 -l 1 out.pdf -              # exact title/subtitle/copy
   ```
   Check page count, section order, references/dates/statuses, and that
   numbers and totals add up.

If no rasteriser is available in the environment, say so plainly and do not
claim a visual check.

## Fix immediately (blocking)

Any of these fails the delivery, whatever else is good:

- Text clipped, overflowing margins, overlapping another element, or a
  page that spills to 2 (invoice, quotation, letter, résumé, certificate,
  menu) or breaks the expected rhythm (financial-report 3, proposal 3, report 2,
  newsletter 2, slides 6, book 4).
- Blank page, near-empty page, or a page holding only a footer.
- **Template / AI-slop tells:** a house-style kit applied across templates
  (same red kicker, square mark, masthead rule everywhere); every slide
  using the same layout; decorative gradients/arcs/outline watermark,
  double frames, rotated stamp, meaningless coloured bars/squares; card
  grids or tinted callout boxes used by default; kicker spam; dotted-leader
  red-price menu; fake badges/awards/testimonials.
- **Contradictory or fake-looking data:** PAID stamp beside payment
  instructions, "page 2" references on page 2 itself, totals that do not
  add up, placeholder names repeated across unrelated documents, invented
  copy the user did not give (taglines, reviews, awards, ISBNs).
- Table row, callout, quote, signature block, or stamp split across pages.
- Section heading stranded at a page bottom with its content on the next.
- Unreadable contrast: muted grey on tint, dark text on ink panel, body
  copy in the accent colour.
- Wrong paper size or orientation (`certificate` landscape, `slides` 16:9,
  `poster` A3, `infographic` A4, `book` A5) or wrong folios.
- Missing or fabricated data/source on an infographic; data labels that do
  not match the bar geometry.
- Content order wrong, or a requested section missing.

## Score 1–10 on each

Judge as a creative director who sees hundreds of professional documents a
year — honestly, against the genre's own standard.

1. **First glance (three-second test).** One unmistakable focal point on
   page 1; you know what the document is and where to look. Not a flat wall
   of equal-weight text and not a recognisable stock template.
2. **Genre fit.** The document behaves like its class: a letter is quiet,
   an invoice authoritative, a certificate ceremonial, a poster loud, an
   infographic factual, a report disciplined. No costume-party mismatches.
3. **Hierarchy.** Clear scale difference between display, section, body,
   and real metadata; no competing accents; headings carry structure
   without needing a coloured bar under each one.
4. **Typography.** Deliberate pairing; confident display size/tracking;
   calm body measure and leading; nothing below 7pt; clean wraps; no
   orphan words in titles or headings.
5. **Composition & space.** Margins respected; aligned edges; deliberate
   vertical rhythm; no half-empty pages without intent; no cramped cards;
   nothing decorative that fails the deletion test.
6. **Data display.** Tables aligned and legible with clear subtotal/grand
   hierarchy; charts with labels and a real reason to exist; KPI rows that
   scan in one pass; arithmetic correct.
7. **Colour & contrast.** A chosen palette (not a house default) with at
   most one accent; accent used with purpose; semantic status colours;
   readable on both light and dark fields.
8. **Print craft & pagination.** Correct page count; no split rows, no
   stranded headings, no blank pages; footers minimal; signatures and
   quotes intact; A4 and Letter both clean where supported.
9. **Craft & anti-slop.** Every element earns its place; no template
   furniture; each slide/page varies with its role; details aligned
   (baseline, rules, tracking); brand marks/rules not repeated by reflex.
10. **Copy & data quality.** Exact copy; specific, realistic content;
    statuses, dates, references and totals agree; English labels unless
    the user asked otherwise; fictional examples marked as such when
    delivered as examples.

**Aim for an average of 8 or more with no score under 7.** Page 1 carries
the most weight: a 6 on first glance cannot be rescued by neat tables.

## Fix loop (one round, not endless)

1. Fix every **blocking** problem above.
2. Pick the **two weakest** scores and write one concrete change for each
   (values, not adjectives).
   - "Hero title 29pt → 34pt, remove the kicker and one supporting line."
   - "Replace the four KPI cards with a rule-topped ledger row."
   - "Slide 2–4 all share one layout → rebuild as statement/chart/table."
   - "Slide deck is at 3 slides but narrative has 6 beats → implement all
     six layouts (cover, statement, chart, compare, quote, close)."
   - "Invoice has PAID stamp and payment instructions → status `Due`,
     remove stamp; paid variant rewrites the payment block."
3. Make those changes, re-render, rasterise and look once more. Do a second
   round only if a blocking issue remains. Then deliver.
4. If something cannot be fixed (missing content, no rasteriser), say so
   plainly in the delivery message.

## Common high-impact fixes

| Symptom | Fix |
|---|---|
| Looks like a template / AI slop | Remove decorative marks, kickers, bars, badges, gradients; change palette/type direction; introduce one signature gesture unique to the document |
| Slides look identical | Give each slide a different role/layout: cover, statement, chart, table, quote, next steps |
| Feels flat / generic | Enlarge page-1 focal (title or key figure) 20–30%; remove an element; sharpen the hierarchy |
| Looks busy / cluttered | Remove decoration; reduce to 2 neutrals + 1 accent; replace boxes with hairlines and space |
| Page 1 ends too high | Add a data-driven anchor (ledger row, standfirst, chart) — never stretch margins |
| Page spills over | Reduce vertical padding and chart/display sizes first; never shrink body below 9pt |
| Table looks amateur | Numbers right-aligned; headers small tracked muted on an ink rule; hairline rows; bold subtotal + ruled grand total |
| Data hard to scan | Add value labels and a single highlighted series; use a text status beside colour; remove gridline noise |
| Sidebar/columns uneven | Flex row with explicit widths + padding (no `gap`); let rules/space define the column, not a heavy fill |
| Cover/poster looks empty | Enlarge display type or artwork; use deliberate whitespace (a band/date block); distribute with flex column and bottom footer |
| Infographic chart looks decorative | Remove it; rank categories with real values or make one number the hero; keep a source footer |
| Contradictory numbers/status | Fix the data before styling: recompute totals, status labels, dates and cross-references |
