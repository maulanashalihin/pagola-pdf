# Infographics: the infographic playbook

An infographic is an argument in data: one sentence the reader should
remember, proven by a few honest numbers presented in the right chart. It
is not a poster with a chart pasted on, and it is not a dashboard dump.
Like a book cover, it is **picked by eye from a layout shelf** and then
made for the specific data.

The layouts live in [`infographics/`](infographics/INDEX.md) — four tested
A4 designs with a contact sheet `infographics/sheet-1.jpg` and a shared
`sample.json` data shape. The built-in `infographic` template includes
**all four** and switches with the `layout` field in JSON (`pulse`,
`hero`, `bars`, `timeline`); the standalone HTML files in `infographics/`
are the same layouts for direct editing. The optional art shelf lives in
[`media.md`](media.md).

> Looking for an event poster? Use the art-led `poster` template and
> [`poster.md`](poster.md). Use `infographic` (data-led) when the brief is
> a data story: survey results, annual brief, explainer, process, timeline.

## Workflow

### 1. Read the brief

Settle in one pass — do not interrogate the user:

- **Thesis:** one sentence — what should the reader understand or do?
  If the brief has no thesis, write it and confirm in one line.
- **Data:** the exact numbers and their source. Use the user's data
  first. For public data, prefer official/primary sources and record
  dataset name, year, URL. **Never invent, guess or silently round
  numbers.** If a number is illustrative, label it clearly as illustrative
  in the footer or delivery note.
- **Audience & format:** A4 210×297 mm single page by default (the
  `infographic` template). For a wall version, A3 scales cleanly but
  re-check type sizes.
- **Supporting art (optional):** only if it clarifies the story (a
  portrait, a place photo, an illustration). Data stays primary.

### 2. Pick ONE layout

Open [`infographics/sheet-1.jpg`](infographics/sheet-1.jpg) and choose by
eye the layout closest to the story; open its HTML file and read it in
full. Tell the user in one line which you picked and why — then keep
going.

| Story shape | Pick |
|---|---|
| Ranked categories + one headline stat (default) | 01 Pulse (`layout: "pulse"`) |
| One dominant number with context and comparisons | 02 Hero Stat (`layout: "hero"`) |
| Category ranking with a clear takeaway | 03 Ranked Bars (`layout: "bars"`) |
| Chronology / milestones / policy history | 04 Timeline (`layout: "timeline"`) |

One layout per infographic. Default when in doubt: **01 Pulse**
(`layout: "pulse"`). For the built-in template set `"layout"` in the JSON
to `pulse`, `hero`, `bars` or `timeline`.

### 3. Get real data (and optional art)

1. **User data** — CSV/JSON/spreadsheet/notes. Check totals and units;
   flag contradictions before styling.
2. **Public data** — browse sources with `blood-browser` if you need the
   page content: `blood-browser text "<source URL>"` or
   `blood-browser links "<search URL>" --json`. Record source name, year,
   URL. Prefer primary/official datasets over aggregator blog posts.
3. **Compute the chart geometry from the data** — never eyeball bars.
   - `bars[].pct`: for horizontal layouts, the share of the track width
     (0–100) proportional to the value, zero baseline.
   - `bars[].h_px`: for the vertical Pulse layout, bar height in CSS px
     on a zero baseline (max ~290). Keep the same scale for all bars.
   - Make labels and values agree with the geometry; show units and
     period in the chart note.
4. **Citations:** every infographic carries a `source` line in the footer
   (dataset, year) and a `footer` line (publisher · issue) that can carry
   the method note. If the data is fictional example data, say so.
5. **Optional art:** follow [`media.md`](media.md) for a supporting image;
   keep it subordinate to the data and never use art to imply a number.

### 4. Make it theirs

- Easiest: use the built-in `infographic` template and set `"layout"` in
  your data JSON. Copy the chosen HTML to `infographic.html` beside
  `data.json` only when you want to edit the HTML/CSS directly.
- Fill the shared schema (see `infographics/INDEX.md` and
  `infographics/sample.json`); unused fields are ignored by each layout.
- Keep one accent colour for the finding (the highlighted bar / hero
  number). Do not colour categories randomly.
- Use direct labels on bars (no legend/axis noise); put numbers in
  context; keep the deck to one sentence.
- Adjust title/deck copy to the actual story; balance line breaks.

### 5. Render and check

```bash
pagola render infographic --data data.json -o infographic.pdf
# data.json selects the model: "layout": "pulse" | "hero" | "bars" | "timeline"
# or a copied standalone layout:
pagola render infographic.html --data data.json -o infographic.pdf
```

Check the PDF is exactly one A4 page. Recompute every percentage and
total; verify the source line is present and the bars match their labels.

### 6. Look once, fix what matters

Rasterise at ≈110 dpi and **look at it** full size, then shrink to a
~140 px thumbnail. Score honestly against the rubric below; fix every
blocking problem and the two weakest scores; re-render once. If you
cannot rasterise, say the infographic was not visually checked.

**Blocking (fail whatever else is good):**

- fabricated, unsourced or contradictory numbers; totals that do not add
  up; bars whose height contradicts their label; truncated axes without
  a zero-baseline note;
- missing source line or title/deck/hero/value units;
- missing/extra placeholders, two pages, clipped text, overlap;
- title broken awkwardly or hero value/wrap overflowing its column;
- info text below ~7 pt; unreadable labels at thumbnail size;
- an infographic used as an event poster (use `poster`).

