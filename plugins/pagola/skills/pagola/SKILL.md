---
name: pagola
description: Produce polished, print-ready PDF documents from HTML templates + JSON data with the blood-browser engine — reports, proposals, invoices, quotations, formal letters, résumés, slides, books, certificates, menus, newsletters, posters, infographics, and freeform HTML-to-PDF. Use whenever the user asks to create, make, generate, design, convert, or export a PDF or print-ready document.
---

# Pagola

Pagola turns an HTML template + JSON data into a PDF using `blood-browser`
(pinned 0.1.12). You — the agent — handle every technical step: setup, data
preparation, rendering, visual QA, and delivery. The user only describes the
document they want.

## Setup (once per machine, executed by the agent)

You execute setup yourself, non-interactively, and report the result. There
is no installer script and setup itself needs no Python: the primary path is
two native binaries — `pagola` (this CLI) and the pinned `blood-browser`
engine (0.1.12) — plus plain-text templates/data. The release tarball also
carries `pagola.py`, a stdlib-only Python fallback CLI with the same
render/doctor/templates/version semantics (no `deck` generator), for
machines where the native binary will not execute; Troubleshooting says
when to use it. Do the steps with your native
shell: bash on macOS/Linux, PowerShell on Windows. Run steps 2–4 in a
single shell invocation: variables such as `$WORK`/`$PAYLOAD` (or
`$work`/`$payload`/`$share`) do not persist between separate tool calls.

1. Check first — do not reinstall a healthy toolchain. If `pagola` is
   on PATH, `pagola version` shows the version pinned in this guide,
   and `pagola doctor` passes, the toolchain is already installed: skip
   downloading/installing. Only confirm the skill is registered for your
   agent (step 4); if yours is missing, do step 4 from the installed share
   directory alone. A Homebrew install (`brew tap maulanashalihin/pagola`,
   then `brew install pagola`) counts as installed the same way — its
   share payload lives under `$(brew --prefix)/share/pagola` instead of
   `~/.local/share/pagola`, so run step 4 from there. Otherwise continue
   with step 2.
