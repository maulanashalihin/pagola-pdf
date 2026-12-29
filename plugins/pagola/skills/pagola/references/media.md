# Art & media shelf

Artwork is what separates an industry-standard book cover or event poster
from a typographic exercise; for an infographic, real verified data is the
primary asset and optional art supports it. Not every cover or poster needs
a photograph — literary, classic, children's, how-to and essay books often
want **illustration**. Get the artwork from one of these places, in this
order:

1. **The user's own image** (author photo, brand art, archival shot,
   commissioned illustration, event artwork).
2. **Generate it** if you have an image-generation tool — illustration or
   photographic still-life, made for this cover/poster (§3).
3. **Search a free stock photo** — workflow and shelf below (§1–2).
4. **An open-license or public-domain illustration** (§5).
5. **Procedural art** (CSS/SVG/script) as the last resort (§4).

Never use watermarked previews, brand logos, celebrities, or invented
URLs. Record the source (prompt, or stock site + photo id/URL) in the
delivery message. For infographics, cite the real data source instead of
inventing numbers; use illustrations only when they clarify the story.

## 1. Find a photo (search workflow)

Do this instead of waiting for a photo to appear on the shelf.

1. **Write the shot list from the cover or poster brief.** One line:
   subject + setting + light/mood + where the title will sit. Decide the
   layout first, because it dictates the calm zone:
   - cover top zone → 01 Title Zone, 04 Top Art Band, 05 Gallery Plate;
   - cover bottom zone → 02 Scrim, 03 Ink Band;
   - cover centered → 06 Arch;
   - poster 01 Full-Bleed Scrim → subject in the upper half, lower third
     calm/dark; poster 02 Band → calibrated crop in the upper ~55%;
     poster 03 Art Window → landscape-friendly plate; poster 04 Split →
     tall subject in the right strip.
   Example: *"person in a dark suit, seen from behind, floor-to-ceiling
   window, city skyline at dusk, calm cream space at the top."*
2. **Turn it into 3–5 concrete queries.** Nouns first, mood second, no
   punctuation: `businessman window city night`, `man suit looking at
   skyline`, `executive silhouette office window`, `quiet confidence
   portrait`, `red door cream wall`. Vary the nouns (job title vs. object
   vs. place) when a query returns nothing good.
3. **Search portrait-first.** Use the site's own search or your web-search
   tool, with a portrait filter:

   | Site | Search URL pattern | Portrait filter |
   |---|---|---|
   | Pexels | `https://www.pexels.com/search/<query>/` | `?orientation=portrait` |
   | Unsplash | `https://unsplash.com/s/photos/<query>` | `?orientation=portrait` |
   | Pixabay | `https://pixabay.com/images/search/<query>/` | `?orientation=vertical` |
   | Openverse | `https://openverse.org/search/image?q=<query>` | filter "Tall" |

**Search with `blood-browser` (already installed with Pagola):** you do
not need a separate browser. `blood-browser` opens the stock search page
and returns its links as JSON — photo pages include their alt description:

```bash
# 1) photo-page links + descriptions for a portrait query (Pexels works well)
blood-browser links "https://www.pexels.com/search/<query>/?orientation=portrait" --json

# keep entries whose "url" contains /photo/; the trailing number is the photo id,
# the "text" field is the photo description (useful for the shortlist)

# 2) optional: see the results page as a full-page screenshot
blood-browser screenshot "https://www.pexels.com/search/<query>/?orientation=portrait" \
  -o /tmp/search.png --full-page

# 3) inspect the chosen photo page (licence line, dimensions)
blood-browser text "https://www.pexels.com/photo/<slug>-<id>/"

# 4) download full size into assets/
curl -fsSL -o assets/photo.jpg \
  "https://images.pexels.com/photos/<id>/pexels-photo-<id>.jpeg?auto=compress&cs=tinysrgb&w=2400"
```

Use the same `links` / `screenshot` / `text` commands on other stock sites;
on Unsplash and Pixabay the grid is drawn by script, so `links` may return
mostly search links — use `screenshot --full-page` to look or open the
chosen photo page with `text`.

4. **Scan candidates and shortlist 3–5** by eye. Judge each against the
   shot list: is the subject clear, is there a calm zone where the layout
   puts type, is the mood right? Open the photo page to check.
