# Posters: the poster playbook

A poster is judged from across a room, not from a desk. It has one job:
make a passer-by stop, read one thing, and know what to do next. Like a
book cover, an industry-grade poster pairs **real artwork** with **one
finished layout** — not a blank page of decoration and not an infographic
with the type enlarged.

The layouts live in [`posters/`](posters/INDEX.md) — four tested,
image-led A3 designs with a contact sheet `posters/sheet-1.jpg`. The
built-in `poster` template includes **all four** and switches with the
`layout` field in JSON (`scrim`, `band`, `window`, `split`); the
standalone HTML files in `posters/` are the same layouts for direct
editing. The shared art shelf + search workflow lives in
[`media.md`](media.md).

> The built-in `infographic` template is the data-led one-pager. Use
> `poster` (art-led) when the user wants an event poster; use
> `infographic` when they want a data story with charts and a source line.

## Workflow

### 1. Read the brief

Settle in one pass — do not interrogate the user:

- **Copy:** kicker (organiser/series), presenter, title, subtitle
  (optional), date, time, venue + city, admission/CTA, URL, note. Never
  invent a date, venue, price, sponsor or quote.
- **Genre and mood in three words** (e.g. "cinematic, nocturnal, loud";
  "editorial, gallery, calm"; "bold, graphic, civic").
- **Trim:** A3 297×420 mm by default (the `poster` template). For a simple
  A4 flyer, adapt the hierarchy rather than shrinking the A3 artwork; for
  A2/A1 scale the layout and re-check every millimeter value and type size.

### 2. Pick ONE layout

Open [`posters/sheet-1.jpg`](posters/sheet-1.jpg) and choose by eye the
layout closest in feel; open its HTML file and read it in full. Tell the
user in one line which you picked and why — then keep going.

| Need | Pick |
|---|---|
| Dark/cinematic art, short title, film/concert/conference | 01 Full-Bleed Scrim |
| Any art, readable info, default for most events | 02 Band (`layout: "band"`) |
| Exhibition, talk, cultural programme, landscape plate | 03 Art Window |
| Bold date block, short title, contemporary launch/festival | 04 Split Column |

One layout per poster. A second may donate one idea (a rule, a date
block); never blend three. Default when in doubt: **02 Band**
(`layout: "band"`). For the built-in template set `"layout"` in the JSON
to `scrim`, `band`, `window` or `split`.

### 3. Get the artwork (photo **or illustration**)

Every layout is image-led — the art does not have to be a photograph.
Follow [`media.md`](media.md), in order of preference:

1. **The user's own image** (event art, campaign shot, archival photo,
   commissioned illustration).
2. **Generate it** — use the prompts in `media.md` §3; for posters ask
   for the calm zone the chosen layout needs (bottom third for 01,
   upper ~55% for 02, landscape plate for 03, tall strip for 04), one
   subject, no text or lettering, limited palette.
3. **Search a free stock photo** — `media.md` §1: write a shot list,
   search 3–5 concrete queries with the orientation filter, browse with
   `blood-browser links "<search URL>" --json` (it ships with Pagola),
   shortlist by eye (`media-sheet.jpg`), check licence + resolution,
   download full size into `assets/`.
4. **Open-license / public-domain illustration** — `media.md` §5.
5. No image generator, no suitable photo or illustration, and the user has
   no art: say so and ask for their image. Do not ship a bare typographic
   box or a fake image placeholder — that is an infographic or a draft,
   not an art-led poster.

Resolution: at least 2000 px on the short side for an A3 proof, and
3508×4961 px (300 dpi) for print. Save the art in `assets/`. Inspect it
before building: faces/hands/lettering artifacts (if generated), busy
detail under the type zone, and whether the crop keeps the subject and
the calm zone.

### 4. Make it theirs

- Easiest: use the built-in `poster` template and set `"layout"` in your
  data JSON; copy it to `poster.html` beside `assets/` only when you want
  to edit the HTML/CSS directly (same for a `posters/` reference layout).