2. Download and verify, both artifacts (stop and report on any checksum
   mismatch — never install unverified bytes). A pre-existing checkout of
   this repo is equivalent for the Pagola payload: build it with the
   Blood toolchain (`blood build --release -o pagola`, adding `.exe`
   on Windows) and skip its download.

   Pagola release tarball (pick your platform row):
   `pagola-pdf-<version>-darwin-arm64.tar.gz` (macOS Apple Silicon),
   `pagola-pdf-<version>-linux-x64.tar.gz`,
   `pagola-pdf-<version>-linux-arm64.tar.gz`,
   `pagola-pdf-<version>-windows-x64.tar.gz` — each with a `.sha256` file
   beside it in the same release.

   macOS/Linux (bash):
   ```bash
   REL=https://github.com/maulanashalihin/pagola-pdf/releases/download/v0.12.0
   ASSET=pagola-pdf-0.12.0-<platform>.tar.gz   # e.g. darwin-arm64, linux-x64, linux-arm64
   WORK="$(mktemp -d)"
   curl -fsSL -o "$WORK/$ASSET" "$REL/$ASSET"
   curl -fsSL -o "$WORK/$ASSET.sha256" "$REL/$ASSET.sha256"
   got="$(shasum -a 256 "$WORK/$ASSET" | awk '{print $1}')"   # sha256sum on Linux
   want="$(awk '{print $1}' "$WORK/$ASSET.sha256")"
   [ "$got" = "$want" ] || { echo "checksum mismatch — STOP"; exit 1; }
   tar -xzf "$WORK/$ASSET" -C "$WORK"
   PAYLOAD="$(find "$WORK" -maxdepth 2 -name pagola -type f -exec dirname {} \; | head -1)"
   ```
   Engine (skip if `blood-browser version` already shows 0.1.12):
   ```bash
   ENG=https://github.com/context-dot-dev/blood-browser/releases/download/v0.1.12
   # pick your row: asset + expected sha256 of the downloaded file
   # darwin-arm64   blood-browser-macos-arm64.gz   e8fdd3185fa9eb95e19add2e6353cba49a078b5eebcf002f58f352f638d185bd
   # linux-x64      blood-browser-linux-x64.gz    8671c280575f8b568869f02c2dc51c84338bcbe4a8cd6ff359641ea9d3a6fd2c
   # linux-arm64    blood-browser-linux-arm64.gz  8280d911ca4b123d770bdae730066028b949377da358ce9e8a40d217397af449
   curl -fsSL -o "$WORK/$EASSET" "$ENG/$EASSET"
   echo "$ESHA  $WORK/$EASSET" | shasum -a 256 -c -   # sha256sum -c on Linux
   gunzip -c "$WORK/$EASSET" > "$WORK/blood-browser"; chmod +x "$WORK/blood-browser"
   ```
   (No prebuilt engine for your platform? Stop and report that; only the
   user can supply one via `BLOOD_BROWSER_BIN`.)

   Windows (PowerShell):
   ```powershell
   $rel = "https://github.com/maulanashalihin/pagola-pdf/releases/download/v0.12.0"
   $work = Join-Path $env:TEMP "pagola-setup"; New-Item -ItemType Directory -Force $work | Out-Null
   $asset = "pagola-pdf-0.12.0-windows-x64.tar.gz"
   Invoke-WebRequest "$rel/$asset" -OutFile "$work\$asset"
   Invoke-WebRequest "$rel/$asset.sha256" -OutFile "$work\$asset.sha256"
   $want = ((Get-Content "$work\$asset.sha256") -split '\s+')[0]
   if ((Get-FileHash "$work\$asset" -Algorithm SHA256).Hash.ToLower() -ne $want) { throw "checksum mismatch" }
   tar -xzf "$work\$asset" -C $work
   $payload = (Get-ChildItem $work -Recurse -Filter 'pagola.exe' -File | Select-Object -First 1).DirectoryName
   ```
   Engine (skip if `blood-browser version` already shows 0.1.12):
   ```powershell
   $eng = "https://github.com/context-dot-dev/blood-browser/releases/download/v0.1.12/blood-browser-windows-x64.exe"
   Invoke-WebRequest $eng -OutFile "$work\blood-browser.exe"
   $pin = "b83a2c8b4466dac694748d11e6264b6a1f3d762da2c1067ee7c26942cd97e499"
   if ((Get-FileHash "$work\blood-browser.exe" -Algorithm SHA256).Hash.ToLower() -ne $pin) { throw "checksum mismatch" }
   ```
