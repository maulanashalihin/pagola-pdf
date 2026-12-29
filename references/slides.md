# Slides: the deck playbook

Pagola makes 16:9 PDF decks two ways:

- **`slides`** built-in template — a quick, fixed **six-slide narrative deck**
  from one JSON file (cover, statement, bar chart, table, quote, priorities).
  Use it for a short executive narrative where that sequence fits.
- **`pagola deck`** generator — a full custom deck of **any length** from one
  JSON file: 18 slide layouts, image-led slides, data charts, diagrams and
  flowcharts. `pagola deck` computes chart geometry, draws inline SVG and
  emits one self-contained HTML file before rendering through the same pinned
  `blood-browser` engine. Output is **PDF only** — there is no PPTX export
  and no animation.

Look at [`slides/sheet-1.jpg`](slides/sheet-1.jpg) first: it is the rendered
21-slide sample deck (`examples/deck.json`). Pick slide roles by eye from
that sheet, then read the JSON in `examples/deck.json` (or
`~/.local/share/pagola/examples/deck.json` after setup) as the working
schema.

```bash
pagola deck examples/deck.json -o deck.pdf
pagola deck deck.json -o deck.pdf --keep-html deck.html   # inspect generated HTML
pagola deck deck.json -o deck.pdf --engine /path/to/blood-browser
```

`pagola deck` writes a temporary `.pagola.deck.rendered.html` beside the
deck JSON (so relative image paths resolve) and removes it after rendering.
It validates required fields, row/cell counts, chart series lengths and
layout item ranges before the engine runs; errors exit with code 2 and name
the slide number.

## Workflow

### 1. Brief and thesis

Settle in one pass — do not interrogate the user:

- **Thesis:** one sentence the audience should remember after the last
  slide. Write it as the deck's working title; the cover and statement
  slides should say it.
- **Audience & length:** typical business decks run 8–14 slides; a showcase
  or training deck may run longer. Choose one job per slide.
- **Data:** exact numbers and their source. Use the user's data first. For
  public data prefer primary sources and record dataset, year and URL.
  **Never invent, guess or silently round numbers.** If figures are
  illustrative, say so on the slide or in the delivery note.
- **Images:** whether the deck should carry photos at all. Data-led decks
  often need none or 2–3; image-led decks need a coherent set (see step 4).

### 2. Outline: give every slide a different job

A deck is a sequence of **roles**, not the same card repeated. A reliable
rhythm:

1. **Cover** — thesis as a title, one strong image or flat ink field.
2. **Statement** — headline + lead + 2–4 proof-point metrics.
3. **KPI** — 2–5 numbers with labels and context notes.
4. **Image split** — people, place or product photo beside one argument.
5. **Compare** — before/after or option A/B with a verdict line.
6. **Chart × 1–3** — each chart answers one question; vary chart type by
   the question (see "Charts" below).
7. **Table** — only when exact figures matter more than shape.
8. **Section** — a dark divider before the second half (optional).
9. **Flow / Timeline / Funnel** — processes, history, conversion.
10. **Matrix / Gantt** — priorities and plan.
11. **Image grid / Image full** — visual breathing room.
12. **Quote** — a human voice, one sentence.
13. **Closing** — three priorities and contact/meta line.

Delete any slide that repeats another slide's job. Titles are **takeaway
sentences**, not category labels: "Tonnage rose in every quarter" beats
"Volume". Keep leads to one or two sentences.

### 3. Get real data right

- Chart geometry is computed by `pagola deck` from raw numeric values; never
  hand-convert to pixels or percentages.
- Keep units and periods explicit: put them in `lead` and/or `unit`, and
  name the dataset in `source`. A chart without a source line is not done.
- Check that numbers agree across slides (KPI strip vs chart vs table) and
  that derived numbers add up (totals, shares, bridges). If a table shows a
  total, sum the rows yourself before rendering.
- Illustrative example data is fictional by definition; label it as such.
- Do not mix different scales in one multi-series chart (there are no dual
  axes). Two series on one chart must share the same unit and be comparable.

### 4. Source images

Follow [`media.md`](media.md), especially "Slide imagery (16:9 decks)".
In short: user's own image → generate → free stock (Pexels, Unsplash,
Pixabay, Openverse) → public-domain/illustration. Search with
`blood-browser`, download full size into an `assets/` folder beside the
deck JSON, record source + licence in a `SOURCES.md` and in the delivery
note. Never use watermarked previews, brand logos, celebrities or a
recognisable person as a fake company officer. Use real photos for the
company story, not placeholder boxes.