5. **Check before download:**
   - **Licence** on the photo page: free for commercial use, and whether
     attribution is required (CC BY needs a credit; skip if you cannot
     print one unless the user agrees).
   - **No** brand logos, watermarks, signatures, celebrities, or a
     recognisable person who is not the author.
   - **Resolution:** at least 1200×1800 px for an A5 cover PDF;
     1748×2480 px (300 dpi) for an A5 print cover; for an A3 poster use at
     least 2000 px on the short side and 3508×4961 px (300 dpi) for print.
     Check the page's stated dimensions, not the preview thumbnail.
6. **Download full size into `assets/`**, never hotlink:

   ```bash
   # Pexels — the <id> is the number in the photo page URL
   curl -fsSL -o assets/photo.jpg \
     "https://images.pexels.com/photos/<id>/pexels-photo-<id>.jpeg?auto=compress&cs=tinysrgb&w=2400"
   ```

   On Unsplash/Pixabay use their download button (or the download URL on
   the photo page). Verify the file is an image of the expected size
   (`file assets/photo.jpg` or open it).
7. **Record the source** — site, photo page URL, photo id, licence — for
   your delivery message. Never present a stock person as the author.
8. **If nothing fits after two sites:** change queries (mood/object, not
   job title), then generate the art (§3), then ask the user for their
   photo. Do not settle for a weak photo just to finish.

Video footage is for motion pieces, not print covers. If footage is the
only asset, pause on a clean frame, save it as a still (at least 1080p),
and treat it like any other photo.

## 2. Stock photo shelf (Pexels — ready to use)

Look at [media-sheet.jpg](media-sheet.jpg) and pick by eye. Download with
the command above (`w=2400`), keep the source URL in your notes. All
photos on Pexels are free to use; no attribution required.

| # | Photo | Shows | Mood | Source |
|---|---|---|---|---|
| 1 | 8572125 | Man in black suit at an office window over skyscrapers | ambition, solitude, business | https://www.pexels.com/photo/man-in-black-suit-standing-beside-window-and-looking-at-skyscrapers-8572125/ |
| 2 | 4963352 | Young professional in a suit on a city street | bright, urban, early-career | https://www.pexels.com/photo/businessman-in-a-suit-in-city-4963352/ |
| 3 | 4470686 | Confident man in blazer walking past a brick wall | bold, street, confidence | https://www.pexels.com/photo/confident-businessman-in-suit-walking-on-street-4470686/ |
| 4 | 13801476 | Businessman in suit on a sunny city street (portrait) | warmth, everyday work | https://www.pexels.com/photo/businessman-in-suit-on-city-street-13801476/ |
| 5 | 20064375 | River through a city at dusk, reflections | calm, city, water | https://www.pexels.com/photo/river-through-the-city-at-dusk-20064375/ |
| 6 | 19101678 | Old-town river at dusk, historic buildings | travel, heritage | https://www.pexels.com/photo/river-in-a-city-at-dusk-19101678/ |
| 7 | 6630320 | Lone tree in a misty lake at sunrise | calm, nature, reflection | https://www.pexels.com/photo/tree-on-the-lake-6630320/ |
| 8 | 5392095 | Misty lake at dawn with forest reflection | stillness, retreat | https://www.pexels.com/photo/silhouette-of-trees-near-a-lake-5392095/ |
| 9 | 40011581 | Open book on a wooden desk in warm light (portrait) | craft, reading, warm | https://www.pexels.com/photo/sunlit-open-book-on-wooden-desk-in-warm-light-40011581/ |
| 10 | 41762784 | Study desk with books and warm lamp light | study, ideas, evening | https://www.pexels.com/photo/cozy-study-desk-with-books-and-warm-lighting-41762784/ |
| 11 | 30182768 | White chess knight on a minimalist board | calm, strategy, minimal | https://www.pexels.com/photo/elegant-white-chess-knight-on-minimalist-board-30182768/ |
| 12 | 41580825 | Black chess king and pawns in moody studio light | power, strategy, dramatic | https://www.pexels.com/photo/black-chess-king-and-pawns-in-moody-studio-setup-41580825/ |
| 13 | 39079120 | Red wooden door on a white wall with a lantern | bold, choice, conceptual | https://www.pexels.com/photo/red-wooden-door-on-white-wall-with-lantern-39079120/ |
| 14 | 19249005 | Silhouette of a man in a suit on a city street | solitude, city, urban | https://www.pexels.com/photo/back-view-of-a-man-standing-on-the-street-in-city-19249005/ |
| 15 | 36424093 | City skyline at dusk reflected in calm water | calm, city, dusk | https://www.pexels.com/photo/city-skyline-at-dusk-reflected-in-calm-water-36424093/ |
| 16 | 32531984 | Red door on a minimalist urban wall | minimal, vivid, doorway | https://www.pexels.com/photo/red-door-on-minimalist-urban-wall-32531984/ |