3. Install the files. Layout is the same everywhere —
   `<bin>/` on PATH, `<share>/` holding data; replace `~` with
   `$HOME` in PowerShell.

   macOS/Linux (bash):
   ```bash
   BIN="$HOME/.local/bin"; SHARE="$HOME/.local/share/pagola"
   mkdir -p "$BIN" "$SHARE"
   cp "$PAYLOAD/pagola" "$BIN/pagola"; chmod +x "$BIN/pagola"
   command -v blood-browser >/dev/null || cp "$WORK/blood-browser" "$BIN/blood-browser"
   rm -rf "$SHARE/templates" "$SHARE/examples" "$SHARE/gallery" "$SHARE/references"
   for d in templates examples gallery references; do cp -R "$PAYLOAD/$d" "$SHARE/$d"; done
   cp "$PAYLOAD/SKILL.md" "$SHARE/SKILL.md"
   cp "$PAYLOAD/pagola.py" "$SHARE/pagola.py"
   # macOS: strip quarantine if this payload arrived via a browser/manual copy
   # (the curl path above sets none). Harmless elsewhere.
   command -v xattr >/dev/null && xattr -d com.apple.quarantine "$BIN/pagola" "$BIN/blood-browser" 2>/dev/null || true
   ```
   If `$BIN` is not on PATH, tell the user and offer the one-line fix for
   their shell rc (`export PATH="$HOME/.local/bin:$PATH"`) — append it only
   when they agree. For this session, invoke the CLI by full path.

   Windows (PowerShell): same layout under `$HOME\.local\...`:
   ```powershell
   $bin = "$HOME\.local\bin"; $share = "$HOME\.local\share\pagola"
   New-Item -ItemType Directory -Force $bin, $share | Out-Null
   Copy-Item "$payload\pagola.exe" "$bin\pagola.exe" -Force
   if (-not (Get-Command blood-browser -ErrorAction SilentlyContinue)) { Copy-Item "$work\blood-browser.exe" "$bin\blood-browser.exe" }
   foreach ($d in 'templates','examples','gallery','references') { Remove-Item "$share\$d" -Recurse -Force -ErrorAction SilentlyContinue; Copy-Item "$payload\$d" "$share\$d" -Recurse -Force }
   Copy-Item "$payload\SKILL.md" "$share\SKILL.md" -Force
   Copy-Item "$payload\pagola.py" "$share\pagola.py" -Force
   Unblock-File "$bin\pagola.exe", "$bin\blood-browser.exe" -ErrorAction SilentlyContinue
   $p = [Environment]::GetEnvironmentVariable('Path','User')
   if ($p -notlike "*$bin*") { [Environment]::SetEnvironmentVariable('Path', "$p;$bin", 'User') }
   ```
   The User PATH change applies to new terminals; in this session invoke
   `& "$bin\pagola.exe"` by full path.

4. Register the skill for detected agents, so future sessions load it
   automatically. For each candidate skills root whose parent config
   directory already exists — `~/.claude/skills`,
   `~/.config/opencode/skills`, `${CODEX_HOME:-~/.codex}/skills`,
   `~/.agents/skills` — copy an assembled bundle (only these pieces) from
   the installed share directory:
   `SKILL.md`, `references/`, `gallery/`, and `examples/INDEX.md` (alone,
   under `examples/`), into `<skills root>/pagola/`. Bash loop:
   ```bash
   for root in "$HOME/.claude/skills" "$HOME/.config/opencode/skills" \
               "${CODEX_HOME:-$HOME/.codex}/skills" "$HOME/.agents/skills"; do
     [ -d "$(dirname "$root")" ] || continue
     dest="$root/pagola"; mkdir -p "$dest/examples"
     cp "$SHARE/SKILL.md" "$dest/SKILL.md"
     rm -rf "$dest/references" "$dest/gallery"
     cp -R "$SHARE/references" "$dest/references"; cp -R "$SHARE/gallery" "$dest/gallery"
     cp "$SHARE/examples/INDEX.md" "$dest/examples/INDEX.md"
   done
   ```
   PowerShell loop (Windows):
   ```powershell
   $candidates = @("$HOME\.claude\skills", "$HOME\.config\opencode\skills", "$HOME\.agents\skills")
   if ($env:CODEX_HOME) { $candidates += Join-Path $env:CODEX_HOME 'skills' } else { $candidates += "$HOME\.codex\skills" }
   foreach ($root in $candidates) {
     if (-not (Test-Path (Split-Path $root -Parent))) { continue }
     $dest = Join-Path $root 'pagola'
     New-Item -ItemType Directory -Force (Join-Path $dest 'examples') | Out-Null
     Copy-Item "$share\SKILL.md" "$dest\SKILL.md" -Force
     Remove-Item (Join-Path $dest 'references') -Recurse -Force -ErrorAction SilentlyContinue
     Remove-Item (Join-Path $dest 'gallery') -Recurse -Force -ErrorAction SilentlyContinue
     Copy-Item "$share\references" (Join-Path $dest 'references') -Recurse -Force
     Copy-Item "$share\gallery" (Join-Path $dest 'gallery') -Recurse -Force
     Copy-Item "$share\examples\INDEX.md" (Join-Path $dest 'examples\INDEX.md') -Force
   }
   ```
   When no candidate exists, say so — the plugin/zip/manual registration
   below is the fallback.