- Paths in JSON are **relative to the deck JSON file** (e.g.
  `"image": "assets/hero.jpg"`). Keep `assets/` beside the JSON.
- Use `focus` to steer the cover crop, e.g. `"focus": "center 45%"` or
  `"focus": "center 30%"`; `background-size: cover` is always used.
- Target at least **2000 px on the long side** (2400×1350 ideal) for 16:9
  PDF; verify the file size and that the subject is not cropped awkwardly.
- Image slides accept an optional `credit`/`note` line. Photo credits are
  good practice even when the licence does not require attribution.

### 5. Write the deck JSON and render

Minimal shape:

```json
{
  "meta": { "title": "Deck title", "footer": "Company · Document" },
  "theme": { "accent": "#d3261c" },
  "slides": [
    { "type": "cover", "title": "…", "subtitle": "…", "image": "assets/hero.jpg" },
    { "type": "chart", "chart_type": "column", "title": "…", "categories": ["Q1"], "series": [{ "name": "…", "values": [42] }], "source": "…" }
  ]
}
```

`theme` is optional. Defaults: `ink #17130f`, `paper #f4efe5`,
`accent #d3261c`, `muted #6b6057`, `faint #9a9086`, `sand #e8e0d0`. Keep
two neutrals + one accent; series colours cycle **ink → accent → muted →
faint → sand**, so a second series is always the accent.

Render, then rasterise every page with `scripts/preview.sh` (or PyMuPDF at
110–120 dpi) and **look at every slide** — thumbnail scale is not enough.
Re-render `/tmp` previews after fixes and check again.

### 6. Look-and-fix QA

**Blocking (fail whatever else is good):**

- invented, unsourced or contradictory numbers; totals/shares that do not
  add up; charts whose bar/line geometry contradicts the labels;
- missing chart source line or units; dual-scale series mixed on one axis;
- clipped or overlapping text, overflowing columns, broken crops, missing
  images, wrong page count (must equal `slides.length`);
- placeholders (`{{…}}`, `TBD`), lorem ipsum, fake logos/watermarks;
- tables with wrong cell counts, flow >5 steps, matrix ≠ 4 quadrants,
  gantt `start`+`span` outside the columns;
- more than one accent colour competing, or accent used as body text.

**Score 1–10 each — aim for average 8+, no score under 7:**

1. **First glance.** The cover and slide 1 of each section land in three
   seconds; one clear focal point per slide.
2. **Narrative flow.** Slides form an argument; each has a different job;
   no repeated card grid or kicker/headline/bullet formula.
3. **Data honesty.** Right chart for the question, zero baseline for
   bars/columns/area, proportional slices, units/periods/sources present.
4. **Hierarchy & typography.** Titles read as takeaways; clear scale steps;
   body ≥ 9 pt on slides; no walls of text.
5. **Chart craft.** Direct labels, clean gridlines, one highlighted series
   or bar, enough headroom; legends only where needed.
6. **Image craft.** Real, sharp, licence-checked photos; subject visible in
   the crop; text readable over a scrim; consistent visual language.
7. **Colour & contrast.** Paper + ink + one accent; readable dark slides;
   labels and credit lines legible over photos.
8. **Composition & space.** Deliberate margins and whitespace; no accidental
   holes or crowded blocks; footer and page numbers aligned.
9. **Copy & sources.** Exact numbers, plain English, no filler, credits and
   data sources named.
10. **Thumbnail & print.** At ~160 px wide each slide still reads as a
    distinct, confident page; text does not drop below ~7 pt effective.

**Common high-impact fixes:**

| Problem | Fix |
|---|---|
| Every slide is text + bullets | Replace 3–4 text slides with image-split, chart, flow, matrix or image-full — one job per slide |
| Wall of text | Cut the lead to one sentence; move detail to `note` or drop it |
| Chart feels amateur | Switch chart type (ranking → `bar`, parts of whole → `donut`, trend → `line`, bridge → `waterfall`); add source + unit; label directly |
| Bars/lines misleading | Start at zero; one series in accent only; do not truncate axes or mix scales |
| Images look pasted | Use full-bleed or half-page split with `focus` tuned; add scrim on cover/image-full; keep a coherent set |
| Deck feels flat | Add dark section/quote rhythm, an image slide, or vary density; enlarge the title and remove decoration |
| Overflow after copy edits | Shorten copy or lower lead length before shrinking type; titles > 2–3 lines get cut |
| Slide count grew | Merge or delete slides that repeat a job; renumber happens automatically |