Download URL pattern (use the id from the table):
`https://images.pexels.com/photos/<id>/pexels-photo-<id>.jpeg?auto=compress&cs=tinysrgb&w=2400`

## Other free stock sources

When Pexels has nothing that fits, these are worth a look. Always check
the licence on the photo's page before use; record the source URL.

| Source | Licence | Good for | Notes |
|---|---|---|---|
| [Pexels](https://www.pexels.com) | Pexels License | people, city, nature, work | Free, no attribution; the shelf above is from here |
| [Unsplash](https://unsplash.com) | Unsplash License | editorial, travel, moody landscapes | Free, no attribution; strong art-directed photos |
| [Pixabay](https://pixabay.com) | Pixabay Content License | objects, textures, backgrounds | Free, no attribution |
| [StockSnap.io](https://stocksnap.io) | CC0 | clean lifestyle, business | Free, no attribution |
| [Burst (Shopify)](https://www.shopify.com/stock-photos) | Shopify free licence | commerce, products, store owners | Free, no attribution |
| [Kaboompics](https://kaboompics.com) | Kaboompics licence | interiors, desk, minimal still life | Free; check per-photo restrictions |
| [Openverse](https://openverse.org) | varies (CC0–CC BY) | broad search across open collections | Check each licence; CC BY needs credit |
| [Wikimedia Commons](https://commons.wikimedia.org) | varies (public domain / CC) | historical, documentary, places | Check each licence; credit when required |

Skip sources that demand attribution you cannot put on a book cover or
poster unless the user agrees to print the credit, and never use
watermarked previews from any stock site. For an author portrait, use the
author's own photograph — never a stock face.

## 3. Generate the art

Ask for **2:3 portrait artwork, no text, no letters, no watermark, one
calm negative zone for a title** (top third, left half, or bottom band),
and a limited palette that matches the chosen cover/poster layout. For a
poster, ask for the calm zone where that layout puts the type (bottom
third for 01 Scrim, upper two-thirds subject for 02 Band, landscape plate
for 03 Art Window, tall right-strip subject for 04 Split Column). Save to
`assets/art.jpg` and inspect it: faces, hands, and lettering artifacts
are the usual giveaways — regenerate or pick another direction if it
fails.

Five proven directions (swap the subject, keep the structure):

**Editorial illustration (the "Title Zone" / layout 01 look)**
> Vertical book cover artwork, no text, no letters, no watermark. Modern
> editorial illustration with flat shapes and subtle paper grain: a
> confident figure in an impeccably tailored dark suit seen from behind,
> standing at a floor-to-ceiling office window overlooking a city skyline
> at dusk. Deep ink and warm cream palette with one blood-red accent.
> Large quiet cream negative space in the upper half reserved for a
> book title. Restrained, New Yorker / Penguin editorial style.

**Still life (business / ideas / layouts 03–04)**
> Vertical book cover photography artwork, no text, no letters, no
> watermark. High-end minimalist still life: a polished brass chess king
> beside a folded cream silk pocket square on deep oxblood leather,
> dramatic soft side light, rich shadows, warm film grain. Large empty
> burgundy negative space at the top for a book title. Luxury business
> book aesthetic, medium format look.

**Conceptual space (literary / layouts 02, 06)**
> Vertical conceptual book cover artwork, no text, no letters, no
> watermark. Surreal minimalist photograph: a single tall vermilion red
> doorway standing alone in a warm cream space, soft long shadow, a dark
> tailored coat on a hook inside the doorway. Generous negative space on
> the left side for a book title, subtle film grain. Quiet, confident,
> contemporary literary cover art.

**Duotone portrait (memoir / layouts 01, 02)**
> Vertical book cover portrait, no text, no watermark. Editorial
> low-key photograph of a person in a tailored suit looking slightly
> away, rendered as a two-colour duotone (deep ink shadows, warm cream
> highlights), strong rim light, clean dark background, calm space at
> the top for a title. Magazine cover quality, 85 mm lens feel.

**Atmospheric landscape / architecture (layouts 04, 06)**
> Vertical book cover photograph, no text, no watermark. A quiet river
> bending through a stone city at dawn, mist over the water, muted ink
> and cream palette with a single warm red light reflecting on the
> surface; generous empty sky at the top for a title. Calm, cinematic,
> medium format quality.

## 4. Procedural art (no photo, no generator)

If neither a photo nor an image generator is available, draw an abstract
artwork in CSS/SVG (discs, arcs, bands, a giant numeral, grain) and use
it as the cover/poster art layer — but a cover or poster with no real art
is a last resort, not the default. For procedural raster art, a small
script works too; save the result in `assets/` like any other art.

## 5. Illustration sources

For illustrated covers or posters, first try **generating an original
illustration** (§3, "Editorial illustration" prompt — it gives a light,
quiet title zone by design) or the user's commissioned art. When you need ready-made
illustration or classic art, these libraries are free and their licences
are clear. Check the item page and record the source either way.

### Modern illustration libraries

| Source | Licence | Style | Notes |
|---|---|---|---|
| [unDraw](https://undraw.co) | free, personal + commercial, no attribution | flat vector people/scenes, recolourable | Change the accent colour to the book's palette; avoid stock "corporate" look by cropping tight and pairing with editorial type |
| [Humaaans](https://www.humaaans.com) | CC0 | mix-and-match vector people | Build one figure; download SVG/PNG |
| [Open Peeps](https://www.openpeeps.com) | CC0 | hand-drawn vector people, many poses | Good for warm, human covers |
| [Open Doodles](https://opendoodles.com) | free, no credit needed | loose sketchy doodles | Playful, essay, zine |
| [Openclipart](https://openclipart.org) | public domain (check item) | generic vector clipart | Quality varies; use only with heavy art direction |
| [Storyset](https://storyset.com) | free with attribution | flat vector scenes | Only if a credit can be printed or the user agrees |

### Public-domain art & vintage illustration archives

| Source | Licence | Good for | Notes |
|---|---|---|---|
| [The Met Open Access](https://www.metmuseum.org/art/collection/search?showOnly=openAccess) | CC0 for Open Access works | paintings, prints, classical art | Filter "Open Access"; download the full image |
| [Smithsonian Open Access](https://www.si.edu/openaccess) | CC0 | history, science, portraits, objects | Large archive; filter CC0 |
| [Art Institute of Chicago](https://www.artic.edu/collection) | CC0 for public-domain images | paintings, drawings, design | Check the "Open Access" badge |
| [Rijksmuseum](https://www.rijksmuseum.nl/en/rijksstudio) | public domain for 2D works | Dutch Golden Age, prints, drawings | Download high-res; check the item page |
| [NYPL Digital Collections](https://digitalcollections.nypl.org) | public domain items marked | maps, posters, illustration, photographs | Filter "Public Domain" |
| [Rawpixel](https://www.rawpixel.com) | CC0 / public domain collections | vintage illustrations, botanicals, artwork | Download the public-domain file |
| [Old Book Illustrations](https://www.oldbookillustrations.com) | public domain (check page) | 19th-century engravings, literary plates | Perfect for classic/literary covers |
| [Biodiversity Heritage Library](https://www.flickr.com/photos/biodivlibrary/) | public domain | botanical and natural-history plates | Amazing for nature/essay covers |
| [Wikimedia Commons](https://commons.wikimedia.org) | varies (PD / CC) | everything, especially historical | Check the licence and credit CC BY |
| [Openverse](https://openverse.org) | varies (CC0–CC BY) | cross-collection search | Check each item |

### Using illustration in the cover layouts

- **01 Title Zone** — full-bleed illustration with a quiet light top
  (the reference art itself is an illustration).
- **04 Top Art Band / 05 Gallery Plate** — illustration in a rectangular
  window or inset plate on paper.
- **06 Arch** — a centered illustration cropped in the arch on paper.
- **02 Scrim** — busy/dark illustration with the bottom gradient scrim.

Keep the title out of the illustration's busy detail; if the illustration
has no calm zone, use a cover layout with a solid band (02/03/04) or the
poster 02 Band layout. For a
transparent cut-out illustration, place it on a flat field (cream/ink) and
put the title above or below. **Animated / video illustration is not for
print** — pause on a clean frame or use the static still.

## 6. Slide imagery (16:9 decks)

A deck uses the same source order — the user's own images, generated art,
free stock, public-domain illustration — and the same search workflow as
§1, but the jobs are landscape slides, not a single cover. Use this shelf
with [`slides.md`](slides.md), the `pagola deck` playbook.

- **Shot list per deck first.** 2–4 strong images for a normal business
  deck, or a coherent set of 2–4 for an `image-grid`. Give each image a
  job: cover mood, human proof (`image-split`), place/product
  (`image-grid`), emotional close (`image-full`). If an image is only
  decoration, drop it.
- **Search landscape.** Add the orientation filter to the stock search:
  Pexels `?orientation=landscape`, Unsplash `?orientation=landscape`,
  Pixabay `?orientation=horizontal`, Openverse "Wide". Use
  `blood-browser links "<search URL>" --json` and keep `/photo/` entries,
  or `blood-browser screenshot "<search URL>" -o /tmp/search.png --full-page`
  on script-drawn grids. Inspect the chosen photo page with
  `blood-browser text "<photo URL>"` for licence and dimensions.
- **Resolution for 16:9 slides:** at least **2000 px on the long side**
  (2400×1350 or larger ideal) so full-bleed and half-page crops stay sharp
  in the PDF. Landscape 3:2 or 16:9 originals crop cleanly; portrait
  originals can work in `image-split`'s tall half-panel if the subject is
  centred.
- **Calm zones for type:**
  - `cover` + `image-full` — a dark or quiet area on the **left** (cover
    scrim) or **bottom** (image-full scrim). Titles sit there; avoid busy
    faces or key objects under the title.
  - `image-split` — one clear subject in a vertical half; tune `focus`
    (`"center 40%"`, `"center 30%"`) after rendering.
  - `image-grid` — 2–4 images with similar light, palette and treatment;
    crop all to the same box, keep captions short.
- **Download and store** beside the deck JSON:
  `assets/hero.jpg`, `assets/split-warehouse.jpg`, … and a
  `SOURCES.md` with site, photo page URL, photo id, photographer and
  licence. Pexels/Unsplash photos are free without attribution; still
  record the source. CC BY or other licences need a printed credit or
  should be skipped.
- **Do not use** watermarked previews, brand logos, celebrities, or a
  recognisable stock person as a named real employee/officer. Stock photos
  are illustrative — say so in the caption/note or delivery message.
- **In the deck JSON** point `image` / `images[].src` at those relative
  files (`"image": "assets/hero.jpg"`) and steer the crop with `focus`.
  The generated deck uses `background-size: cover`; check the crop in the
  rendered PDF, never by URL alone.

Charts, flowcharts, matrices and Gantt diagrams are drawn by `pagola deck`
as inline SVG from numbers — they need **no stock images**. Do not put a
stock photo behind a chart to fill space.

## Art rules (all sources)

- 2:3 portrait for covers; for posters match the layout crop (portrait or
  landscape panel). At least **1200×1800 px** for an A5 PDF; **1748×2480 px**
  (300 dpi at A5) for print; **2000 px short side** minimum and
  **3508×4961 px** (300 dpi) for A3 poster print. Never a small or heavily
  compressed file. (Sample art in `references/covers/assets/` is 832×1248
  and in `references/posters/assets/` is 2200 px long side — screen/PDF
  proof only; replace or download full size for print.)
- One clear subject and **one calm zone** where the layout puts type.
- No text in the art — typography is HTML.
- No busy detail under a title; no low-contrast text on a busy photo.
- Palette: at most 2 dominant colours + 1 accent, matching the layout.
- Use the art at the proper aspect: `background-size: cover` plus a
  chosen `background-position`; verify nothing important is cropped.
