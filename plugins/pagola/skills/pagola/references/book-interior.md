# Book interiors: the book playbook

A cover sells the book; the interior is the book. Real books are read,
not viewed: the text **flows** across pages, the page furniture repeats
quietly (running heads, folios), and the design gets out of the way. A
book whose every chapter is a fixed card — coloured kicker, rule, big
title, underline, drop cap, boxed quote, identical on every page — is a
slide deck printed on paper, not a book.

The tested layout lives in [`interiors/`](interiors/INDEX.md) —
`01-novel-prose` (`01-novel-front.html` + `01-novel-body.html`) with a
sample in `interiors/01-novel-sample.json`. The cover is a separate
deliverable: see [`book-cover.md`](book-cover.md).

## Workflow

### 1. Read the brief

- **Trim:** A5 148×210 mm by default (the `book` interior), same as the
  cover.
- **Kind:** novel / novella / short stories / narrative non-fiction /
  memoir. One layout covers all of them; the differences are the front
  matter and the density of back matter.
- **Extent:** a chapter must have enough text to live on the page. A
  real book chapter flows — 1,500–4,000 words for a novel; for a mini
  book, 400–700 words per chapter and 5–8 chapters gives a 15–24 page
  body. Never pad with empty lines to fill a page.
- **Front matter:** half-title, title page, imprint, epigraph (optional
  — use an excerpt if the book has no epigraph), contents.
- **Back matter:** historical/author's note, acknowledgements, about the
  author, colophon. Only what the book actually carries — never invent
  an ISBN, an award, a blurb or a review quote.

### 2. Build the book, in reading order

The finished PDF is **cover + front matter + body (+ back matter)**,
merged from separate renders:

1. **Cover** — from `covers/` (`book-cover.md`), rendered alone with
   `@page { margin: 0 }`, full bleed.
2. **Front matter** — `interiors/01-novel-front.html`: five unnumbered
   pages (half-title, title page, imprint, epigraph, contents), no
   printed page numbers, no running heads.
3. **Body** — `interiors/01-novel-body.html`: chapters + `back[]`.
   Rendered on its own so `counter(page)` starts at 1; folios and the
   contents agree.

Why separate renders: the engine (blood-browser 0.1.12) ignores
`counter-reset: page`, `break-before: right`/recto, and `string-set`;
separate files give clean numbering and keep the full-bleed cover
margin-free. The production commands, TOC two-pass and engine notes are
in [`interiors/INDEX.md`](interiors/INDEX.md).

### 3. Write the book as a book

Do the text work before the layout work:

- **Chapters flow.** Start each chapter on a fresh page with a deep
  sink, then let the prose run; a chapter ends where the text ends and
  the next opens on a new page. Do not break chapters into fixed
  one-page cards and do not box epigraphs or pull-quotes.
- **Front matter is quiet.** Half-title is the title alone; the title
  page is title, subtitle, author, publisher; the imprint sits at the
  foot of its page in small type (copyright line, fiction note, cover
  art credit, publisher); the epigraph page is one quote with its
  attribution; contents lists every chapter and back-matter heading with
  its body page number.
- **Back matter is generous.** A historical note that separates fact
  from invention (names, dates, what was dramatised), a colophon, an
  about-the-author. Keep the same measure and type.

### 4. Typography numbers (A5 148×210 mm)

**Page and margins**

| | Value |
|---|---|
| Margins | outer 17mm · inner 19mm · top 17mm · bottom 19mm (mirrored with `@page :left/:right`) |
| Text block | 112mm × 174mm (any page) |
| Measure | 60–70 characters at 10.5pt Georgia |
| Cover/bleed | full-bleed 148×210mm (separate render, `margin: 0`) |

**Body text** — Georgia 10.5pt, line-height 1.5 (15.75pt), colour
`#2c1e24` on white, `text-align: justify`, `hyphens: auto`. Paragraphs:
first-line indent 4.8mm, **no** margin between paragraphs; the first
paragraph of a chapter is not indented and carries a dark raised initial
(25pt, line-height 0.86). Do not put a coloured drop cap or coloured
body text in a book.

**Chapter opener** — starts 26mm below the top margin (deep sink): small
label 8pt Helvetica 700, uppercase, letter-spacing 2.6px, muted
`#6b5358`; title Georgia 700 19pt, line-height 1.22, ink `#1b1215`,
max-width 100mm; epigraph Georgia italic 9.5pt, line-height 1.5,
`#6b5358`, max-width 86mm, attribution 7.5pt tracked uppercase
`#8a7a76`, no rules or boxes anywhere.

**Running heads and folios** — running head 7.5pt Georgia italic,
`#6b5358`, in the top margin: book title verso (left pages), author
recto (right pages). Folio 9pt Georgia, `#2c1e24`, at the outer bottom
corner (left on verso, right on recto). Suppress both on body page 1.
The engine cannot suppress them on every chapter-opening page after
page 1; that is an accepted compromise, or drop the running heads and
keep folios only.

**Front matter** — half-title 21pt Georgia regular, centred at 58mm
from the top; title page title 31pt Georgia bold (max-width 82mm),
subtitle 11pt italic `#5f5553`, author 9.5pt Helvetica 700 uppercase
letter-spacing 2.8px, publisher at the foot 7.5pt tracked uppercase;
imprint 8pt Georgia `#5f5553` at the foot; epigraph 11.5pt italic
centred, attribution 7.5pt tracked uppercase; contents heading 17pt
Georgia bold, rows 10.5pt with 7.5pt tracked numbers and right-aligned
9.5pt page numbers. Front matter carries no folios.

