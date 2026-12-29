# Book covers: the cover playbook

A cover is judged in a three-second glance at thumbnail size, then at
arm's length for craft. Industry-grade covers are not made from a blank
page and decoration: they pair **real artwork** with **one finished
layout**, make it the book's own, then look at the render and fix what is
off.

The layouts live in [`covers/`](covers/INDEX.md) — six tested, image-led
designs with contact sheets `covers/sheet-1.jpg` and `covers/sheet-2.jpg`.
The art shelf lives in the shared [`media.md`](media.md): image
generation prompts, photo-search workflow and a free photo shelf.

## Workflow

### 1. Read the brief

Settle in one pass — do not interrogate the user:

- **Copy:** title, subtitle (optional), author, publisher. These four
  only. Never invent a tagline, quote, award, or "bestseller" badge.
- **Genre and mood in three words** (e.g. "calm, literary, timeless";
  "bold, business, nocturnal").
- **Trim:** A5 148×210 mm by default (the `book` interior); another trim
  scales the layout.

### 2. Pick ONE layout

Open `covers/sheet-1.jpg` and `covers/sheet-2.jpg` and choose by eye the
one closest in feel; open its HTML file and read it in full. Tell the user
in one line which you picked and why — then keep going.

| Need | Pick |
|---|---|
| Editorial illustration, calm light top zone | 01 Title Zone |
| Any strong photo/art, cinematic | 02 Scrim |
| Portrait/business photo, subject upper 60% | 03 Ink Band |
| Landscape/art, gallery calm | 04 Top Art Band |
| Art/design/architecture, catalogue feel | 05 Gallery Plate |
| Poetry/nature/literary, centered subject | 06 Arch |

One layout per cover. A second may donate one idea (a rule, a bar); never
blend three.

### 3. Get the artwork (photo **or illustration**)

Every layout is image-led — the art does not have to be a photograph.
Literary, classic, children's, essay and how-to books often want an
illustration (generated, commissioned, or an open-license/public-domain
plate). In order of preference:

1. **The user's own image** (author photo, brand art, archival shot,
   commissioned illustration).
2. **Generate it** — with an image-generation tool, use the prompts in
   `media.md` §3 (editorial illustration, still life, conceptual
   space, duotone portrait, landscape). Ask for 2:3 portrait, no text, one
   calm negative zone for the title, limited palette.
3. **Search a free stock photo** — follow `media.md` §1: write a
   shot list from the layout's calm zone, search 3–5 concrete queries with
   the portrait filter — `blood-browser links "<search URL>" --json` lists
   photo pages with descriptions (it ships with Pagola) — shortlist by
   eye (`media-sheet.jpg`), check licence + resolution, download
   full size into `assets/`.
4. **Open-license / public-domain illustration** — `media.md` §5:
   unDraw, Humaaans, Open Peeps, Open Doodles, The Met Open Access,
   Smithsonian, Rawpixel, Old Book Illustrations, etc. Check the licence,
   record the source.
5. No image generator, no suitable photo or illustration, and the user has
   no art: say so and ask for their image. Do not ship a bare typographic
   box or a fake image placeholder — that is not an industry-grade cover.

Resolution: at least 1200×1800 px for an A5 PDF, 1748×2480 px (300 dpi) for print. Save the art in `assets/`. Inspect it before building: faces/hands/lettering
artifacts (if generated), busy detail under the text zone, and whether a
crop keeps the subject and the calm zone.

### 4. Make it theirs

- Copy the chosen HTML to `cover.html` beside `assets/`.
- Replace `{{book.title}}`, `{{book.subtitle}}`, `{{book.author}}`,
  `{{book.publisher}}` (or fill with `--data data.json`).
- Point the CSS `url("assets/…")` at the art; set `background-position`
  so the subject lands where the layout expects and the text zone stays
  calm. If the art's quiet zone is dark, switch the layout's text colours
  to cream/rose.
- Tune the title size with the table below; balance the line breaks.
- Keep the layout's alignment and hierarchy. One accent colour only.

### 5. Build the full-bleed cover

Render the cover as its own one-page HTML (`@page { size: A5; margin: 0 }`,
`148mm × 210mm` cover block), render the book body separately, and merge:

```bash
pagola render cover.html --data data.json -o cover.pdf
pagola render book-body.html --data data.json -o body.pdf
pdfunite cover.pdf body.pdf final.pdf
```

Details and the single-render fallback (the built-in `book` template)
are in `engine-limits.md`, "Full-bleed cover pages". A cover PDF with the
wrong trim, white margins, or an extra blank page is blocking.

### 6. Look once, fix what matters

Rasterise page 1 (≈110 dpi) and **look at it** at full size, and again
shrunk to a ~140 px thumbnail. Score it honestly against the rubric
below. Fix every blocking problem and the two weakest scores; re-render
once. If you cannot rasterise, say the cover was not visually checked.

**Blocking (fail whatever else is good):**

- text overlapping busy detail, or contrast too low to read;
- missing/extra placeholders or page count wrong after the merge;
- white strip on a full-bleed cover, text clipped, or overflow;
- a title broken to a lone word on its last line, or > 3 lines;
- invented copy, placeholder braces in the render, or a stock photo
  presented as the author.

**Score 1–10 each — aim for average 8+, no score under 7:**