### 7. Deliver

Report the PDF path, slide count, slide types used, any illustrative data
notice, and image/data sources (site + photo id/URL or dataset name, year).
If figures are placeholder, say so explicitly.

## Slide types

Field names below are exact. `label` is an optional small tracked label;
`title` is a sentence-style takeaway; `lead` is optional 1–2 line context.
`note` / `source` is a small footnote line above the footer. Content slides
show the deck footer on the left and `NN / NN` on the right; cover, section,
image-full, quote and closing are dark/full-bleed and carry their own meta.

| Type | Fields | Best for | Limits |
|---|---|---|---|
| `cover` | `label`, `meta` (top/right date line), `title`, `subtitle`, `footer`, `image?`, `focus?` | Open with the thesis; image or flat ink | Title ≤ 10 words / 2–3 lines |
| `section` | `label`, `number?`, `title`, `lead?` | Dark divider before the next part | Short 1–2 line title |
| `statement` | `label?`, `title`, `lead?`, `metrics?[] {value,label}`, `note?` | One argument + proof-point ledger | 2–4 metrics |
| `kpi` | `label?`, `title`, `lead?`, `metrics[] {value,label,note?}`, `note?` | 2–5 headline numbers with context | 2–5 metrics |
| `image-split` | `label?`, `title`, `lead?`, `points?[] {title,text}`, `image`, `focus?`, `image_side?` (`left` default / `right`), `credit?` | People/place/product beside an argument | 2–3 points, short text |
| `image-full` | `label?`, `credit?`, `title`, `lead?`, `image`, `focus?` | Feature photo + one big sentence | Title ≤ 2 lines |
| `image-grid` | `label?`, `title`, `lead?`, `images[] {src,title,text?,focus?}`, `note?` | 3 places / products / team in parallel | 2–4 images |
| `list` | `label?`, `title`, `lead?`, `items[] {title,text}`, `note?` | 2–4 moves/principles, editorial numbered columns | 2–4 items |
| `compare` | `label?`, `title`, `lead?`, `left{label,title,items[]}`, `right{label,title,items[]}`, `verdict?`, `note?` | Before/after, option A/B | 3–5 items each |
| `table` | `label?`, `title`, `lead?`, `columns[]`, `rows[[]]`, `align?[]` (`left`/`right`), `highlight_row?` (1-based), `note?` | Exact figures, scorecards | 2–6 columns, 5–7 rows |
| `chart` | `chart_type`, `label?`, `title`, `lead?`, `unit?`, `categories[]`, `series[] {name,values[]}`, `total_indices?[]`, `center_value?`, `center_label?`, `source?` | One data question per slide | See Charts |
| `flow` | `label?`, `title`, `lead?`, `steps[] {title,text}`, `note?` | Process / how it works / value chain | 2–5 steps |
| `timeline` | `label?`, `title`, `lead?`, `milestones[] {marker,title,text}`, `note?` | History, journey, milestones | 2–6 milestones |
| `matrix` | `label?`, `title`, `lead?`, `y_top`, `y_bottom`, `x_left`, `x_right`, `quadrants[4] {label,title,items[]}`, `note?` | 2×2 priorities / portfolio | Exactly 4 quadrants, order **TL, TR, BL, BR** |
| `funnel` | `label?`, `title`, `lead?`, `unit?`, `stages[] {label,value,value_label?,accent?}`, `note?` | Conversion / narrowing stages; bar width ∝ `value` | 2–6 stages |
| `gantt` | `label?`, `title`, `lead?`, `columns[]`, `rows[] {name,start,span,accent?}`, `note?` | Roadmap / workstreams | 2–8 columns, 1–10 rows; `start` is 1-based, `span` in columns |
| `quote` | `label?`, `text`, `by`, `role?` | Human voice; one sentence | 1–3 lines of quote |
| `closing` | `label?`, `title`, `lead?`, `items[] {title,text}`, `meta?` | Next steps + contact/meta line | 3 items typical |

**Important conventions**