5. Verify: `pagola doctor` must print `PASS engine` and
   `PASS smoke render`. On FAIL, report the doctor output as-is.
6. Tell the user setup is done (or exactly what failed), including where
   the CLI and the registered skill landed.

After setup, paths on disk (Windows: same layout under
`%USERPROFILE%\.local\...`, CLI as `pagola.exe`):

```
~/.local/bin/pagola                       CLI (native binary)
~/.local/share/pagola/templates/          HTML templates + assets/
~/.local/share/pagola/examples/           example JSON + rendered PDFs + INDEX.md
~/.local/share/pagola/gallery/            page previews + overview.png
~/.local/share/pagola/references/         craft, review, engine limits, recipes
~/.local/share/pagola/SKILL.md            this guide
~/.local/share/pagola/pagola.py           Python fallback CLI (only if the native binary will not execute)
<agent skills dir>/pagola/                registered skill (where detected)
```

Uninstall (only when the user asks): delete the CLI binary in `<bin>`
(`pagola` / `pagola.exe`), the whole `<share>` directory, and every
registered `<skills root>/pagola/`. Keep the `blood-browser` engine.

## Updating

`pagola update` brings an installed toolchain to the latest GitHub release:
it detects this platform's asset, downloads the release tarball plus its
`.sha256` from `github.com/maulanashalihin/pagola-pdf`, verifies the
checksum (stops on mismatch, installs nothing), then replaces the CLI
binary in `<bin>` and the payload under `<share>` (`pagola.py` included).
`pagola update --check` only reports current vs latest (exit 0 = up to
date, 1 = update available). The Python fallback has the same subcommand
(`python3 ~/.local/share/pagola/pagola.py update`, `py` on Windows). The
`blood-browser` engine is *not* replaced: after updating, run
`pagola doctor` — if it reports an engine problem (e.g. the new release
pins a newer engine), re-run the Setup section above. Re-running Setup
remains the fallback when `update` cannot run (no curl/tar, unsupported
platform, binary not located).

This repo is also packaged as an agent skill (Claude plugin manifest under
`.claude-plugin/` + `plugins/pagola/`, and a zip release asset
`pagola-skill-<version>.zip`) for plugin/zip/manual registration.
When working from the skill folder before setup, read `references/`,
`gallery/`, and `examples/INDEX.md` relative to this file.

## Producing a PDF for the user