**Score 1–10 each — aim for average 8+, no score under 7:**

1. **First glance.** One clear takeaway; the eye lands on the hero
   number/title before any decoration.
2. **Story & flow.** The thesis is obvious; sections read in a deliberate
   order (setup → evidence → detail → source).
3. **Data honesty.** Correct chart type, zero baseline, proportional
   geometry, units/period stated, no misleading scale or cherry-pick.
4. **Hierarchy.** Clear scale steps: title → hero figure → chart →
   supporting stats → source; one accent carries the finding.
5. **Typography.** Confident display/hero sizes; clean tracking and
   wraps; body ≥ 7.5 pt; nothing default-looking.
6. **Chart craft.** Direct labels, clean rules, no gridline noise;
   highlighted bar matches the story; values align with bars.
7. **Colour & contrast.** Paper + ink + one accent; readable on light
   ground; accent ≤ 15% of the page.
8. **Composition & space.** Deliberate margins and whitespace; no
   accidental holes; footer anchored; one-page balance.
9. **Copy & source.** Exact title/deck; sourced, named, dated; no
   invented authority or fake stats; method note where needed.
10. **Thumbnail & print.** At 140 px the takeaway still reads; A4 page
    count 1; full-bleed edges clean; no clipped source line.

**Common high-impact fixes:**

| Problem | Fix |
|---|---|
| Looks like a wall of text | Cut to one hero number + one chart + 3 stats; enlarge the hero |
| Chart is decorative | Remove it; use a bar ranking with real values, or make the number the hero |
| Bars mislead | Reset to zero baseline; scale all bars from the real max; add units |
| Numbers don't agree | Fix data first: recompute totals/percentages; update labels |
| Feels flat | Enlarge hero/title 20–30%; remove decoration; make one accent do the work |
| Source line missing | Add `source` (dataset, year) and publisher footer before delivery |
| Page spills to 2 | Reduce chart height/padding and copy; never shrink labels under 7 pt |

### 7. Deliver

Tell the user: the finished PDF path, the layout number + name used, the
data source(s) and year, and anything worth confirming (e.g. "figures are
illustrative — replace with your dataset"). If an illustration came from
the media shelf, name its source too.

## Numbers

**Page (A4 210×297):** full-bleed paper ground; outer margin 14 mm; footer
anchored at the bottom; content stays above the footer rule.

**Type scale (A4):** title 34–44 pt Helvetica 800 (uppercase for Pulse),
line-height 0.95; deck Georgia italic 11–13 pt, line-height 1.4; hero
stat 42–132 pt depending on layout (Pulse 66 pt, Hero 132 pt, Ranked
takeaway 42 pt, Timeline sidebar 46 pt); chart title/notes 7.5–9 pt
tracked uppercase; stat values 20–25 pt; stat labels 7–8 pt tracked;
source/footer 7.2–7.5 pt. Keep essential labels ≥ 7.5 pt.

**Bars:** Pulse vertical bars share one zero baseline, max `h_px` ≈ 290
inside a 113 mm chart block; bar widths fill equal columns with 4 mm
margin. Horizontal layouts use equal-height tracks (10–16 px) with fills
scaled 0–100 % from the real values. Highlight exactly one bar with the
accent (`bar_class: "hi"`).

**Colour:** paper `#f1ece2` / `#f4efe5`, ink `#17130f`, body `#4f463e`,
muted `#6b6057`, signal red `#c9201a`. One accent only; more than one
highlight destroys the finding.

**Rhythm:** title → hero → chart/timeline → 3 stats → source; one
dominant figure; quiet ground; no cards, shadows, badges or decorative
icons.

## Data & art rules

- Every number traces to user data or a named source; write the source
  line in the footer. For examples delivered as templates, label them
  "illustrative" in the footer or delivery note.
- Show units and period next to every chart (`%`, `tonnes`, `2026`).
- Zero baseline for bar/column charts; never truncate a bar axis to
  exaggerate a difference. If a log scale or indexed comparison is
  needed, label it explicitly.
- Keep categories in a meaningful order (ranked, chronological, or
  geographic) — not arbitrary.
- Optional art: at most one supporting image or illustration; it must
  not compete with the numbers. Use [`media.md`](media.md) for sourcing
  and licences.
- No fake logos, seals, award badges, or invented "data institute"
  attribution.

## Anti-patterns (why AI infographics look cheap)

- A giant title + rows of random stats with no thesis (that is a poster
  or a flyer, not an infographic).
- 3D pies, donut charts with no values, area charts that hide the
  baseline, bars scaled by eyeball.
- Rainbow categories, gradients, card grids, drop shadows, clip-art
  icons in circles, fake "sources: internet" credit.
- Ten numbers of equal weight; no hero; every stat in a coloured card.
- A stock photo carrying the whole page while the data is cramped below.

## Files

- `infographics/INDEX.md` — the four layouts, schema and how to use them.
- `infographics/sheet-1.jpg` — contact sheet to pick by eye.
- `infographics/sample.json` — complete filled example for all layouts.
- `infographics/01-pulse.html` … `04-timeline.html` — standalone copies of
  the four layouts (the built-in `infographic` supports all four via
  `layout`).
- `media.md` + `media-sheet.jpg` — optional art shelf, search workflow,
  prompts and licences.
- `techniques/data-viz.md` — tested CSS/SVG data-display recipes.
- `engine-limits.md` — engine CSS limits (no JS, no grid, no external
  fonts/URLs).
- `review.md` — the general visual review rubric for all pages.
