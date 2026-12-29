# AGENTS.md — working on the Pagola repository

Conventions for AI agents developing Pagola itself. (For agents *using*
Pagola to produce documents for end users, see `SKILL.md` instead.)

## What this repo is

- **Product (v1, `main`):** HTML templates rendered to PDF by the
  `blood-browser` binary, plus the `pagola deck` generator for 16:9 slide
  decks (`src/deck.blood`: 18 slide layouts, inline SVG charts/diagrams,
  same engine). CLI `pagola` is a native Blood binary
  (`src/main.blood` + `src/deck.blood`, built with `blood build` — no
  Python/sh runtime), 14 templates in `templates/`, examples in `examples/`
  (`deck.json` + `assets/deck/` for the deck generator), preview gallery in
  `gallery/`, design references in `references/` (deck playbook:
  `references/slides.md` + `references/slides/sheet-1.jpg`), brand assets in
  `brand/`, intro-video source and renders in `video/`.
- **Skill packaging:** canonical skill assets live at the repo root
  (`SKILL.md`, `references/`, `gallery/`, `examples/INDEX.md`) and are
  synced into the Claude plugin folder `plugins/pagola/skills/pagola/`
  by `scripts/sync-skill.sh`. Never edit the plugin copy by hand. The plugin
  manifests live in `.claude-plugin/marketplace.json` and
  `plugins/pagola/.claude-plugin/plugin.json`.
- **Research branches (do not merge without an explicit promotion decision):**
  `exp/canvas-bediz` (Canvas 2D via Bediz `PDFDocument`),
  `exp/html-blood-browser` (the promoted v1 foundation),
  `exp/blood-writer` (pure-Blood PDF writer spike).
- **Research docs:** `RESEARCH.md` (six-tool comparison + benchmark),
  `PLAN.md` (product plan), `APPROACHES.md` (branch comparison).
  All documentation in this repo is written in English.

## Paper size standards

The supported preset set, by use case:

| Class | Presets | For |
|---|---|---|
| Document (portrait) | A4 (default), Letter, A5, A3 | reports, invoices, letters, handouts, large tables |
| Presentation (landscape) | 16:9 (338.7×190.5 mm), 4:3 (254×190.5 mm), A4 landscape | slides and slide handouts |
| Certificate (landscape) | A4 landscape (297×210 mm) | certificates and awards |
| Book trim (portrait) | A5, B5 (182×257 mm), 6×9 in, 5.5×8.5 in | books (templates also need binding margins) |
| Pass-through | any CSS dimension (e.g. `210mm 297mm`) | everything else, incl. Legal and posters |

Rules:

- The CLI `--paper` value is either an engine preset name or explicit CSS
  dimensions; new named presets belong in the CLI, not in templates.
- A template declares its paper class by design. Never just stretch an
  A4-designed template to another size: A4/Letter portrait templates,
  16:9 landscape templates, and book-trim templates are separate designs.
- Every template must be QA-rendered at each paper size it claims to support
  (visual check, not only exit codes) before the size is advertised for it.
- `SKILL.md` carries the runtime guidance ("which size for which document");
  this file carries the development standard. Keep the two consistent.

## Development workflow

```bash
bash scripts/sync-skill.sh                 # sync SKILL.md/references/gallery/examples index into plugin copy
for t in financial-report report proposal invoice quotation letter resume slides book certificate menu newsletter poster infographic; do
  ./pagola render "$t" --data "examples/$t.json" -o "examples/$t.pdf"
done
./pagola deck examples/deck.json -o examples/deck.pdf   # deck generator sample (21 slides)
python3 scripts/build_gallery.py           # rebuild gallery/ previews + overview.png + deck.png (needs PyMuPDF + Pillow)
scripts/preview.sh examples/financial-report.pdf /tmp/preview 110          # rasterise any PDF for QA
blood test                                 # Blood unit tests (template engine, src/main_tests.blood)
blood build --release -o pagola            # build the CLI binary at repo root (gitignored)
./pagola doctor                            # engine presence + smoke render
```

- Templates are escape-by-construction: the data engine HTML-escapes every
  substitution. Never add a raw/unescaped substitution path.
- Missing data keys must fail loudly with all missing paths listed (agent UX).
- Visual QA is part of done: render pages to PNG and inspect them
  (`scripts/preview.sh` rasterises PDFs; `scripts/build_gallery.py` builds
  the committed gallery; `references/review.md` is the rubric used by
  agents).
- New templates need: template HTML (+ any asset in `templates/assets/`),
  `examples/<name>.json`, rendered `examples/<name>.pdf`, `gallery/<name>.png`,
  an entry in `examples/INDEX.md` and mentions in `SKILL.md`/`README.md`.
- Deck generator changes (`src/deck.blood`) need: `blood test` coverage in
  `src/main_tests.blood`, re-rendered `examples/deck.pdf` (21 slides),
  refreshed `references/slides/sheet-1.jpg`, updated `references/slides.md`
  schema/rubric, and the Linux CI deck smoke render. `pagola deck` strings
  are escaped with `html_escape`; keep it that way (no raw JSON→HTML path).

## Release process

1. `bash scripts/package-release.sh` builds this platform's
   `dist/pagola-pdf-<version>-<os>-<arch>.tar.gz` (+ `.sha256`, native
   binary from `blood build`) and `dist/pagola-skill-<version>.zip`
   (+ `.sha256`) for Claude / agent skill upload.
2. Commit, push `main`, tag `v<version>`, push the tag. The release
   workflow (`.github/workflows/release.yml`) builds the Linux x64/arm64
   and Windows x64 tarballs on native runners and attaches them to the
   GitHub release it creates.
3. `gh release upload v<version> dist/... --clobber` for the locally
   built (macOS) tarball + skill zip.
4. Verify the standalone path once: in a fake `HOME`, execute the
   SKILL.md Setup steps against the published tarballs (download pinned
   engine, verify checksums, install, register skill), confirm `doctor`
   passes.

## Hard rules

- Never commit generated PDFs, `node_modules/`, venvs, or local binaries
  (`.gitignore` covers these; check `git status` before committing).
- Never commit secrets or user document data; example data stays fictional.
- Downloads in `SKILL.md` Setup and the workflows are checksum-verified;
  never add an unverified download path.