- Replace the `{{placeholders}}` with the event copy (or use
  `--data data.json`). Read the example schema first: `poster.json` for
  the built-in template, `posters/sample.json` for a reference layout.
- Point `art` at the artwork path (sample: `assets/poster-art.webp`). When
  using your own art, copy the template + `assets/` into your project so
  e.g. `"art": "assets/my-poster.jpg"` resolves beside the template. For a
  standalone layout in `posters/`, replace its CSS `url("assets/…")`.
  Set `background-position` in the chosen layout's CSS so the subject
  lands where the layout expects and the type zone stays readable. If the
  art is dark/high-contrast, keep cream text; if light, choose `band` or
  `window` (the solid band/paper holds ink).
- Tune the title size with the table below; balance the line breaks.
- Keep the layout's alignment and hierarchy. One accent colour only.

### 5. Render full-bleed

The built-in and reference layouts use `@page { size: A3; margin: 0 }`
and a fixed 297×419 mm poster block. Render with:

```bash
pagola render poster --data data.json -o poster.pdf
# data.json selects the model: "layout": "scrim" | "band" | "window" | "split"
# or a copied standalone layout:
pagola render poster.html --data data.json -o poster.pdf
```

Check the PDF is exactly one A3 page, with no white margin strip and no
second blank page. If printing requires trim/bleed, extend the page or use
your print shop's bleed margin; never leave a white edge by accident.

### 6. Look once, fix what matters

Rasterise the page at ≈110 dpi and **look at it** full size, then shrink
to a ~140 px thumbnail and look from arm's length (the wall test). Score
honestly against the rubric below; fix every blocking problem and the
two weakest scores; re-render once. If you cannot rasterise, say the
poster was not visually checked.

**Blocking (fail whatever else is good):**

- text overlapping busy detail, or contrast too low to read from 1–2 m;
- missing/extra placeholders, two pages, white margins, or clipped text;
- title broken to a lone word on its last line, or more than 4 lines;
- info text too small to read at poster distance (date/venue/CTA under
  ~14 pt on A3), or info copy too long to scan;
- invented dates, venues, prices, sponsors, or a stock photo presented
  as a specific real person;
- a fake image box / missing artwork, or an infographic used as a poster.

**Score 1–10 each — aim for average 8+, no score under 7:**

1. **First glance (three-second test).** One focal point; you get the
   event and mood instantly from across the room.
2. **Signature.** One memorable move (the artwork, a solid band, a date
   block, an art window) — not five competing tricks.
3. **Typography at distance.** Confident display type, tight leading,
   clean tracking; display vs info has an obvious step; max 2 families.
4. **Hierarchy.** Reads title → date → venue → CTA in that order; nothing
   competes with the title.
5. **Art / media.** The image feels composed for this poster: right crop,
   subject clear, calm type zone, good resolution (no pixelation).
6. **Colour & contrast.** At most 2 dominant fields + 1 accent; readable
   over the art; no muddy scrim or low-contrast overlay.
7. **Composition & space.** Deliberate margins and negative space; the
   layout uses the full A3 sheet; no accidental empty holes or crowding.
8. **Copy.** Exact event copy; no invented wording or missing details;
   dates/venue/URL agree.
9. **Craft.** Baseline alignment, even tracking, rule weights consistent,
   clean edges, no stray frames/shadows.
10. **Thumbnail & print.** At 140 px the title still reads and the
    silhouette is clear; full-bleed edges clean, page count 1, A3 size.

**Common high-impact fixes:**

| Problem | Fix |
|---|---|
| Looks like a data sheet, not a poster | Use a real art-led layout (01–04); enlarge display type; remove chart/paragraph blocks |
| Looks generic | Stronger art direction (generate/stock); bigger title; remove decoration |
| Info unreadable from 1 m | Bump info to 14–18 pt, cut info columns to 3–4, move extras to footer |
| Art fights the type | Switch to 02 Band / 03 Art Window, or re-crop with `background-position` and strengthen the scrim |
| Title wraps awkwardly | Drop 4–8 pt, narrow `max-width`, or switch layout (e.g. 01 → 02 / 04) |
| Feels flat / cheap | Replace weak art; use 2K+ art; match palette to art; set one accent |
| Poster looks empty | Enlarge the artwork/title; use the band or date block; distribute with flex column and bottom footer |