- Required fields are validated: `type` on every slide; `title` on cover,
  section, statement, image-split, image-full, compare columns and closing;
  `text` on quote; `image` on image-split/image-full; `src` on every
  image-grid image; 2–5 metrics on kpi; 2–4 images on image-grid; 2–4 items
  on list; `left`/`right` `title` + non-empty `items` on compare; 2–6
  columns, at least one row and matching row cell counts on table;
  `categories` + 1–5 series (with matching value counts) on chart; 2–5
  steps on flow; 2–6 milestones on timeline; exactly 4 quadrants on matrix;
  2–6 stages on funnel; 2–8 columns + 1–10 rows on gantt. Missing or empty
  collections fail with a message naming the slide number and field.
- `cover.footer` falls back to `meta.title`; `meta.footer` is the footer line
  on paper slides. If `meta.title` is omitted the HTML `<title>` is
  "Pagola deck".
- `image-grid` needs `src` on every image. `funnel` `value` is a number and
  drives bar width; use `value_label` only to override the displayed string.
  `funnel` `accent: true` marks the highlighted stage.
- `gantt` bar colour is ink unless `accent: true`; keep `start + span - 1`
  within the number of columns.
- `table.highlight_row` is a 1-based data-row index and bolds that row.
- All text values are HTML-escaped; markup in JSON is never interpreted.

## Charts

All charts are **static inline SVG** drawn from numbers in the JSON —
no JavaScript, no chart library, no CSS Grid. Bars and areas always start
at zero; series colours cycle ink → accent → muted → faint → sand; the
generator adds gridlines, axis ticks, legends (multi-series) and direct
labels. Charts are validated for matching `categories` and `series[]`
lengths.

| `chart_type` | Best for | Series | Categories | Notes |
|---|---|---|---|---|
| `column` | Comparing a few categories / quarters | 1–3 | 1–8 | Grouped columns for multiple series; single series gets value labels above bars |
| `bar` | Ranking items; long category names | 1–2 | 1–8 | Horizontal bars, labels left, values at bar ends; zero baseline |
| `line` | Trend over time | 1–3 | 1–12 | Value labels above points for one series; direct end labels for multiple |
| `area` | Volume / cumulative trend | 1 (first used) | 1–12 | Filled single-series line |
| `donut` | Part-to-whole, 2–5 slices | 1 | 2–5 | Legend table shows name, value, share; use `center_value` / `center_label` for the ring centre |
| `stacked` | Composition changing over time (100%) | 2–5 | 1–6 | Normalised 100% columns; segment % labels shown for ≥8% segments |
| `waterfall` | Bridge from one value to another (margin, cash, volume) | 1 | 2–8 | `total_indices` lists **1-based** total bars; increases ink, decreases accent, totals ink; negative values supported |

**Fields:** `chart_type`, `title`, `lead` (optional), `label` (optional),
`unit` (optional, shown above the plot at right), `categories[]`,
`series[] {name, values[]}`, `source` (shown below the plot — always
include it), plus `total_indices[]` (waterfall only),
`center_value`/`center_label` (donut only).

**Rules**