1. **Pick a template.** Run `pagola templates`; look at
   `gallery/overview.png` or `examples/INDEX.md` to choose visually. Read the
   template file (the `{{placeholders}}` are its schema) and the matching
   `examples/<name>.json` (complete filled sample). Never guess field names.

   | Template | Paper | For |
   |---|---|---|
   | `financial-report` | A4 / Letter | Annual/periodic financial reports: pine editorial layout, KPI ledger, statements, segments, ratios, cash flow |
   | `report` | A4 | General business/project/activity reports: editorial memo, metric ledger, findings, progress, next steps |
   | `proposal` | A4 | Project or business proposals: navy hero, objectives, scope, Gantt timeline, investment, terms, signatures |
   | `invoice` | A4 / Letter | Invoices: quiet accountancy layout, line items, ruled total, plain status, payment instructions |
   | `quotation` | A4 | Price quotations: matching stationery, scope table, ruled total, numbered terms, two signature blocks |
   | `letter` | A4 / Letter | Formal letters: classic ink letterhead, reference/date, serif body, signature block |
   | `resume` | A4 | One-page CV/résumé: Georgia name, editorial two-column hairline layout, experience + sidebar |
   | `slides` | 16:9 | Quick narrative 6-slide deck: dark cover, serif statement + metrics, bar chart, comparison table, pull quote, closing priorities. For a full mixed deck of any length — image-led slides, data charts, diagrams/flowcharts — use `pagola deck` (see below) |
   | `book` | A5 | Books/booklets: Title Zone art cover + quiet book interior (epigraphs, indented prose, calm chapter openers) |
   | `certificate` | A4 landscape | Certificates: letterpress editorial layout, guilloche rosette, monogram seal, signatures |
   | `menu` | A4 | Restaurant/café menus: bistro serif masthead, hairline section rules, italic descriptions, ink prices |
   | `newsletter` | A4 | Two-page editorial newsletters: newspaper masthead, cover story, contents rail, page-2 dispatches |
   | `poster` | A3 | Event posters (art-led): 4 layouts via `layout` field (`scrim`, `band`, `window`, `split`) — artwork, oversized title, date/venue/CTA grid, footer |
   | `infographic` | A4 | Data infographics: 4 layouts via `layout` field (`pulse`, `hero`, `bars`, `timeline`) — editorial title, hero stat, proportional bar band, 3-stat ledger, source footer |

   **Full slide decks (`pagola deck`):** when the user wants a rich deck —
   any number of slides, photo slides, real charts, process flows,
   timelines, matrices, funnels, Gantt roadmaps — use the deck generator
   (`pagola deck deck.json -o deck.pdf`, PDF 16:9, no PPTX). Read
   `references/slides.md` first, look at `references/slides/sheet-1.jpg`,
   and copy the schema/working data from the sample
   `examples/deck.json` (installed at `~/.local/share/pagola/examples/deck.json`).
   Source photos with the workflow in `references/media.md` ("Slide imagery").

   If none fits, don't force it: follow the "starting points" guidance below.

2. **Read the references when choices matter** (installed copy paths):
   - `references/document-types.md` — which template when, genre expectations,
     pitfalls.
   - `references/slides.md` — slide-deck playbook: 18 slide layouts,
     7 chart types (column/bar/line/area/donut/stacked/waterfall),
     flowcharts/diagrams (flow, timeline, matrix, funnel, gantt), photo
     workflow, JSON schema, limits and rubric.
   - `references/craft.md` — art direction and anti-slop rules, per-genre
     expectations, type scales, spacing, tables, charts with numbers.
   - `references/techniques/INDEX.md` (plus `layout.md`, `data-viz.md`,
     `decorative.md`) — copy-ready, engine-tested recipes.
   - `references/book-cover.md` — book-cover playbook: pick one of 6
     reference layouts by eye (`references/covers/sheet-1.jpg` /
     `sheet-2.jpg`), title sizing, look-and-fix rubric, full-bleed
     workflow; shared art shelf + photo-search workflow + generate prompts
     + illustration sources in `references/media.md`.
   - `references/book-interior.md` — book-interior playbook: a book
     interior reads as continuous prose, not one-chapter-per-page cards;
     front matter, quiet chapter openers, running heads/folios, type
     numbers, interior rubric. Templates + build recipe (cover + front +
     body merge, TOC two-pass) in `references/interiors/INDEX.md`.
   - `references/poster.md` — poster playbook: pick one of 4 art-led A3
     layouts by eye (`references/posters/sheet-1.jpg`), shared art shelf
     (`references/media.md`), viewing-distance type numbers, rubric,
     full-bleed workflow.
   - `references/infographic.md` — data-infographic playbook: pick one of
     4 A4 layouts by eye (`references/infographics/sheet-1.jpg`), verified
     data + source rules, chart geometry, rubric.
   - `references/engine-limits.md` — supported CSS and known engine gaps.
   - `references/review.md` — blocking defects, 1–10 rubric, fix loop.

### Templates are starting points, not forms

- Repeatable documents (invoices, quotations, monthly reports, same-layout
  letters, CVs): fill data into the built-in template unchanged.
- Bespoke requests (custom brand, different structure, different language,
  unusual length): copy the nearest template and edit its copy/CSS freely —
  or write fresh HTML from scratch. `pagola render` accepts any HTML path,
  with or without `--data`.
