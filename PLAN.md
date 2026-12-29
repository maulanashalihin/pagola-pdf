# PLAN: blood-pdf

> Historical research document (pre-0.10.0). The product is now **Pagola**; references to `blood-pdf` below are the former name.

Plan document (draft for confirmation — the goal and definition of done below
are only frozen once the owner approves the approach and the decisions in
Section 8). Research date: 28 December 2026. Prior benchmark findings: `RESEARCH.md`.

## 0. Recommended approach (summary)

**Bediz-first, Blood core.** Build `blood-pdf` as a document + layout layer on
top of Bediz's Canvas-2D `PDFDocument` (a 2D engine written in Blood): Blood
itself draws arbitrarily, Bediz handles writing the PDF (native vectors,
multi-page, annotations, image embedding, even PDF/A). Validate first via the
Node package `@code-a-man/bediz` (fastest path to prove its API), then move the
core to pure Blood following ecosystem distribution patterns (git-tagged
packages like BloodHeroUI, single binary like fondasi-blood).

Main reason: Bediz is the only Blood product that has already proven a real
Blood-graphics → PDF path (upstream `pdf` suite 31/31 passing, including pages,
annotations, and PDF/A metadata), so blood-pdf does not start from zero and
does not need to embed a foreign engine (WeasyPrint/Chromium/MuPDF) on day one.

## 1. Goal and definition of done

**Goal:** blood-pdf becomes the PDF generator of the Blood ecosystem — a
library + CLI for creating business documents (reports, invoices,
certificates, cards) that are beautiful, multi-page, deterministic, and usable
from Blood, Node, and (later) web/mobile.

**Definition of done for the MVP** (measured on this machine, not a forever promise):

1. One command regenerates the exact 2026 financial report dataset from
   `RESEARCH.md` (PT Arus Nusantara Tbk, 3 A4 pages).
2. Its visual contact sheet is not inferior to the WeasyPrint/PyMuPDF baseline
   in `RESEARCH.md` (no missing, overlapping, or clipped text).
3. PDF metadata is correct: `/Producer` reads blood-pdf, title/author are set,
   page count is correct (the forensic lesson from the friend's file: generator
   identity must never be untraceable).
4. `blood check` + `blood test` green, including per-page golden tests.
5. README + AGENTS.md for agents (ecosystem convention: blood-native and
   fondasi both ship agent instructions inside the repo).

## 2. Research findings on the attached products