### 7. Deliver

Tell the user: the finished PDF path, the layout number + name used, and
where the artwork came from (user file / generated prompt / Pexels id).
Note anything worth swapping (e.g. "replace the stock photo with your own
event art").

## Numbers

**Trim & margins (A3 297×420):** full-bleed 297×420 mm (`width: 297mm;
height: 419mm` inside a margin-0 page avoids a second blank page); type
stays ≥ 18 mm from the trim; band layouts keep the band anchored to the
bottom edge.

**Title (Helvetica Neue / Arial, 800, uppercase):** choose size by title
length, then fix line breaks:

| Title length | Size | Expect |
|---|---|---|
| 1–2 words, ≤ 12 chars | 110–140 pt | 1–2 lines |
| 3–4 words, 13–24 chars | 80–110 pt | 2 lines |
| 5+ words, 25–40 chars | 64–88 pt | 2–3 lines |
| 40+ chars | 52–70 pt | 3–4 lines max |

Title line-height 0.88–0.94, letter-spacing −2 to −4 px at large sizes.
Never leave a one-word last line if a 4 pt change balances it.

**Other type:** subtitle Georgia italic 15–21 pt, line-height 1.35–1.4,
max-width 180–205 mm; kicker/labels Helvetica 700–800, uppercase,
letter-spacing 1.9–2.6 px; info values 14–18 pt bold; info labels 8–10 pt;
footer 9.5–11 pt. Never set essential event info below 14 pt on A3.

**Colour:** ink `#14110f` / `#12100e`, cream `#f4ecdf`, paper `#f1ece2`,
signal red `#c9201a`, rose `#e7bfc3` / `#efc9c6`, muted `#6b6057`. The
accent covers ≤ 15% of the area. The artwork supplies any other colour.

**Rhythm:** one focal point; 30–45% quiet; the art and title are the
gesture; no frames, drop shadows, outline-stroke headlines, or badge
stickers.

## Photo & art rules

- Portrait or near-square art for 01/02; landscape plate for 03; tall
  strip for 04. At least 2000 px short side for proof; 3508×4961 px
  (300 dpi) for A3 print.
- One clear subject and **one calm zone** where the layout puts the type.
- No text in the art — typography is HTML.
- No busy detail under a title; no low-contrast text on a busy photo.
- Palette: at most 2 dominant colours + 1 accent, matching the art.
- Record the art source (prompt / stock id + URL, photographer, licence) in
  the delivery message and the project's art notes; never present a stock
  person as the named speaker/author or a real endorsement.

## Anti-patterns (why AI posters look cheap)

- A flat sheet of trivia/statistics with a huge title — that is an
  infographic, not a poster (use `infographic`).
- A plain type-only poster with no artwork, or a fake grey image box.
- A photo with the title across the subject's face or a bright sky; a
  gradient from maroon to black with a gold double frame and an ornament.
- Three fonts (script + serif + sans) and several accents; badges/ribbons
  ("LIVE!", "#1"), fake stickers, QR squares, clip-art.
- Info text under 12 pt that no one can read from a metre away.
- Equal-weight title + subtitle + date + venue + sponsor grid.
- A full-bleed image with white strips at the trim or a second blank page.

## Files

- `posters/INDEX.md` — the four layouts, how to choose and use them.
- `posters/sheet-1.jpg` — contact sheet to pick by eye.
- `posters/sample.json` — complete sample data for the reference layouts.
- `posters/01-scrim.html` … `04-split.html` — standalone copies of the
  four layouts (the built-in `poster` supports all four via `layout`).
- `media.md` + `media-sheet.jpg` — shared art shelf, search workflow,
  generate prompts and licences.
- `posters/assets/` — fresh Pexels sample art for the four layouts +
  `SOURCES.md` (photo ids, photographers, licences).
- `engine-limits.md` — full-bleed build details and engine CSS limits.
- `review.md` — the general visual review rubric for all pages.
