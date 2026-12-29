# Cover reference layouts

Six industry-grade, image-led book-cover layouts, each a complete HTML
file with `{{book.title}}`, `{{book.subtitle}}`, `{{book.author}}`
placeholders. **Look at `sheet-1.jpg` and `sheet-2.jpg` first** and pick
by eye — that is how you choose. Every layout needs real artwork (the
user's image, a generated image, or a free stock photo from
[../media.md](../media.md)).

## Pick one

| # | Layout | File | Mood | Best for | Art needed |
|---|---|---|---|---|---|
| 01 | Title Zone | [01-title-zone.html](01-title-zone.html) | editorial, illustrated | literary non-fiction, essays, memoir | calm light top ~40% |
| 02 | Scrim | [02-scrim.html](02-scrim.html) | cinematic, dramatic | memoir, narrative non-fiction | any 2:3 art |
| 03 | Ink Band | [03-ink-band.html](03-ink-band.html) | confident, photographic | business, leadership, memoir | subject in upper 60% |
| 04 | Top Art Band | [04-top-art-band.html](04-top-art-band.html) | gallery, editorial, calm | photography, art, travel, memoir | crop 148×112 mm window |
| 05 | Gallery Plate | [05-gallery-plate.html](05-gallery-plate.html) | artistic, modern, catalogue | art, design, architecture, culture | plate crop |
| 06 | Arch | [06-arch.html](06-arch.html) | elegant, lyrical | poetry, memoir, nature, literary fiction | centered subject |

Default when in doubt: **01 Title Zone** (needs art with a calm, light
upper area) or **02 Scrim** / **03 Ink Band** when the art is dark or
busy at the top. The built-in `book` cover is layout 01.

## How to use a reference

1. Open the chosen HTML file and read it fully. Its header comment names
   its mood, palette, art needs and placeholders.
2. Copy it to `cover.html` beside your `data.json` and an `assets/`
   folder.
3. Put the book's art in `assets/` and change the CSS
   `url("assets/…")` to that file; tune `background-position` so the
   subject sits where the layout expects and the title zone stays calm.
   The art must be 2:3 portrait, at least 1200×1800 px for A5 (1748×2480
   px, 300 dpi, for print).
4. Fill the placeholders (`Pagola render cover.html --data data.json
   -o cover.pdf`).
5. Adjust palette and title size to the book: see `../book-cover.md`,
   "Numbers". Keep the layout's alignment and hierarchy.
6. Render the cover separately (`@page` is already `margin: 0`, A5),
   render the body, and merge with `pdfunite` — see `../book-cover.md`,
   "Full-bleed production".

## Sample art in `assets/`

The layouts render out of the box with the sample art in
[assets/](assets/):

- `art-quiet-confidence.webp` — editorial illustration, man at an office
  window over a city at dusk; large cream top zone (layouts 01, 05).
- `art-king-stilllife.webp` — brass chess king and cream pocket square on
  oxblood leather; burgundy top zone (layout 04; the "King's Gambit"
  style cover).
- `art-quiet-door.webp` — red doorway with a dark coat on a cream wall;
  calm left zone and centered subject (layouts 02, 06).
- `photo-window.jpg` — Pexels #8572125 (free to use), man in a black suit
  at a high-rise window (layout 03).

These were generated (or sourced free) to prove the layouts — **replace
them with the book's own art**. Never ship the sample art on a real
cover unless it truly fits the book.
