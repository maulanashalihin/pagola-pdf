# Poster reference layouts

Four tested, image-led event-poster layouts on A3 (297×420 mm). The
built-in `poster` template supports all four via the `layout` JSON field
(`scrim`, `band`, `window`, `split`); each layout is also a complete
standalone HTML file with `{{placeholders}}` here. **Look at `sheet-1.jpg`
first** and pick by eye — that is how you choose. Every layout needs real
artwork (the user's image, a generated image, or a free stock photo from
[`../media.md`](../media.md)).

## Pick one

| # | Layout | `layout` | File | Mood | Best for | Art needed |
|---|---|---|---|---|---|---|
| 01 | Full-Bleed Scrim | `scrim` | [01-scrim.html](01-scrim.html) | cinematic, dramatic | film, concerts, conferences, public events | any strong vertical art, calm/dark lower third |
| 02 | Band | `band` | [02-band.html](02-band.html) | bold, structured, graphic | conferences, festivals, public events, any art | subject in the upper ~55%; text sits in the solid band |
| 03 | Art Window | `window` | [03-window.html](03-window.html) | editorial, gallery, calm | exhibitions, talks, cultural programmes | landscape-friendly plate / tolerant crop |
| 04 | Split Column | `split` | [04-split.html](04-split.html) | confident, contemporary | launches, festivals, short titles | tall portrait strip with one clear subject |

Default when in doubt: **02 Band** (`layout: "band"` in the built-in
`poster`). Use **01 Scrim** when the art is dark/cinematic and the title is
short; **03 Art Window** for gallery/exhibition/cultural events; **04 Split
Column** for a bold date block and a short title.

## How to use a reference

1. Open the chosen HTML file and read it fully. Its header comment names
   its mood, palette, art needs and placeholders.
2. Copy it to `poster.html` beside your `data.json` and an `assets/`
   folder.
3. Put the event's art in `assets/` and change the CSS `url("…")` to that
   file; tune `background-position` so the subject lands where the layout
   expects and any overlay text stays readable. The sample art lives in
   [`assets/`](assets/) (credits in [`assets/SOURCES.md`](assets/SOURCES.md));
   copy the file beside your poster when you move it.
4. Fill the placeholders (`Pagola render poster.html --data data.json
   -o poster.pdf`) — or use the built-in template with `"layout":
   "scrim" | "band" | "window" | "split"`. Use [`sample.json`](sample.json)
   as the field list.
5. Adjust palette and title size to the event: see
   [`../poster.md`](../poster.md), "Numbers". Keep the layout's alignment
   and hierarchy; one accent colour only.
6. Render at A3 with `@page { margin: 0 }` — full bleed; check the PDF is
   exactly one page.

## Sample art

The layouts render out of the box using fresh Pexels photos in
[`assets/`](assets/) (full credits + source URLs in
[`assets/SOURCES.md`](assets/SOURCES.md)):

- `01-scrim-skyline.jpg` — rainy night Jakarta skyline, Pexels #19643698
  (layout 01).
- `02-band-auditorium.jpg` — conference audience in a lit auditorium,
  Pexels #20733081 (layout 02, the built-in default).
- `03-window-library.jpg` — modern library interior, Pexels #30498607
  (layout 03).
- `04-split-attendee.jpg` — attendee taking notes at a seminar, Pexels
  #8761537 (layout 04).

These prove the layouts — **replace them with the event's own art**.
Never ship sample art on a real poster unless it truly fits the event.