1. **First glance.** One focal point; you get the book's promise in three
   seconds; it looks made by a studio, not a template.
2. **Signature.** One memorable thing (the artwork, a disc, the rail,
   the arch, a material) — not five competing tricks.
3. **Typography.** Confident display type, tight leading, clean tracking;
   at most 3 sizes and 1–2 families; nothing default-looking.
4. **Composition & space.** Deliberate margins and negative space; the
   eye travels title → subtitle → author; nothing crowded.
5. **Colour & contrast.** At most 2 fields + 1 accent; text always
   readable over art; no gradient mud.
6. **Art / media.** The image feels composed for this cover: right crop,
   subject clear, calm text zone, good resolution (no pixelation).
7. **Copy.** Exact title/subtitle/author/publisher; no invented wording.
8. **Craft.** Baseline alignment, even tracking, rule weights consistent,
   no stray frames/shadows/edges.
9. **Thumbnail.** At 140 px the title still reads and the silhouette is
   clear — the shelf test.
10. **Print/bleed.** Full-bleed edges clean, no clipping at the trim,
    body pages untouched, page count = cover + body.

**Common high-impact fixes:**

| Problem | Fix |
|---|---|
| Looks generic | Stronger art direction (generate/stock); bigger title; remove decoration |
| Looks busy | Crop tighter on one subject; drop accessories; let the art breathe |
| Art fights the text | Re-crop with `background-position`; switch to a layout with a solid band (02/03/04); darken with a scrim |
| Flat / cheap | Replace the weak photo or generated art; use 2K art; change palette to match the art |
| Title wraps awkwardly | Drop 2–4 pt, narrow `max-width`, or switch layout (e.g. 01 → 02) |
| Reads as template | Replace the sample art; change palette to the book's; make the title the hero |

### 7. Deliver

Tell the user: the finished PDF path, the layout number + name used, and
where the artwork came from (user file / generated / Pexels id). Note
anything worth swapping (e.g. "replace the stock photo with your own").

## Numbers

**Trim & margins (A5 148×210):** full-bleed cover 148×210 mm; inner
margins 14–16 mm; keep all type ≥ 12 mm from the trim.

**Title (Georgia bold)** — choose size by title length, then fix line
breaks:

| Title length | Size | Expect |
|---|---|---|
| 1–2 words, ≤ 12 chars | 52–60 pt | 1–2 lines |
| 3–4 words, 13–24 chars | 40–48 pt | 2 lines |
| 5+ words, 25–40 chars | 32–40 pt | 2–3 lines |
| 40+ chars | 26–30 pt | 3 lines max |

Title line-height 1.03–1.14, letter-spacing −0.6 to −0.8 px; uppercase
sans titles (05 Gallery Plate) 32–44 pt, line-height 0.95–1.02, tracking
−1 to −1.4 px. Never leave a one-word last line if a 2–4 pt change
balances it.

**Other type:** subtitle Georgia italic 10.5–13 pt, line-height 1.45–1.5,
max-width 88–100 mm; author / publisher / kicker Helvetica Neue (Arial)
700–800, uppercase, letter-spacing 2.2–2.8 px; author 9.5–10 pt, publisher
7–7.5 pt. Never below 7 pt. At most 3 type sizes on a cover (display,
subtitle, micro-label).

**Colour:** paper `#f3ebdd` / cream `#f4eee2`, ink `#1b1215`, blood red
`#c8102e`, muted ink `#6b5358` / `#7d626a`, rose on ink `#e8bfc4`.
The accent covers ≤ 15% of the area. No new colours except inside the art.

**Rhythm:** 35–50% of the cover is quiet; the art is the one graphic
gesture; one accent rule or band — never frames, never drop shadows.

## Photo & art rules

- 2:3 portrait, ≥ 832×1248 px (2K generated art is better); never a small,
  compressed, or watermarked file.
- One clear subject and **one calm zone** where the layout puts the type.
- No text in the art — typography is HTML.
- No busy detail under a title; no low-contrast text on a busy photo.
- Palette: at most 2 dominant colours + 1 accent, matching the layout.
- Record the art source (prompt or Pexels id + URL) and pass it on;
  never present a stock person as the author.

## Anti-patterns (why AI covers look cheap)

- A plain type-only cover with no artwork, or a fake grey image box.
- A photo with a dark vignette and the title across the subject's face
  or a bright sky; a gradient from maroon to black with a gold double
  frame and a centred ornament.
- Three fonts (script + serif + sans) and several accents.
- Gold lines, drop shadows, embossed text, outline-stroke display type,
  badges ("#1 BESTSELLER"), fake stickers.
- Equal-weight title + subtitle; tiny 5–6 pt imprint; dotted borders.
- A cover filled edge to edge with no breathing room.
- Stock photo of a person presented as the author, or generated art full
  of lettering artifacts.

## Files

- `covers/INDEX.md` — the six layouts, how to choose and use them.
- `covers/sheet-1.jpg`, `covers/sheet-2.jpg` — contact sheets to pick by eye.
- `media.md` + `media-sheet.jpg` — image prompts and the
  free photo shelf.
- `covers/assets/` — sample art for the layouts (replace it).
- `engine-limits.md` — full-bleed build details and engine CSS limits.
- `review.md` — the general visual review rubric for interior pages.