- Full decks: read `references/slides.md`; look at
  `references/slides/sheet-1.jpg` and copy the schema from
  `examples/deck.json` (installed at
  `~/.local/share/pagola/examples/deck.json`). `pagola deck` gives you
  consistent typography, inline SVG charts and diagrams from JSON; source
  real photos via `references/media.md` ("Slide imagery") — never leave a
  blank image box or invent figures. Output is PDF 16:9 only (no PPTX, no
  animation). For a bespoke layout the generator lacks (e.g. an org chart),
  write a freeform HTML slide and merge it, or adapt the closest deck
  layout.
- Book covers: read `references/book-cover.md` before designing one (the
  `book` cover is layout 01). Choose ONE layout by eye from
  `references/covers/sheet-1.jpg` / `sheet-2.jpg`; for image-led layouts
  get real art — generate it or take a free photo from
  `references/media.md` — never leave a fake image box. For a
  full-bleed cover render it separately and merge (see
  `references/engine-limits.md`).
- Posters: read `references/poster.md` before designing one. The built-in
  `poster` supports all four layouts via the `layout` field (`scrim`,
  `band`, `window`, `split`; the example uses `band`). Choose ONE art-led
  layout by eye from `references/posters/sheet-1.jpg`; get real artwork via
  `references/media.md` — never leave a fake image box. Render A3 full bleed
  (`margin: 0`).
- Infographics: read `references/infographic.md` before building one. The
  built-in `infographic` supports all four layouts via the `layout` field
  (`pulse`, `hero`, `bars`, `timeline`; the example uses `pulse`). Choose
  ONE layout by eye from `references/infographics/sheet-1.jpg`; use real,
  sourced data — never invent numbers. Keep it one A4 page with a source
  footer.
- Book interiors: read `references/book-interior.md` before laying out a
  book. A real book flows — justified indented prose, quiet chapter
  openers with a deep sink, running heads and outer folios, and front
  matter (half-title, title page, imprint, epigraph, contents). Never
  ship the "slide-deck book": one chapter per page as a repeated card
  with coloured kickers, rules and boxed quotes. For a full book use
  `references/interiors/01-novel-front.html` + `01-novel-body.html` and
  merge cover + front + body.
- If you copy a template elsewhere, copy `templates/assets/` beside it too
  (relative `src="assets/…"` resolves against the template file).
- Never stretch a template to a paper class it was not designed for (slides
  to A4, poster to A4, book to Letter). Adapt the layout or pick the right
  template.

### Design guidance (what makes output look designed)

Full rules live in `references/craft.md`; the essentials:

**Each document gets its own art direction.** The 14 templates are 14
different directions (see `references/document-types.md` and
`gallery/overview.png`), not one house kit. Choose a palette (two neutrals
+ one accent), a type pairing (Helvetica Neue for data, Georgia for
editorial voices) and ONE signature gesture for the job. Never reuse a
previous document's palette just because it is the default.

**First impression is a requirement, not a bonus.** Page 1 must land within
three seconds: one unmistakable focal point, strong contrast, generous
scale. Calibrate boldness to the purpose: annual reports earn trust through
editorial clarity and precise tables; invoices through clean hierarchy and
one ruled total; letters through restrained ink; slides through varied
narrative layouts; posters and covers through scale and art;
infographics through honest, sourced data. Check page 1 at thumbnail size
before delivering.

- **Anti-slop (blocking):** no formulaic kicker + headline + bullets + giant
  stat on every slide; no repeated card grids, tinted callouts, coloured
  bars/squares, gradients/arcs/outline watermarks, stamps, double frames or
  dotted-leader red-price menus unless the content genuinely calls for one.
  Every element must pass the deletion test.
- **Components with purpose:** hairline ledgers, ruled totals, real charts
  (not bullets masquerading as data), editorial standfirsts, quiet tables,
  thin progress rules, varied slide roles, book prose, letterpress
  certificates, bespoke SVG data art.