| Product | What it is | Direct relevance to blood-pdf | Maturity / license |
|---|---|---|---|
| blood-lang.org (Blood, Anomaly) | Compiled language: memory-safe with no GC, typed effects (`needs {}`), model checking, native UI (`pkg/ui`), compiles to native & WASM. **Early pre-alpha**, crypto/TLS unaudited. | Its home language. Usable features: effects for declared font/file I/O, property tests for the generator, `@derive` for JSON data binding. | Pre-alpha; version pinning mandatory (siblings pin 0.0.23–0.0.25, with version fragmentation). |
| bediz (code-a-man) | 2D graphics engine written in Blood; Canvas 2D API in Node (`@code-a-man/bediz`); font registration, text measurement (CoreText on macOS, HarfBuzz+Fribidi on Linux), paths/gradients/patterns/clip, SVG loading, PNG/JPEG/WebP/AVIF/GIF encoding, **and multi-page `PDFDocument`**. | **The main anchor.** `PDFDocument` supports: `beginPage(w,h)` Canvas ctx, `endPage()`, metadata (Unicode title/author), transform-aware link/destination annotations, image embedding + SMask, `compressionLevel`, `rasterDPI`, and a `pdfa: true` mode (OutputIntent + XMP). blood-pdf's roadmap = a layout layer over this API. | Very young: 7 commits, v0.0.2, 37 stars. MPL-2.0 (separate application files may keep their own license; modifications to Bediz files must be open-sourced). Recorded limits: text layout and encoded bytes can differ across platforms; SVG text conversion handles a restricted element set. |
| BloodJS (aperturerobotics) | A JavaScript engine written entirely in Blood: confined isolates, host functions, limits (steps/memory/timeout), session snapshots. | The architectural pattern to copy ("engine in Blood + thin host"). Added value in a late phase: untrusted user/agent JS templates can run isolated with blood-pdf drawing host functions. | Active (206 commits), public API may still change; pure Blood with no C dependencies. |
| blood-native (erkamyaman) | iOS/Android apps in Blood via Expo (React Native Fabric) or Plasma standalone (Blood computes layout, platform hosts draw). | A mobile distribution precedent: the by-name native module pattern (`v.call("power", …)`) is the entry point for blood-pdf on mobile (on-device generate/share via UIKit/Android hosts) if needed later. Plasma is also precedent for "Blood computes layout, platform measures text" — analogous to Blood computing layout while Bediz measures/draws. | Early alpha (created 24 Dec 2026), MIT, 447 stars. Not affiliated with Anomaly/Expo. |
| BloodHeroUI (Porabuild) | 74 UI components on Blood's `pkg/ui` (macOS/Win/Linux/web), live OKLCH themes, 245 Lucide icons, **headless deterministic capture** (replay input → PNG/contact strip/60fps clip). | Not a PDF generator, but two things carry over: (a) its deterministic visual-QA pattern for blood-pdf regression tests (borrow the contact-strip idea), (b) its distribution pattern: git-tagged Blood packages (`packages/core`, `theme`, `components`) + `llms.txt` for agents. Its OKLCH theme tokens can inspire document style tokens. | v0.1.6, Apache-2.0, 91 stars. |
| fondasi-blood (maulanashalihin) | Production-shaped web starter in Blood: one ~3.9 MB static binary, SQLite via FFI shim amalgamation, `html.Buffer` escape-by-construction templates, WorkerLane, 74 tests + coverage gate, prompt-based deploys. | The proven product shape in the owner's hands: declared effects (`needs { Shim }`), escape-by-construction builders, `scripts/dev.sh` lifecycle, and the "FFI shim + vendored C" pattern if a C library is ever needed. A blood-pdf service/route fits this template most consistently. | Owner's active template, MIT, pins Blood v0.0.25+. |

Relevant local state: sibling checkouts already exist on this machine —
`blood-db` (versioned DB written from scratch in Blood, MIT, multi-runtime
CLI/C/Python/WASM/Node/MCP — precedent for "from scratch in Blood" product shape
+ binding surfaces), `blood-ui/BloodHeroUI` (local clone), `bloodletter`
(Blood learning site/app — distribution precedent, small direct relevance),
`blood-ql` (empty directory, not started), `blood-lang` (partial checkout, only
bench-web — cannot be relied on as a local stdlib reference), plus
`blood-browser` (binary already present — an HTML-backend candidate whose PDF
capability was verified in the branch experiments; see APPROACHES.md).

The Blood language itself has no PDF module in its standard library found by
this research; its homepage highlights `pkg/ui` and WebAssembly, not PDF. So
the blood-pdf space is genuinely empty in the ecosystem — no direct overlap
with the attached products besides Bediz at the bottom layer.

## 3. Approaches considered

| Option | How it works | Pros | Cons |
|---|---|---|---|
| **A. Bediz-first (recommended)** | Document blocks are drawn onto Bediz's Canvas 2D ctx from `PDFDocument`; blood-pdf builds a document/layout API on top. Starts from the Node package, core migrates to Blood using Bediz's Blood source. | The closest PDF engine in the ecosystem is already real (multi-page, annotations, PDF/A); Bediz shapes/measures text (CoreText/HarfBuzz); native vectors, not raster; same language team. | Bediz is very young (7 commits, v0.0.2) — API can churn, version pinning/forking may be needed; Producer metadata control was unverified at plan time (since verified possible, see APPROACHES.md); Canvas 2D demands our own layout (like imperative PyMuPDF, see Section 7). |
| B. PDF writer from scratch in Blood | Write a PDF syntax generator in Blood itself: object graph, content streams, font subsetting, xref. | Pure Blood with no dependencies; full control; the blood-db "from scratch" pattern precedent. | Biggest workload: text shaping, wrapping, font subsetting, compression must all be built; high risk of PDF-validity bugs; duplicates problems Bediz already solved. |
| C. Wrap a mature engine (WeasyPrint/Typst/Chromium) | A Blood CLI/service calls an external binary (subprocess) or FFI shim (fondasi SQLite pattern). | Fastest route to beautiful paginated documents (see RESEARCH.md); mature pagination. | Not substantively "Blood"; big external binary dependencies and mixed licenses (WeasyPrint/BSD, Chromium/BSD-style, MuPDF AGPL if used); the single-binary fondasi distribution model is lost. |
| D. HTML → headless browser (blood-browser/Chromium) | An HTML template is rendered by an existing browser engine and printed to PDF. | Reuses a local asset; full web design fidelity including JS charts. | Depends on a browser engine; the forensic case in RESEARCH.md shows this is the friend's file path — legitimate, but not a blood-pdf differentiator; CSS-print pagination remains a classic trap. |

