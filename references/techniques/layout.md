# Layout recipes

> These are technique recipes, **not a house style**. Read `../craft.md` §0–1
> (anti-slop + art direction) first; use a recipe only when the content needs
> it. Some recipes (stamps, watermarks, gradients, frames) are legacy options
> — do not add them by default.

All snippets assume the shared tokens:

```css
:root {
  --ink: #1b1215; --body: #43323a; --muted: #7d626a; --faint: #a98b92;
  --line: #e7d5d9; --line-soft: #f1e4e7; --red: #c8102e; --deep: #7a0c1f;
  --tint: #fbf2f3;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
```

## 1. Page setup, runners, footers

```css
@page {
  margin: 15mm 16mm 17mm 16mm;
  @bottom-center {
    content: "Arus Nusantara  ·  Annual Report 2026  ·  Page " counter(page) " of " counter(pages);
    font-family: "Helvetica Neue", Arial, sans-serif;
    font-size: 7.5pt; letter-spacing: 0.4px; color: #a98b92;
  }
}
```
- Use literal colours inside `@bottom-*` (not `var()`).
- Put two-part footers with `@bottom-left` (title, italic serif) and
  `@bottom-right` (`counter(page)`), as in `book`; suppress on the cover
  with `@page :first { @bottom-left { content: none } @bottom-right { content: none } }`.
- Template paper hint: `<!-- pagola:paper 297mm 210mm -->`; full-bleed
  documents set `@page { size: 297mm 210mm; margin: 0; }`.

## 2. Masthead: red mark + double ink rule

```html
<div class="mast">
  <div class="brand"><span class="mark"></span><span class="bname">{{company.name}}</span></div>
  <div class="doc">Annual Report · <b>FY {{period.year}}</b></div>
</div>
```
```css
.mast { display: flex; justify-content: space-between; align-items: flex-end;
        padding-bottom: 11px; border-bottom: 5px double var(--ink); }
.mast .brand { display: flex; align-items: center; }
.mast .mark { flex: none; width: 10px; height: 10px; background: var(--red); margin-right: 10px; }
.mast .bname { font-size: 11pt; font-weight: 800; letter-spacing: 2.2px;
               text-transform: uppercase; color: var(--ink); }
.mast .doc { font-size: 8pt; font-weight: 700; letter-spacing: 2px;
             text-transform: uppercase; color: var(--muted); text-align: right; }
.mast .doc b { color: var(--red); }
```
Variations: quotation replaces this with a dark ink banner (`padding: 19px
24px; border-bottom: 4px solid var(--red)`) holding the company on the left
and `QUOTATION` + number on the right.

## 3. Two-column flex body (no `gap`)

```html
<div class="cols">
  <div class="main">…</div>
  <div class="side">…</div>
</div>
```
```css
.cols { display: flex; margin-top: 18px; }
.main { flex: 1; padding-right: 22px; }
.side { width: 60mm; flex: none; background: var(--tint);
        border-top: 3px solid var(--red); padding: 14px 15px 16px 15px; }
```
For a dark magazine sidebar that stretches with the taller column and pins
its quote to the bottom:

```css
.sidebar { width: 59mm; flex: none; background: var(--ink); color: #fff;
           padding: 14px 15px 15px 15px; display: flex; flex-direction: column; }
.sb-quote { margin-top: auto; padding-top: 18px; }
```

## 4. Section breaks and keep rules

```css
h2 { font-size: 13.5pt; font-weight: 800; color: var(--ink);
     border-bottom: 1px solid var(--line); padding-bottom: 7px;
     margin: 18px 0 11px 0; break-after: avoid; }
h2 .no { color: var(--red); margin-right: 10px; }
h2.break-before { break-before: page; margin-top: 0; }
.avoid-break { break-inside: avoid; }
table.data tr { break-inside: avoid; }
```
- Prefer putting `break-before: page` on the heading itself rather than an
  empty `<div class="page-break">` (an empty break element can create a
  blank page when the previous page ends exactly at the margin).
- Apply `break-inside: avoid` to callouts, signature blocks, cards, quotes,
  chart boxes, and table rows.

## 5. Numbered lists without `<ol>` markers

Engine-safe custom numbering using `{{@index}}` plus absolute markers:

```html
<ol class="terms">{{#each terms}}<li><span class="tn">{{@index}}</span>{{.}}</li>{{/each}}</ol>
```
```css
ol.terms { list-style: none; }
ol.terms li { position: relative; padding-left: 26px; margin-bottom: 5px;
              font-size: 9.3pt; line-height: 1.55; }
ol.terms li .tn { position: absolute; left: 0; top: 0; font-weight: 800;
                  color: var(--red); font-size: 9pt; }
```
For dash bullets on nested loops:

```css
ul.jb { list-style: none; }
ul.jb li { position: relative; padding-left: 14px; margin-bottom: 4px; }
ul.jb li::before { content: "—"; position: absolute; left: 0; top: 0;
                   color: var(--red); font-weight: 800; }
```

## 6. Signature blocks and sign-off lines

```html
<div class="signatures">
  <div class="sig"><div class="stag">Prepared by</div>
    <div class="sline"><div class="sname">{{issuer.name}}</div>
    <div class="srole">{{issuer.title}}</div></div></div>
  <div class="sig">…</div>
</div>
```
```css
.signatures { display: flex; justify-content: space-between; margin-top: 22px; }
.sig { width: 76mm; }
.sig .stag { font-size: 7.5pt; font-weight: 700; letter-spacing: 1.6px;
             text-transform: uppercase; color: var(--faint); height: 32px; }
.sig .sline { border-top: 1px solid var(--muted); margin-top: 0; padding-top: 7px; }
.sig .sname { font-size: 11pt; font-weight: 800; color: var(--ink); }
.sig .srole { font-size: 8.5pt; color: var(--muted); }
```
- The fixed-height `.stag` keeps both signature rules on the same baseline
  even when one label wraps onto two lines.
- Classic letters use a serif sign-off with a 62mm rule and a 20mm gap for
  the wet signature (`letter`).

## 7. Dotted-leader rows (menus, price lists)

```html
<div class="item">
  <div class="iline"><span class="iname">Smoked fish tartare</span>
    <span class="dots"></span><span class="price">85</span></div>
  <div class="idesc">Line-caught mackerel, coconut, torch ginger</div>
</div>
```
```css
.iline { display: flex; align-items: baseline; }
.iname { font-family: Georgia, "Times New Roman", serif; font-size: 12.5pt;
         font-weight: 700; color: var(--ink); }
.dots { flex: 1; border-bottom: 1px dotted #c4aa9d; margin: 0 3mm 2px 3mm; }
.price { font-size: 11pt; font-weight: 800; color: var(--red); white-space: nowrap; }
.idesc { font-family: Georgia, "Times New Roman", serif; font-size: 9.3pt;
         font-style: italic; color: var(--muted); margin-top: 0.4mm; }
```

## 8. Full-bleed frames and fixed-height sheets

Certificate (A4 landscape) — nested fixed heights, all `box-sizing: border-box`:

```css
@page { size: 297mm 210mm; margin: 0; }
.page { width: 297mm; height: 210mm; padding: 9mm;
        background: linear-gradient(150deg, #3d060f 0%, #7a0c1f 55%, #8f0e22 100%); }
.sheet { width: 100%; height: 100%; background: #fbf6ee; padding: 3mm; }
.frame { width: 100%; height: 100%; border: 1px solid #d2b2a8; padding: 2mm; }
.inner { width: 100%; height: 100%; border: 2px solid var(--deep);
         padding: 12mm 18mm 9mm 18mm; text-align: center; }
```
Menu — single sheet with a minimum height so the cream paper fills the page:

```css
@page { margin: 0; }
.sheet { width: 210mm; min-height: 297mm; background: #fbf6ee;
         padding: 12mm 20mm 10mm 20mm; }
```

## 9. Drop cap and centered pull-quote

```css
.chapter p:first-of-type::first-letter {
  font-size: 27pt; font-weight: 700; color: var(--red); line-height: 0.95;
}
.chapter .quote { margin-top: 4mm; padding: 5mm 5mm 3mm 5mm;
                  border-top: 1px solid var(--line); border-bottom: 1px solid var(--line);
                  text-align: center; break-inside: avoid; }
.chapter .quote::before { content: "“"; display: block; font-size: 22pt;
                          line-height: 0.8; color: var(--red); margin-bottom: 1.5mm; }
```
For a newsletter lead paragraph, use the same `::first-letter` on the first
`p` at 30pt with `line-height: 0.9`. Justify reading text with
`text-align: justify; hyphens: auto;`.

## 10. Sticky footer with flex column

Used by the A3 poster and A4 infographic layouts; the outer box has a
fixed height, content stacks, and the footer is pushed to the bottom with
`margin-top: auto`:

```css
.poster { width: 297mm; height: 418mm; padding: 20mm 22mm 16mm 22mm;
          background: linear-gradient(155deg, #9b1029 0%, #7a0c1f 48%, #4a0813 100%);
          display: flex; flex-direction: column; }
.foot { margin-top: auto; position: relative; border-top: 1px solid rgba(255,255,255,0.28);
        padding-top: 7mm; display: flex; justify-content: space-between; align-items: center; }
```

## 11. Signature timeline layout (Gantt)

See `data-viz.md` section 5; layout uses a fixed name column (46mm), a flex
track with `margin: 0 12px`, and a right-aligned period column (26mm).