**Colour** — one ink for the interior (`#1b1215` headings, `#2c1e24`
body, `#6b5358` muted labels, `#8a7a76` faint). No accent colour in the
interior; the cover holds the colour. Background stays white.

**Rhythm** — a page is mostly text: 28–33 lines; blank space lives at
the chapter opener sink and the end of a chapter, not between
paragraphs.

### 5. Look once, fix what matters

Rasterise the merged PDF (≈110 dpi) and **look** at: the title page, the
contents, every chapter opener, a mid-chapter page where prose crosses,
the last page, and the back matter. Re-check the TOC numbers against the
real pages. Score honestly against the rubric below; fix every blocking
problem and the two weakest scores; re-render once.

**Blocking (fail whatever else is good):**

- text outside the margins, clipped, or overflowing into the trim;
- visible slide-deck furniture: boxed quotes, coloured rules/kickers,
  per-chapter card layouts, centred decorated chapter banners;
- paragraph gaps instead of indents, or every page a fixed one-chapter
  card;
- blank/near-empty pages caused by fixed heights or `break-after`;
- contents page numbers that do not match the body pages, or a missing/
  extra page after the merge;
- invented copy, placeholder braces `{{…}}` in the render;
- text below 9pt or lines outside 55–75 characters.

**Score 1–10 each — aim for average 8+, no score under 7:**

1. **Book feel.** It reads like a printed book, not a template deck:
   prose flows, pages are mostly text, chapter openers are quiet.
2. **Typography.** Comfortable size and leading, 60–70 char lines, even
   colour, clean hyphenation and justification, indents instead of
   gaps, a restrained raised initial.
3. **Chapter opener.** Deep sink, small label, serif title, quiet
   epigraph — no boxes, rules, banners or accent colours; same on every
   chapter.
4. **Page architecture.** Running heads and outer folios consistent;
   suppressed on page 1; mirrored margins; nothing in the trim.
5. **Front matter.** Half-title, title page, imprint, epigraph and
   contents feel like a real book's opening pages — small type, plenty
   of silence, no decoration.
6. **Back matter & copy.** Historical/author notes grounded, no
   invented facts or labels; colophon/imprint honest; exact title,
   author, publisher.
7. **Rhythm & spacing.** 28–33 lines per page, paragraph indent 4.5–5mm,
   chapter sink 22–30mm, no orphan heading at a page foot, no
   widow line.
8. **Restraint.** One ink colour, at most two typefaces (Georgia +
   Helvetica for small labels), no decorative flourishes inside.
9. **Merge & navigation.** Cover, front, body order right; TOC page
   numbers match; page count = cover + front + body; no blank pages.
10. **Print readiness.** Pages exactly A5, margins ≥ 15mm, body ≥ 9pt,
    embedded system fonts, images (if any) ≥ 300 dpi.

**Common high-impact fixes:**

| Problem | Fix |
|---|---|
| Feels like a slide deck | Remove card furniture (rules, coloured kickers, boxed quotes); let chapters flow; switch to paragraph indents, no gaps |
| Text cramped / loose | Adjust leading (1.45–1.6) and measure (indent/margin) before changing size |
| Chapter page ends with only a title | Give the chapter more opening sink or start it on the next page with text pushed down; never leave a lone heading |
| Quote looks like a callout | Make it a quiet epigraph (9.5pt italic, muted, max 86mm, no border, small tracked attribution) |
| TOC numbers wrong | Recompute from the rendered body; body page 1 = body PDF page 1 |
| Chapter opener has running head | Accept it, or drop running heads and keep outer folios only |
| Half-empty pages | Add real content (a chapter is 400–700+ words); never stretch blocks with fixed heights |

## Anti-patterns (why AI books look like slides)

- One chapter = one page = one repeated card (kicker + rule + title +
  underline + drop cap + boxed quote), identical on every page.
- Big coloured headings, red rules, red drop caps, accent colours in
  running text — colour belongs on the cover.
- Boxed pull-quotes, callout cards, badges, corner ornaments, frames.
- Paragraph spacing (blank line between paragraphs) instead of
  first-line indents.
- Giant type or wide margins that leave 15 lines per page; tiny 8pt
  prose; more than two typefaces.
- No front matter (book starts at page 1 with Chapter 1), no imprint,
  no contents, no back matter.
- Fixed-height pages that create blank or half-empty pages; content
  forced to fit one page per chapter.
- Invented ISBNs, awards, blurbs or review quotes; placeholder braces
  left in the render.

## Files

- [`interiors/INDEX.md`](interiors/INDEX.md) — the interior layout,
  schema, build commands, engine notes.
- [`interiors/sheet.jpg`](interiors/sheet.jpg) — contact sheet: title page,
  contents, chapter opener, prose with running head, back matter.
- [`interiors/01-novel-front.html`](interiors/01-novel-front.html) —
  front matter template (half-title, title page, imprint, epigraph,
  contents).
- [`interiors/01-novel-body.html`](interiors/01-novel-body.html) — body
  template (flowing chapters + back matter).
- [`interiors/01-novel-sample.json`](interiors/01-novel-sample.json) —
  sample data that renders both files out of the box.
- [`book-cover.md`](book-cover.md) — cover playbook; the cover is made
  first and merged ahead of the front matter.
- [`engine-limits.md`](engine-limits.md) — engine capabilities and
  full-bleed cover recipe.
