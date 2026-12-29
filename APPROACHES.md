# blood-pdf approach comparison

> Historical research document (pre-0.10.0). The product is now **Pagola**; references to `blood-pdf` below are the former name.

Empirical research results: three approaches were built as separate git
branches, each producing the same financial report (PT Arus Nusantara Tbk,
3 A4 pages, identical data & design to `RESEARCH.md`). Combined 9-renderer
contact sheet: `financial-report/preview/contact-sheet.png`.

| Branch | Commit | Approach |
|---|---|---|
| `exp/canvas-bediz` | 3408758 | JavaScript Canvas 2D via `@code-a-man/bediz` `PDFDocument` |
| `exp/html-blood-browser` | a941b07 | HTML/CSS rendered by blood-browser's native `pdf` command |
| `exp/blood-writer` | 29a7813 | Pure-Blood PDF writer from scratch (content streams + xref) |

Branch `main` holds the base research (`RESEARCH.md`, `PLAN.md`) and the six
comparison baselines (Typst, WeasyPrint, Chromium, LaTeX, ReportLab, PyMuPDF)
under `financial-report/`. Each expedition branch carries its own `prototype/`
+ README with run instructions and raw findings.

## Results per approach

| Aspect | Canvas-Bediz | HTML-blood-browser | Blood-writer (pure) |
|---|---|---|---|
| Compose time | first 0.65s; warm ±0.08s | first 0.18s; repeats 0.01–0.06s | 286 KB binary; warm run ±0.01s (first build ±3.5s) |
| File size | 205 KB (largest: two font faces embedded) | 49 KB | 18 KB (smallest: Base-14 unembedded, streams uncompressed) |
| Pages | 3 | 3 | 3 |
| Producer | `blood-pdf (exp/canvas-bediz)` (option honored) | `blood-browser` | `blood-pdf exp/blood-writer` |
| Visual quality | **Top tier** — equals WeasyPrint; proper bullet dots and bold hierarchy after the font-registration-order workaround | **Top tier** — nearly indistinguishable from WeasyPrint/Chromium, including the CSS paged-media footer | Strong but one tier below: estimation gaps after bold leads, manual wraps, square bullets, ASCII-only |
| Proven PDF features | Multi-page, Unicode metadata, `/URI` annotations, image embedding, PDF/A available in the toolbox | Full CSS layout for the used subset (flex, tables, nth-child, margin boxes) | Only what was hand-written: rects, text, lines — no font/image/link/compression yet |
| Cost to productionize | A layout engine must be built (wrap/flow/page-splitting) — the same work as imperative PyMuPDF | Layout is free from CSS; the cost moves to continuously verifying engine-subset conformance | Layout + text metrics + font embedding all must be built; the spike proves feasibility, not distance |
| Main risk | Bediz v0.0.2 is very young (7 commits); font registry overwrites per internal family name | blood-browser is a subset interpreter (JS/CSS) — features outside the subset can fail silently | Character-width estimation drifts easily; non-Latin scripts need font work from zero |
| Ecosystem fit | **High**: Bediz's engine is written in Blood; the pure-Blood core path follows its sources | **Highest as a product**: drawn by the Blood ecosystem's own browser, one binary already installed ecosystem-wide | **Highest in form**: pure Blood, static binary à la fondasi, zero dependencies |

## Reading the results

1. **Canvas-Bediz and HTML-blood-browser are both top tier visually.**
   Bediz wins on control and PDF features (annotations, PDF/A); HTML wins on
   layout iteration speed — it is no longer a question of "can it",
   but of who pays the cost: building our own layout engine (Canvas) versus
   continuously verifying engine-subset conformance (HTML).
2. **The pure-Blood writer proves the path is viable, not that it is cheap.**
   18 KB output and 10 ms runtime are real, but estimation gaps and the ASCII
   ceiling are debt that the Bediz path has already paid elsewhere (real text
   measurement, CoreText/HarfBuzz shaping, font embedding).
3. **blood-browser changes the HTML path's calculus structurally.**
   Previously HTML meant foreign Chromium (124 KB, 1.88s — see RESEARCH.md).
   Now HTML is drawn by the Blood ecosystem's own browser:
   49 KB and ≤0.18s, with identical quality for static documents.
   This removes the "HTML is foreign" argument from the original PLAN.md —
   HTML is now a Blood backend too.
4. **File size trades inversely with font readiness:** 18 KB (no embedding)
   → 49 KB (browser subsetting) → 205 KB (two full faces from Bediz).
   A production blood-pdf must state its embedding/subsetting policy explicitly.

## Final research recommendation

**Two main tracks, one shared layout core:**

- **Core on Bediz (the product's main track):** build the blood-pdf layout
  engine (flow, tables, page splitting, header/footer) drawing to Bediz's
  Canvas — best vector quality and PDF features, from a Blood engine.
  PLAN.md's Phase 0 is already answered by this spike: `producer` is
  controllable, annotations work, performance rivals Typst.
- **HTML backend via blood-browser (the flowing-documents track):** HTML/CSS
  templates for long-form prose and web-designed reports. Because the Blood
  ecosystem's own browser draws it, this track is legitimate and fastest for
  static documents. It must ship with a verified CSS/JS feature list.
- **Blood-writer stays as reference & fallback:** a living minimal content-stream
  specification and proof of a 286 KB static binary; used when the target cannot
  carry Bediz (e.g. pure WASM or environments without native modules),
  not as the main path until text metrics/font embedding exist.

The phase plan in `PLAN.md` stands with one revision from these findings:
the HTML backend is now a *roadmap option from the start* (since shipped as
v1 — see README.md), not a final optional phase, because blood-browser proved
itself worthy on day one.

## Running each branch

```bash
git checkout exp/canvas-bediz        && (cd prototype && npm install && node make.mjs)
git checkout exp/html-blood-browser  && (cd prototype && ./make.sh)
git checkout exp/blood-writer        && (cd prototype && blood build blood_pdf_writer.main -o blood-writer && ./blood-writer)
git checkout main                    # 6-tool baselines + these documents
```

Each branch's output lands in `prototype/output/` (git-ignored, regenerable);
copies for the contact sheet live in `financial-report/output/` as
`laporan-keuangan-{bediz,blood-browser,blood}.pdf`.