Decision: **A as the main path**, C/D only as optional late backends (if
long-form prose demands WeasyPrint-class flow layout), B rejected for the MVP
because it duplicates Bediz.

## 4. Proposed architecture

Four layers, each answering one question:

1. **`pdf` core (Blood)** — the document model: `Doc` (metadata: title, author,
   Producer="blood-pdf"), `Page` (A4/Letter/custom size, margins, crop box),
   Canvas-2D-equivalent drawing operations translated to PDF content streams
   via Bediz. It knows nothing about reports/tables; only "draw on a page".
2. **`layout`** — the heart of blood-pdf: flow elements (`Paragraph`, `Heading`,
   `Table`, `Image`, `Rule`, `Spacer`, `PageBreak`, per-page header/footer),
   word-wrap using the host's text measurement (Bediz: `measureText` + registered
   fonts), table/paragraph page splitting, page numbering.
   This is where the PyMuPDF lesson from RESEARCH.md is applied: a text box must
   never silently drop text — the layout engine measures first and splits before
   drawing, and overflow is an error, not a clipping.
3. **`components`** — ready-made report elements: KPI cards, data tables
   (navy header, zebra, subtotal/grand total), vertical/horizontal bar charts,
   callouts. Style tokens (colors, spacing, font scale) in the spirit of
   BloodHeroUI/beUI themes so documents stay consistent.
4. **Surfaces (one at a time, not all at once):**
   - Blood library (`package.blood` git-tagged, BloodHeroUI pattern).
   - Single-binary CLI (fondasi pattern): `blood-pdf render <spec.json> -o out.pdf`.
   - Thin Node/TS package on top (Bediz/BloodJS pattern: Blood engine, Node host)
     so the JS ecosystem can use it immediately.
   - A route/module inside fondasi-blood (on-demand generation in a service) — later phase.
   - (Optional, late) JS template sandbox via BloodJS host functions, and a mobile
     module via the blood-native `v.call` pattern.

Fonts: register TTF/OTF files through Bediz's mechanism (`GlobalFonts.registerFromPath`
in Node; its Blood counterpart in the core phase), embedding subsets following what
Bediz currently does; complex scripts rely on Bediz's built-in CoreText (macOS) /
HarfBuzz (Linux) shaping.

## 5. Work phases

### Phase 0 — Bediz verification spike (short, risk guard)
- Install `@code-a-man/bediz`, reproduce the RESEARCH.md financial report using
  raw Canvas 2D JS into `PDFDocument` (3 A4 pages).
- Verify specifically: (a) `measureText`/font registration + manual wrapping,
  (b) whether `/Producer` can be set to "blood-pdf" or defaults to Bediz,
  (c) page-freeze semantics when drawing after `beginPage` of the next page,
  (d) output validation (pdfinfo + PNG renders + xref check), (e) MPL-2.0 obligations for this path.
- **Gate:** if the spike PDF fails visual QA or Producer cannot be controlled,
  stop and re-evaluate option C before Phase 1.

### Phase 1 — Blood core MVP
- Blood package `blood-pdf`: core + minimal layout (wrapping paragraphs, headings,
  simple tables with page splitting, images, page breaks, header/footer page numbers).
- CLI `blood-pdf render` from a JSON spec; the financial report example becomes the test app.
- Tests: `blood check`, unit + property tests (Blood has built-in property tests —
  well suited to a generator), per-page golden PNGs.
