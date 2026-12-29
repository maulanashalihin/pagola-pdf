# Decorative recipes

> These are technique recipes, **not a house style**. Read `../craft.md` §0–1
> (anti-slop + art direction) first; use a recipe only when the content needs
> it. Some recipes (stamps, watermarks, gradients, frames) are legacy options
> — do not add them by default.

Decoration is a scalpel: one ornamental moment per page. Everything here is
CSS or local SVG, no external assets.

## 1. CSS ornament (lines + rotated diamond)

Used in menus and certificates:

```html
<div class="orn"><span class="ol"></span><span class="od"></span><span class="ol"></span></div>
```
```css
.orn { display: flex; align-items: center; justify-content: center; margin: 3.6mm 0 0; }
.orn .ol { width: 28mm; height: 1px; background: var(--line); }
.orn .od { width: 7px; height: 7px; background: var(--red);
           transform: rotate(45deg); margin: 0 4mm; }
```
On dark backgrounds use rose `#ffb3bc`/`#c99aa2` lines and a white diamond
(see `assets/ornament.svg` for a prebuilt version).

## 2. SVG assets and relative resolution

Assets live in `templates/assets/`:
- `cover-art.svg` — concentric arcs + orbit dots, sized for the right side
  of a title slide or poster (transparent, red/rose strokes).
- `ornament.svg` — hairline + diamond rule ornament (legacy).
- `seal.svg` — circular double-ring seal with a centre diamond for
  certificates.

```html
<img class="cover-art" src="assets/cover-art.svg" alt="">
```
```css
.slide.title-slide .cover-art {
  display: block; position: absolute; right: -14mm; bottom: 0;
  width: 175mm; opacity: 0.85;
}
```
`pagola render` writes the rendered HTML beside the template, so
`assets/...` resolves automatically. If you copy a template to another
folder, copy `assets/` beside it. Never use `file:///absolute` image paths
in shared templates.

For a decorative grid/pattern, use `repeating-linear-gradient` backgrounds
or inline SVG circles and lines — avoid `radial-gradient` patterns with
many colour stops.

## 3. Outlined watermark (`poster`)

```html
<div class="watermark">{{event.watermark}}</div>
```
```css
.watermark {
  position: absolute; right: 4mm; bottom: 26mm; line-height: 1;
  font-size: 148pt; font-weight: 800; letter-spacing: 2px;
  color: transparent;
  -webkit-text-stroke: 1.5px rgba(255, 255, 255, 0.30);
}
```
Place watermark and decorative art behind content; on posters the artwork
is reduced to `opacity: 0.22–0.30` so the info rows stay readable.

## 4. Gradient panels and covers

```css
/* Title slide */
.slide.title-slide { background: linear-gradient(118deg, #3d060f 0%, #7a0c1f 52%, #9b1029 100%); }
/* Poster */
.poster { background: linear-gradient(155deg, #9b1029 0%, #7a0c1f 48%, #4a0813 100%); }
/* Certificate page frame */
.page { background: linear-gradient(150deg, #3d060f 0%, #7a0c1f 55%, #8f0e22 100%); }
/* Closing CTA band (newsletter) */
.closing { background: linear-gradient(120deg, #7a0c1f 0%, #9b1029 100%); border-radius: 3px; }
```
Gradients are reserved for title slides, certificate frames, and one
closing band — never behind body text in data documents. Their text is
always white or rose, never ink. Book covers use the flat-field recipes in
`../book-cover.md`, not gradients.

## 5. Framed inner sheet (certificate)

Certificate paper is a cream sheet inset inside the burgundy page, with a
hairline inner frame and a 2px deep-red border content panel:

```css
.page { padding: 8mm; }
.sheet { border: 1px solid var(--line); height: 100%; padding: 18mm 16mm; }
```
Book covers do not use this framed look — use the four flat-field recipes
in `../book-cover.md`.

## 6. Kicker labels and red-bar section markers

Small uppercase labels are the cheapest, most reliable way to add editorial
structure:

```css
.kicker { font-size: 8.5pt; font-weight: 800; letter-spacing: 2.6px;
          text-transform: uppercase; color: var(--red); margin-bottom: 8px; }
/* or a bar prefix on slides / section tags */
.slide .kicker { border-left: 4px solid var(--red); padding-left: 5mm; }
```
Pair every kicker with a larger ink headline. Never let a kicker and the
headline share the same size/weight.

## 7. Background art placement hints

- Slides title: art anchored bottom-right, width 175mm, partially bleeding
  off the right edge (`right: -14mm`).
- Poster: background art at `right: 0; bottom: 14mm; width: 115mm; opacity: .22`
  plus outline watermark at bottom-right.
- Book cover: no ornament or frame — the layouts in `../covers/` carry
  the signature instead (a red rule, a disc, a red rail, or real art).