- One takeaway per chart; put it in `title` ("Tonnage rose in every
  quarter"), not a neutral label ("Quarterly volume").
- Values are raw numbers; the generator formats data labels and axis ticks
  (trimmed to at most 2 decimals). Keep decimals/currency formatting
  consistent with the rest of the deck.
- Do not combine different units or magnitudes in one chart (e.g. revenue in
  billions and cost per tonne in thousands); make two charts or use a table.
- Highlight meaning, not decoration: the first series is ink and the second
  is the accent. A single series is all ink — do not recolour bars
  individually.
- `waterfall`: list every bar in `total_indices` that should stand on the
  zero baseline, including the opening and closing totals.
- `donut`: categories are slice names and `series[0].values` are slice
  values; the centre text is free-form, so keep it short
  (`"IDR 4.61 tn"` / `"FY 2026 revenue"`).
- Keep `source` to one line: dataset + year, or "Illustrative data".

## Diagrams and flowcharts

All diagrams are generated from JSON too — no manual SVG or coordinate
maths is needed for the built-in types.

- **`flow`** — horizontal process with connected steps, numbers and arrows
  (first step rule accent). Use for how a shipment/order/process moves;
  2–5 steps, each with a short title and 1–2 sentence `text`.
- **`timeline`** — horizontal milestone line with dots, markers, titles and
  short texts. 2–6 milestones, chronological; `marker` is the date/year.
- **`matrix`** — 2×2 grid with a vertical impact rail and horizontal
  readiness axis. Exactly four quadrants in reading order TL, TR, BL, BR;
  each has `label`, `title`, `items[]` (1–2 short lines). Axis labels:
  `y_top`, `y_bottom`, `x_left`, `x_right`.
- **`funnel`** — centred narrowing bars where width is proportional to
  numeric `stages[].value` (2–6 stages). Optional `accent: true` on one
  stage; `value_label` overrides the printed value; `unit` is appended to
  automatic value labels.
- **`gantt`** — roadmap grid: `columns[]` are periods (2–8), `rows[]` have
  `name`, 1-based `start`, `span` in columns, optional `accent: true`.

Needs an **org chart, 2×2 with plotted dots, cycle, or custom architecture
diagram**? `pagola deck` does not generate those types yet. Build that slide
as freeform HTML + inline SVG (see `engine-limits.md` and
`techniques/data-viz.md`) and merge it into the PDF, or adapt the deck JSON
to the closest built-in layout (matrix, flow, timeline). Do not fake a
diagram with bullets when the relationship is the point.

## Images & media workflow

The full asset shelf and search workflow live in [`media.md`](media.md)
("Slide imagery (16:9 decks)"). Minimum checklist:

1. **Shot list per deck** — 2–4 strong images total for a business deck,
   or a coherent set of 3 for an image grid. Each image has a job: cover
   mood, human proof (image-split), place/product (image-grid), emotional
   close (image-full).
2. **Search with `blood-browser`** (already installed with Pagola) using
   landscape filters: Pexels `?orientation=landscape`, Unsplash
   `?orientation=landscape`, Pixabay `?orientation=horizontal`. Download
   full size into `assets/` beside the deck JSON; never hotlink.
3. **Check licence + resolution** on the photo page: free for commercial
   use, ≥2000 px on the long side, no watermarks/logos/celebrities.
4. **Record source** — site, photo page URL, id, photographer and licence —
   in `assets/SOURCES.md` and the delivery message.
5. **Crop with `focus`** (`"center 40%"`) and keep type on a scrim or solid
   paper panel; check the slide at full size.
6. **Illustrative photo disclaimer:** stock photos do not depict the
   client's real staff or sites. Say that in the delivery note; don't
   caption a stock face with a real person's name.

## Limits

- **Format:** PDF only, 16:9 (338.7 × 190.5 mm), one PDF page per slide.
  Not PowerPoint/PPTX, not editable slides, no animations, audio or video.
- **Engine:** `blood-browser` is a CSS-subset browser — no JavaScript, no
  CSS Grid, no flex `gap`, no external fonts/images/URLs. `pagola deck`
  generates CSS/SVG that stays inside those limits; custom HTML must obey
  `engine-limits.md`.
- **Fonts:** system stacks only — Helvetica Neue / Arial for data and
  labels, Georgia for titles and quotes. Do not rely on `@font-face`.
- **Images:** local files relative to the deck JSON; 2000 px long side
  minimum (2400×1350 ideal). Very large photo sets make the PDF heavy; keep
  images compressed (Pexels `auto=compress` is fine).
- **Per-slide caps** (validated where noted): cover title ≤2–3 lines;
  chart categories ≤8 (≤12 for line/area), series ≤5; flow 2–5 steps;
  timeline 2–6 milestones; matrix exactly 4 quadrants; funnel 2–6 stages;
  gantt 2–8 columns × 1–10 rows; table 2–6 columns; KPI 2–5 metrics;
  list 2–4 items; image-grid 2–4 images.
- **Escaping:** every string in the deck JSON is HTML-escaped. You cannot
  inject HTML/SVG through JSON values; for bespoke layouts write custom
  HTML instead (`pagola render my-deck.html --data data.json`).
- **Theme:** `theme` overrides the six colours only; layout/type scale is
  fixed so slides stay consistent and legible. For a completely different
  art direction, copy the sample/deck HTML (`--keep-html`) or write custom
  HTML.

## Quick recipes

**A 10-slide quarterly review:** cover → statement → kpi → column chart →
line chart → table → image-split → flow → quote → closing.

**A 12-slide strategy deck:** cover → statement → compare → donut chart →
image-split → matrix → timeline → gantt → image-grid → quote → closing.

**A data explainer without photos:** use `theme` accent for your brand,
column/bar/line/waterfall charts, flow, funnel, matrix and a closing; skip
image slides rather than filling them with decorative clip-art.

**A launch or event deck:** cover (image) → section → image-full →
statement → image-grid → flow → kpi → timeline → matrix → quote →
image-full → closing.