- **Gate:** definition-of-done points 1–4 in Section 1 met for the example report.

### Phase 2 — Report components & production quality
- Report components (KPI cards, accounting tables, bar charts) + style tokens.
- Link/destination annotations, transparent image embedding, PDF/A and
  compression/rasterDPI options passed through to Bediz's `PDFDocument`.
- Deterministic visual QA in the BloodHeroUI style: render pages to PNG contact
  strips as regression tests (the `make_contact.py` script in this project is a rough prototype).
- **Gate:** blood-pdf contact sheet sits alongside the PyMuPDF/WeasyPrint rows in RESEARCH.md.

### Phase 3 — Distribution surfaces
- Official Node/TS package (the same Blood engine, thin binding).
- fondasi-blood integration as a generation route (single binary preserved).
- llms.txt/AGENTS.md + README with benchmarks (compose time & file size, measured
  with the RESEARCH.md Section 4 protocol).

### Phase 4 — Optional, only if proven necessary
- HTML backend (WeasyPrint/blood-browser) for long-form flowing documents.
- Untrusted JS templates in BloodJS with blood-pdf host functions.
- Mobile module via blood-native (generate/share PDFs on device).
- Explore whether Bediz's Blood core can be used directly as a Blood dependency
  (removing Node from the main path), including a Producer patch if needed.

## 6. Risks and mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Bediz is very young (7 commits, v0.0.2); API churn | Rework of the top layer | Pin exact versions; isolate Bediz behind our `pdf` core interface; Phase 0 gate before large investment. |
| Blood pre-alpha, sibling version fragmentation (0.0.23 vs 0.0.25) | Non-reproducible builds | Pin one toolchain from Phase 1 (following fondasi: v0.0.25+), record it in README/CI. |
| Bediz text layout can differ across OSes (COMPATIBILITY.md warns) | Flaky golden tests across platforms | Per-OS golden PNGs; always register font files explicitly, never rely on system fonts. |
| Producer metadata may not be controllable | Product identity lost (the friend's-file lesson) | Phase 0 spike specifically for this; if needed, contribute a patch to Bediz (MPL requires modified source to be shared — still aligned). |
| Our layout engine repeats the PyMuPDF trap (silently dropped text) | Corrupt documents without errors | Layout principle: measure-first-then-draw; overflow is a run/compile error, not clipping; property tests for the "no text lost" invariant. |
| Bediz MPL-2.0 license | Obligations if modifying Bediz files | Use it as an unmodified dependency for the MVP; blood-pdf's own files keep an MIT license (consistent with fondasi/blood-native/blood-db) as separate works. |

## 7. Lessons from RESEARCH.md that shape the design

- Imperative generative PDF (PyMuPDF) can be as beautiful as any tool, but layout
  must be computed by the program itself — hence the `layout` layer is the main
  investment, not decoration. Typst being fastest (0.05s) is also a reminder: a good
  text/markup API lets agents self-correct; blood-pdf error messages must carry
  coordinates clearly.
- Measurement-first is the differentiator: the first PyMuPDF version's failure (whole
  tables vanished because `insert_textbox` rejected too-short rects) must not recur
  in the blood-pdf API.
- QA must be visual and deterministic: contact sheets + metadata checks are part of
  the definition of done, not extras.

## 8. Decisions awaiting owner confirmation

1. **MVP surface to prioritize first:** (recommendation) pure Blood library + CLI;
   alternative: Node/TS package first for faster user validation.
2. **MVP document scope:** (recommendation) fixed-layout reports like the RESEARCH.md
   financial report + basic flow (paragraphs/tables splitting across pages); not
   full long-form prose on day one.
3. **Fonts:** embed registered TTF/OTF via Bediz from the MVP, complex scripts relying
   on Bediz's built-in shaping — accepted?
4. **blood-pdf license:** MIT for its own code (Bediz dependency stays MPL-2.0) — agreed?
5. **Blood toolchain pin:** follow fondasi (v0.0.25+) given blood-native/Bediz play at
   0.0.23 — agree on a single 0.0.25+ pin?
