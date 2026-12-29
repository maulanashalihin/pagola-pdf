# Book interior layouts

Book interiors that read like books, not slides. One tested reference,
`01-novel-prose`, split into two HTML files because front matter and body
must render separately (front matter carries no folios; the body starts
its page count at 1):

| # | Layout | Files | Mood | Best for |
|---|---|---|---|---|
| 01 | Novel Prose | [01-novel-front.html](01-novel-front.html) + [01-novel-body.html](01-novel-body.html) | quiet, literary, continuous | novels, novellas, short stories, narrative non-fiction, memoirs |

Look at [sheet.jpg](sheet.jpg) first (title page, contents, chapter opener,
prose with running head, back matter). The full method, numbers, rubric
and anti-patterns are in [../book-interior.md](../book-interior.md). The sample data
[01-novel-sample.json](01-novel-sample.json) renders both files out of
the box (adapt it; replace the text with the book's own).

## What the layout does

- **Front matter** (`01-novel-front.html`) — five unnumbered A5 pages:
  half-title, title page, imprint, epigraph, contents. All centred or
  quietly left-aligned on paper; no boxes, rules or accent colour.
- **Body** (`01-novel-body.html`) — chapters open on a new page with a
  deep 26mm sink: a small tracked uppercase label (`Chapter 1`; localize the label text, e.g. `Bab 1`, in the data), a 19pt
  serif title, a quiet italic epigraph, then justified 10.5pt prose with
  4.8mm first-line indents and no gap between paragraphs. A single dark
  raised initial marks the chapter's first paragraph. Prose flows across
  pages; chapters are never forced onto one page.
- **Page architecture** — mirrored A5 margins (17mm outer / 19mm inner,
  17mm top, 19mm bottom), running heads (book title verso, author
  recto, 7.5pt italic), outer folios (9pt serif), suppressed on body
  page 1. Back matter (`back[]`) opens on a new page with the same prose
  style.
- **Back matter** — an optional `back` array: historical note, author's
  note, about the author, colophon — whatever the book carries.

## Data schema

`01-novel-front.html`:

```json
{
  "book": { "title": "", "subtitle": "", "author": "", "publisher": "" },
  "front": {
    "imprint": ["line 1", "line 2", "…"],
    "epigraph": "…",
    "epigraph_attr": "…",
    "contents_title": "Contents"
  },
  "contents": [
    { "number": "Chapter 1", "title": "…", "page": "1" }
  ]
}
```

`01-novel-body.html`:

```json
{
  "book": { "title": "", "author": "" },
  "chapters": [
    { "number": "Chapter 1", "title": "…", "paragraphs": ["…", "…"],
      "quote": "…", "quote_attr": "…" }
  ],
  "back": [
    { "title": "Catatan Sejarah", "paragraphs": ["…", "…"] }
  ]
}
```

The two JSON objects can live in one project file; all keys are required
even when empty (`"back": []`, `""` for an unused text) because the
engine has no conditionals. `contents[].page` is the **body** PDF page
number; fill it after rendering the body (see below). If the book has no
epigraph, either use an excerpt from the book or delete the epigraph
`<section>` from the copy.

## Build (true full-bleed cover, front matter, body)

```bash
# 1. body first — its counter starts at 1, so folios and TOC agree
pagola render body.html --data data.json -o body.pdf

# 2. find where each chapter starts (body page number = PDF page)
PAGES=$(pdfinfo body.pdf | awk '/^Pages:/ {print $2}')
for p in $(seq 1 "$PAGES"); do
  pdftotext -f "$p" -l "$p" body.pdf - | grep -q "The River Beneath the City" && echo "$p"
done
# write those numbers into contents[].page, then render the front:

# 3. front matter and cover (the cover comes from ../covers/, rendered separately)
pagola render front.html --data data.json -o front.pdf
pagola render cover.html --data data.json -o cover.pdf

# 4. merge in reading order
pdfunite cover.pdf front.pdf body.pdf final.pdf
```

`front.pdf` has no margin boxes, so it contributes no page numbers;
`body.pdf` supplies 1…N; the cover is page 1 of the merged file but never
numbered. Keep the three files until the final `pdfunite` succeeds.

## Engine notes (blood-browser 0.1.12)

- **Works** — `@page :left` / `:right` with different margins and margin
  boxes, `@page :first { … { content: none } }`, mirrored margins,
  `break-before` / `break-after: page`, `::first-letter` raised initial,
  `hyphens: auto` with `text-align: justify`, system Georgia/Helvetica.
- **Do not rely on** — `string-set` (running head stays static; no
  per-chapter running titles), `break-before: right`/recto (no blank
  verso is inserted), `counter-reset: page` (hence the separate front and
  body renders), `@page :blank`.
- Chapter openers after the first one still show the running head
  because the engine cannot target every chapter-first page; if the
  book wants silence there, use folios only (delete the `@top-*`
  declarations) — that is a valid literary style too.
- A fixed-height `.sheet` of **170mm** fits the A5 content box (174mm)
  with slack; a taller block pushes blank pages.

## Customising

Copy the templates into the project (`front.html`, `body.html`), keep
the type relationships, and edit the content and CSS inside the project.
- Change trim by scaling the page margins and the 170mm sheet height
  with the paper.
- Non-fiction can reuse the same body: replace chapter epigraphs with
  section quotes (or make `quote` an empty string) and add back matter
  for notes, glossary or bibliography.
- Coloured drop caps, boxed quotes, kicker rules and per-chapter card
  layouts belong to magazines and slide decks — not here.