- **Rhythm:** vary page weight by role; use hairlines and whitespace more
  than boxes; no half-empty accident pages, no cramped cards.
- **Consistency within a document only:** keep palette, type scale and
  rules consistent inside ONE document; across documents vary explicitly.
  Data must agree with itself (statuses, totals, cross-references); never
  invent copy.
- **Print craft:** `break-inside: avoid` on rows/quotes/signatures;
  `break-after: avoid` on headings; `break-before: page` only for real
  section openers; correct page counts; A4 and Letter both clean where
  supported.

### Paper sizes

`render` accepts `--paper` (default: the template's hint, else `A4`).
Available presets: `A4`, `Letter`, `Legal`, `A3`, or explicit CSS dimensions
(`"338mm 190mm"` for 16:9 slides, `"148mm 210mm"` for A5 booklets).
Choose by document type:

- Reports, proposals, invoices, quotations, letters, résumés, menus,
  newsletters: **A4** (or **Letter** for US readers on `financial-report`, `invoice`,
  `letter`).
- Presentations: **16:9 landscape** canvas, not a stretched A4 page.
- Books: **A5** (or a trim size like `152mm 229mm`) with binding margins.
  The `book` cover is full-bleed within a single render (3mm bottom
  page margin keeps margin-box page numbers alive); for a true 0mm
  edge-to-edge cover, render the cover separately and merge —
  see `references/engine-limits.md`, "Full-bleed cover pages". For a
  full-length book the `references/interiors/` templates already split
  cover, front matter and body so body folios and the contents start at
  1 (see `references/interiors/INDEX.md`).
- Certificate: **A4 landscape**; poster: **A3**; infographic: **A4**.
- Built-in hints: `<!-- pagola:paper … -->`; `financial-report`/`invoice`/`letter`
  declare no locked size so `--paper Letter` works. For any other paper class
  or size, adapt the layout and QA-render it before delivering.

### Data format

- `{{company.name}}` — dotted-path lookup, **always HTML-escaped** (user
  data containing `<script>` becomes inert text, never code).
- `{{#each items}} ... {{/each}}` — list loop; loops may nest (slides →
  bullets, sections → items, experience → achievements). Inside a loop,
  `{{field}}` resolves against the item first, then outer items, then the
  root; `{{@index}}` is the 1-based index of the innermost loop; `{{.}}` is
  the scalar item itself.
- No conditionals or expressions. Optional visual states are precomputed
  CSS classes in the data (`bar_class`, `row_class`, `note_class`,
  `tag_class`, `slide_class`).
- Values are printed verbatim: number/currency/date formatting is the JSON's
  responsibility (write final strings, e.g. `"Rp163,725,000"`).
- Empty arrays are valid but must exist. Missing keys fail before rendering
  and list **every** missing path at once — fix them in one pass.

3. **Render:** `pagola render <template> --data <data.json> -o <out.pdf>`
   - `--keep-html <path>` saves the substituted HTML for debugging.
   - `--paper Letter` / `"297mm 210mm"` overrides the template hint.
   - `--engine <path>` overrides the binary; `pagola doctor` checks health.
   - For full decks: `pagola deck <deck.json> -o <out.pdf>` (also accepts
     `--keep-html <path>` and `--engine <path>`); a temporary rendered HTML
     is written beside the deck JSON so relative `assets/…` paths resolve
     and removed afterwards.

4. **Look-and-fix QA (required before reporting done):**
   - Rasterise every page, e.g. `scripts/preview.sh out.pdf /tmp/preview 110`
     (or `pdftoppm -png -r 110 out.pdf /tmp/preview/page`, `mutool draw`, or
     Python PyMuPDF; on macOS without those, `qlmanage -t` gives page 1).
   - Open the PNGs and **look at them**. Check against `references/review.md`:
     no clipping/overlap, page count matches expectation (invoice, quotation,
     letter, résumé, certificate, menu = 1; financial-report, proposal = 3;
     slides = 6; book = 4; report, newsletter = 2), table rows intact, no
     stranded headings, no `{{` placeholders.
   - Fix every blocking defect and the two weakest rubric scores, then
     re-render once. If no rasteriser exists, say plainly which pages were
     checked and how.

5. **Report back:** PDF path, page count / one-line summary, which template
   or what was customised, and — if you used example values or placeholder
   content — say so explicitly.

## Engine limits you must know

Full list with verified behaviour in `references/engine-limits.md`. Key ones:

- `blood-browser` is a CSS-subset engine, not Chromium: no JavaScript, no
  chart libraries, no CSS Grid. Use static CSS, flex, tables, and CSS/SVG
  charts.
- **Flex `gap` is ignored** (0.1.1 and 0.1.12); use `margin-right`/
  `margin-left` on children.
- `counter(page)` / `counter(pages)` work only in `@page` margin boxes, not
  in page content; `counter-reset: page` is not honoured.
- No external fonts/images/URLs; use system stacks (`Helvetica Neue/Arial`,
  `Georgia`) and local `assets/` SVGs. `@font-face` is untested.
- Templates always render with `--print-background` (CLI passes it); dark
  panels and gradients print correctly.
- Re-check page count after content edits: dense A4 pages can spill on
  Letter (18mm shorter) and a single extra line can push a 1-page document
  to 2 pages.
- **Decks are PDF only:** `pagola deck` produces 16:9 PDF slides; no PPTX,
  no animations or audio/video. Charts and diagrams are inline SVG computed
  from numeric JSON; every JSON string is escaped.

## Troubleshooting

- `blood-browser not found` → redo the Setup steps (download the pinned
  engine) or pass `--engine` / `BLOOD_BROWSER_BIN`.
- `missing data for placeholder: ...` → add those keys to the JSON; the list
  is complete, so fix all at once.
- `template not found: ...` → check spelling with `pagola templates`, or
  pass a path to your own `.html`.
- Content clipped on the right → a fixed width, negative margin, or oversized
  image exceeds the page margins; check the template width and padding.
- Blank trailing page → remove trailing whitespace/empty elements or empty
  page-break divs; put `break-before: page` on the next heading instead.
- Page 1 spills by a few millimetres → reduce chart height and vertical
  paddings first; never drop body text below 9.5pt.
- Total value invisible on a dark/red panel → a more specific rule is
  setting its colour to ink; set it to white explicitly (see `data-viz.md`).
- `"pagola" Not Opened` / `Apple could not verify "pagola" is free of
  malware` (macOS dialog, usually after a manual/browser download) → the
  unsigned binary is quarantined. Do not move it to Trash: re-run Setup
  (the curl path sets no quarantine), or from a terminal run
  `xattr -d com.apple.quarantine ~/.local/bin/pagola ~/.local/bin/blood-browser`
  and retry; `pagola doctor` from the agent's shell is unaffected either way.
- `pagola` binary will not execute at all (`Exec format error`,
  `GLIBC_x.xx not found`, killed with 137, or still blocked
  after de-quarantine — e.g. macOS < 14.4, Intel Mac with no engine build,
  managed-device policy) → use the Python fallback if `python3 --version`
  (Windows: `py --version`) works:
  `python3 ~/.local/share/pagola/pagola.py render <template> --data <data.json> -o <out.pdf>`
  (same flags; `doctor`/`templates`/`version` also work). The fallback has
  no `deck` generator — decks need the native binary; say so if asked. It
  still shells out to the same `blood-browser` engine: if the *engine*
  binary itself will not execute, stop and report that (no CLI can render).
- Windows protected your PC / SmartScreen on a manually downloaded copy →
  verify the SHA-256 first (Setup step 2), then More info → Run anyway.
  Copies the agent installs via `Invoke-WebRequest` normally carry no
  Mark-of-the-Web and do not prompt.
