# Changelog

## Unreleased

- **Homebrew tap (`maulanashalihin/pagola`).** `brew install pagola`
  installs the CLI (templates/examples/references/gallery under
  `share/pagola`) plus the pinned `blood-browser` engine; canonical
  formulas live in `homebrew/Formula/` here and in the `homebrew-pagola`
  tap repo. Template discovery now also searches executable-relative
  locations (`<exe>/../share/pagola/templates`, `<exe>/templates`) so
  keg/tarball/checkout layouts work from any cwd, and `pagola update`
  refuses Homebrew (Cellar) installs, pointing at `brew upgrade pagola`
  (mirrored in `pagola.py`).

## 0.12.0 — 2026-12-29

- **`pagola update` self-update.** Downloads the latest GitHub release for
  the detected platform (darwin/linux/windows assets), verifies the
  tarball SHA-256 before extracting, and atomically replaces the CLI
  binary plus the installed share payload; `--check` only reports
  current vs latest (exit 1 when an update is available). Implemented in
  the native binary (fixed-argument `curl`/`tar`/`shasum`/`sha256sum`/
  `certutil` — Blood stdlib has no TLS/SHA-256) and mirrored in the
  `pagola.py` fallback (urllib, with a system-CA retry for Pythons that
  ship without a default CA bundle). The `blood-browser` engine is not
  replaced; `pagola doctor` + Setup remain the engine path.

## 0.11.0 — 2026-12-29

- **New `pagola deck` generator (16:9 PDF decks).** Native Blood subcommand
  (`src/deck.blood`) that turns one JSON file into a full slide deck of any
  length — **PDF only**, no PPTX. **18 slide layouts**: cover, section,
  statement, kpi, image-split, image-full, image-grid, list, compare,
  table, chart, flow, timeline, matrix, funnel, gantt, quote, closing.
  All copy is HTML-escaped; required fields, table cell counts, chart series
  lengths and layout item ranges are validated before rendering.
- **7 inline-SVG chart types** with geometry computed from raw numbers:
  column (grouped), bar (ranked/grouped), line (multi-series with end
  labels), area, donut (legend + centre text), stacked (100%), waterfall
  (bridge with `total_indices`, negatives supported). Zero baselines, clean
  nice-step axes, direct labels, unit and source lines.
- **5 diagram types** as generated SVG/HTML: `flow` (flowchart, 2–5 steps),
  `timeline` (2–6 milestones), `matrix` (2×2), `funnel` (proportional bars),
  `gantt` (roadmap grid, 1-based start/span). Optional `theme` overrides
  ink/paper/accent/muted/faint/sand.
- **Image-led slides + asset workflow.** `image-split` (left/right photo
  panel), `image-full` (scrim + label/credit), `image-grid` (2–4 photos),
  optional cover photo; local relative `assets/…` paths and `focus` crop
  control. `references/media.md` gains "Slide imagery (16:9 decks)" (shot
  list, landscape stock search with `blood-browser`, resolution, calm zones,
  credits); no separate asset-browsing skill is needed.
- **Playbook + sample.** `references/slides.md` (workflow, full field
  schema, chart/diagram rules, limits, QA rubric), visual shelf
  `references/slides/sheet-1.jpg`, and a 21-slide operating-review sample:
  `examples/deck.json` + `examples/deck.pdf` with six Pexels images in
  `examples/assets/deck/` (`SOURCES.md` records credits). `gallery/deck.png`
  preview added; the 14-template gallery overview is unchanged.
- **CLI/docs/tests:** `pagola deck <deck.json> -o <out.pdf> [--engine]
  [--keep-html]`; SKILL/README/document-types/craft/technique docs updated;
  Linux CI smoke-renders the sample deck; `blood test` covers deck build,
  escaping, all chart types and validation errors.
- **Python fallback CLI (`pagola.py`).** The release tarballs now also carry
  a stdlib-only Python implementation of `render`/`doctor`/`templates`/
  `version` (same semantics as the native binary; no `deck`), for machines
  where the unsigned native binary will not execute (wrong architecture,
  older macOS/glibc, Gatekeeper/Smart App Control). `SKILL.md` Setup also
  de-quarantines (`xattr`/`Unblock-File`) the installed binaries, and
  Troubleshooting documents the Gatekeeper dialog, exec-format/glibc
  failures, and when to use the fallback. The `blood-browser` engine itself
  remains a native binary.
- **macOS deployment floor 14.4.** Release builds set
  `MACOSX_DEPLOYMENT_TARGET=14.4` with `--target macos-*` (the toolchain
  default was macOS 15.0; 14.4 is its floor), so the macOS binary runs on
  Sonoma and later.

## 0.10.0 — 2026-12-29

- **Rebrand: blood-pdf → Pagola.** The product is now **Pagola**; "PDF" is a
  descriptor only (`pagola-pdf` repo, `pagola.dev` + `pagolapdf.com`,
  tagline "Print-ready PDFs from HTML + JSON"). New identity in `brand/`:
  Inter ExtraBold wordmark whose "o" is a press-red disc with a folded page
  corner, standalone `mark` (light/dark), one-colour `wordmark`, ink-tile
  `icon`, refreshed `banner.png`, `readme-{light,dark}.png` and
  `library.png` promos drawn from the current 14-template gallery. The old
  page/fold/drop mark is retired.
- **CLI renamed `pagola`.** Blood package/namespace `blood_pdf` → `pagola`;
  binary `blood-pdf` → `pagola`; template paper hint
  `<!-- blood-pdf:paper … -->` → `<!-- pagola:paper … -->`; env
  `BLOOD_PDF_TEMPLATES` → `PAGOLA_TEMPLATES`; install share dir
  `~/.local/share/pagola`; skill/plugin folder `pagola` (plugin under
  `plugins/pagola/`).
- **Repo renamed `pagola-pdf`.** Release tarballs
  `pagola-pdf-<version>-<os>-<arch>.tar.gz`, skill zip
  `pagola-skill-<version>.zip`; README, SKILL, references, scripts, CI and
  release workflows updated for the new name; `PLAN.md` / `APPROACHES.md`
  keep the old name as history.
- **Intro film rebuilt as Pagola (50.0 s).** Same 50 s edit, now with the
  Pagola logo, `pagola render invoice` command, 14-template wall (adds the
  `infographic` card and a new freeform card), 14 art directions, and the new
  `github.com/maulanashalihin/pagola-pdf` close. VO1/VO2 regenerated for
  “Pagola” / “Fourteen”; VO6 splices the new “Pagola.” into the existing
  close tail. Scene 5 now presents only the **600 KB pagola CLI binary**
  (no frameworks, no toolchain) and its VO5 was regenerated; the separate
  `blood-browser` engine is no longer counted in the on-screen size.
  A one-frame thumbnail (`brand/library.png`, also exported as
  `video/pagola-intro-thumbnail.png`) is prepended as frame 0 so WhatsApp/X
  previews show the template library instead of an empty frame (audio
  delayed by the same frame). Posters and `video/intro/script.md` refreshed.

## 0.9.0 — 2026-12-29

- **Poster split into two templates — art-led `poster` and data-led
  `infographic`.** The old editorial data poster becomes the built-in
  `infographic` (A4, 4 layouts via `layout`: `pulse`, `hero`, `bars`,
  `timeline`; editorial title + deck, hero stat, proportional bar band,
  3-stat ledger, source footer). The new `poster` is art-led (A3
  full bleed) with all four models in one template via the `layout` field
  (`scrim` / `band` / `window` / `split`; example uses `band`): artwork,
  oversized title, date/venue/CTA grid, footer. `examples/poster.*` and
  `examples/infographic.*` updated; gallery, README, SKILL, plugin copy and
  brand promos refreshed for 14 templates.
- **Poster playbook + layout shelf.** `references/poster.md` (brief → pick
  one of 4 layouts by eye → get real artwork → full-bleed → rubric →
  deliver), `references/posters/` (Full-Bleed Scrim, Band, Art Window,
  Split Column) + `sheet-1.jpg`, `sample.json` and fresh Pexels sample art
  (`posters/assets/`, credits in `posters/assets/SOURCES.md`); shared art shelf moved to
  `references/media.md` + `references/media-sheet.jpg` with poster search
  zones, resolution and prompt guidance.
- **Infographic playbook + layout shelf.** `references/infographic.md`
  (verified data + source rules, chart geometry, rubric) and
  `references/infographics/` (Pulse, Hero Stat, Ranked Bars, Timeline) +
  `sheet-1.jpg`, `sample.json`.
- **More use-case QA:** every new template rendered across 6 content
  scenarios (concert, film, conference, exhibition, public run, dance for
  poster; water, startup, heatwave, literacy, plastic, transit for
  infographic) and all 4 reference layouts rendered as single pages.
- **Release plumbing:** `SECURITY.md` now ships in every release tarball;
  CI smoke renders `poster` and `infographic` on Linux and Windows; local
  packaging archives committed `video/` files only (never untracked drafts).

## 0.8.1 — 2026-12-29

- **Brand promos refreshed from the current gallery.** `brand/banner.png`
  (1280×640 GitHub social preview) now shows six current template pages on
  a flat ink ground; `brand/readme-light.png` / `brand/readme-dark.png`
  collage the current gallery pages; new `brand/library.png` (1920×1080)
  replaces the old video poster in the README. Removed old arcs/gradient/
  “one design system” copy.
- **Brand scripts:** `scripts/draw_readme_banner.mjs` rewritten to
  composite real `gallery/*.png` pages; new `scripts/draw_library.py`
  draws the README library poster; `brand/README.md` documents the
  regeneration commands.
- README banner alt/intro wording updated (no “one design system”).
  Engine stays pinned at `blood-browser 0.1.12`; Blood toolchain `0.0.25`.
## 0.8.0 — 2026-12-29

- **Template names are now English** (breaking rename, no aliases):
  `laporan` → `financial-report`, `surat` → `letter`, `buku` → `book`;
  asset `templates/assets/buku-cover.webp` → `book-cover.webp`. Template
  files, examples, gallery previews, CLI descriptions, CI workflows,
  scripts and documentation updated together. Use `blood-pdf templates`
  for the current list.
- **Template resolver fix:** bare template names now resolve only in the
  template directories, so `blood-pdf render financial-report` can no
  longer collide with a local `financial-report/` folder in the current
  working directory; explicit paths (`*.html` or paths with a separator)
  still resolve from the working directory.
- **Interior sample/docs localized:** the English novella sample in
  `references/interiors/` now uses `Chapter 1` / `Chapter 2` labels
  (was `Bab 01/02`); sheet regenerated. Engine stays pinned at
  `blood-browser 0.1.12`; Blood toolchain `0.0.25`.
## 0.7.0 — 2026-12-29

- **All 13 templates redesigned with distinct art directions — no house
  template.** Each document now looks made for its genre instead of sharing
  one ink + blood-red kit:
  - `poster` rebuilt as an editorial/Swiss data poster (paper ground,
    oversized Helvetica title, bespoke SVG data-bar band, hairline info
    grid, flat ink footer).
  - `slides` rebuilt as a narrative 6-slide deck with six different
    layouts: dark cover, serif statement + metric ledger, horizontal bar
    chart, comparison table, full-bleed quote, closing priorities.
  - `certificate` letterpress composition with guilloche rosette + monogram
    seal; `resume` monochrome editorial CV; `menu` bistro typographic menu
    (no dotted leaders/red prices); `letter` ink-only classic letterhead.
  - `invoice` and `quotation` quiet accountancy stationery (ruled totals,
    plain status — no PAID stamp/payment contradiction, no banner/panel);
    `report` editorial management memo; `financial-report` pine-green editorial
    annual report; `proposal` consulting proposal with navy hero panel;
    `newsletter` journal with cover story + real page-2 dispatches.
- **Book interior skill** (from `464f960`): `references/book-interior.md`
  playbook + `references/interiors/01-novel-front.html` /
  `01-novel-body.html` (front matter, flowing prose, quiet chapter openers,
  running heads/folios, TOC two-pass); `book` interior rebuilt as book
  prose (no slide-card chapters).
- **Skill guidance rewritten against template/AI slop:** `references/craft.md`
  (art directions, anti-slop blocking rules, updated tables/charts/genre
  expectations), `references/review.md` (slop blocking + updated rubric),
  `SKILL.md`, `document-types.md`, `techniques/INDEX.md`, `examples/INDEX.md`,
  README, gallery overview and `scripts/build_gallery.py`.
- Example schemas updated for `slides` (6 narrative sections), `newsletter`
  (`stories_label`, `stories[].body`), `certificate` (`issuer.monogram`) and
  `poster` (`event.host`, no watermark). Engine stays pinned at
  `blood-browser 0.1.12`; Blood toolchain `0.0.25`.
## 0.6.9 — 2026-12-29

- **Book-cover studio in the skill.** New `references/book-cover.md`
  playbook (brief → pick layout by eye → get artwork → fit type →
  full-bleed build → look-and-fix rubric 1–10 → deliver) and
  `references/covers/`: six curated image-led layouts (Title Zone, Scrim,
  Ink Band, Top Art Band, Gallery Plate, Arch), each a complete HTML file
  with `{{book.*}}` placeholders, contact sheets (`sheet-1.jpg`,
  `sheet-2.jpg`) and sample art.
- **Cover art shelf (`references/covers/media.md`).** Photo-search
  workflow (shot list → queries → portrait filter → licence/resolution
  checks), searching via the bundled `blood-browser` (`links`, `screenshot`,
  `text`), a 16-photo free Pexels shelf with variants, other free stock
  sources, illustration sources (open-license libraries and public-domain
  archives), image-generation prompts, and art rules (2:3, 300 dpi note).
- **`book` template cover rebuilt** as the image-led Title Zone layout
  with a bundled illustration (`templates/assets/book-cover.webp`), and
  full-bleed in one render (3 mm bottom strip keeps page numbers).
- **Full-bleed cover workflow documented** in `references/engine-limits.md`
  (separate cover render with `@page { margin: 0 }` + `pdfunite` merge;
  verified that named pages, `@page :first` margin overrides and negative
  margins are ignored by the engine).
- README Benchmarks refreshed for the Blood binary (0.03 s warm) and the
  xhtml2pdf row added. Engine stays pinned at blood-browser 0.1.12.
## 0.6.8 — 2026-12-28

- **CLI rewritten in Blood; Python removed from the product.** `blood-pdf`
  is now a native binary built from `src/main.blood` (`blood build`),
  with the same JSON+HTML behavior as the former Python CLI (verified:
  all 13 templates render text-identical PDFs). No Python runtime, no
  shell installer, no launchers — setup is the markdown in `SKILL.md`,
  executed by the agent with its native shell (bash/PowerShell).
- **Per-platform release binaries:** darwin-arm64 built locally by
  `scripts/package-release.sh`; Linux x64/arm64 and Windows x64 built by
  `.github/workflows/release.yml` on native runners (Blood cannot
  cross-compile to Linux/Windows from macOS without sysroots). The old
  plain/platform-mixed tarball and `install.sh` are gone.
- Tests move to Blood (`blood test`, `src/main_tests.blood`); CI builds
  from source on Ubuntu and Windows (macOS runner dropped — it queues
  too long). The Windows CI job verifies the pinned engine checksum,
  the native `.exe`, rendering, and `doctor` on a real Windows runner.

## 0.6.7 — 2026-12-28

- **Windows terminal launchers:** the extensionless shebang CLI cannot run
  in native PowerShell/cmd, so installs on Windows now also place
  `blood-pdf.cmd`/`blood-pdf.ps1` shims (prefer `py -3`, fall back to
  `python`, exit code preserved; the shims invoke the extensionless
  script by path, no renamed copy) in the bin dir —
  via the SKILL.md PowerShell setup and via `install.sh` on Windows.
  Release tarballs ship the shims alongside the CLI; the Unix layout is unchanged.

## 0.6.6 — 2026-12-28

- **Markdown-driven setup; no installer script required.** The `SKILL.md`
  Setup section is now self-contained instructions the agent executes with
  its native shell: check-first (no reinstall of a healthy toolchain),
  download + checksum-verify the release tarball and the pinned
  blood-browser engine (per-platform assets and SHA-256 pins spelled
  out), install CLI/share (plus a `blood-pdf.cmd` shim on Windows),
  register the skill in detected agent skills directories (bash and
  PowerShell loops), and verify with `blood-pdf doctor`. Windows is now
  a first-class PowerShell path instead of Git-Bash-only. `install.sh`
  remains as an optional, tested Unix convenience installer implementing
  the same steps.

## 0.6.5 — 2026-12-28

- **No reinstall when already installed:** `install.sh` fast-paths a
  healthy same-version install — no tarball/engine download, no payload
  copy — while still ensuring skill registration, PATH, and the doctor
  check. `--force` reinstalls anyway. The `SKILL.md` Setup now starts
  with the same check (`blood-pdf version` + `blood-pdf doctor`) before
  downloading anything, so re-running the setup prompt on a set-up
  machine is a no-op apart from skill registration.

## 0.6.4 — 2026-12-28

- **Setup now registers the skill:** the agent setup prompt (and any
  `./install.sh` run) registers blood-pdf as a skill in every detected
  agent skills directory (`~/.claude/skills`,
  `~/.config/opencode/skills`, `${CODEX_HOME:-~/.codex}/skills`,
  `~/.agents/skills` — only where that agent's config already exists),
  assembling `SKILL.md` + `references/` + `gallery/` +
  `examples/INDEX.md` from the installed share dir, so future agent
  sessions load it automatically. `--uninstall` removes the registrations
  too. Previously setup only copied docs to `~/.local/share/blood-pdf/`.
- README gains a Benchmarks section (re-run of the six-renderer study plus
  blood-pdf vs WeasyPrint on the shipped templates) and a shorter setup
  prompt: `SKILL.md` Setup is the single source of truth.
- Installer smoke test covers skill registration in a detected agent dir,
  the no-agent-dir case, and `--uninstall` cleanup.

## 0.6.3 — 2026-12-28

- **Intro video:** 44.9-second 1080p30 English film at
  `video/blood-pdf-intro.mp4` (+ poster). Shows the logo, 13-template wall,
  art-direction statement (ink, hairlines, blood red), JSON → one command →
  page-QA workflow, engine stats (24 MB binary, 0.01 s invoice render) and
  closing CTA. Voiceover generated with ElevenLabs CLI 1.21.0 (Eleven v4
  model, word-level timestamps); motion graphics drawn by Arteria from
  `video/intro/scene.json`; voiceover mixed with ffmpeg (`loudnorm -16 LUFS`).
- Source committed under `video/intro/` (scene JSON, template card assets,
  per-scene voice clips, mixed voiceover, script/timing notes); README gains
  a clickable poster section; release tarball and GitHub release ship the
  MP4 and poster.

## 0.6.2 — 2026-12-28

- **Theme-aware README hero banner:** replaced the single transparent logo
  header (illegible in GitHub dark mode) with a 1600×460 editorial banner
  drawn with [Bediz](https://github.com/code-a-man/bediz):
  `brand/readme-light.png` and `brand/readme-dark.png`. The README picks the
  matching variant via `<picture>` + `prefers-color-scheme`.
- Added `scripts/draw_readme_banner.mjs` (Bediz source for both banners),
  documented the banner workflow in `brand/README.md`, and added tests for
  the new brand assets and the README `<picture>` block.

## 0.6.1 — 2026-12-28

- **Brand identity:** new logo — a document page in ink with a deep-burgundy
  fold and a single blood-red drop, paired with an Inter ExtraBold wordmark
  (outlined to SVG paths) and red hyphen. Added `brand/` with light/dark
  lockups (`logo`, `mark`, `wordmark` in SVG + transparent PNG), a 1280×640
  social banner (`banner.html` source + `banner.png`), `OFL-Inter.txt`, and
  usage rules in `brand/README.md`.
- README now opens with the centered logo; gallery brand card uses the
  real mark; release tarballs ship `brand/`.
- Test suite checks brand assets exist; version consistency covers 0.6.1.

## 0.6.0 — 2026-12-28

- **Self-contained installer:** `install.sh` now downloads the pinned
  public `blood-browser` 0.1.12 release for macOS arm64, Linux x64/arm64,
  and Windows x64 when no engine is on PATH, verifies its SHA-256 against
  built-in pins, and unpacks it. `BLOOD_BROWSER_BIN` / `BLOOD_BROWSER_URL`
  overrides remain, and every download path is checksum-verified.
- **English throughout:** all CLI and installer messages are now English;
  `missing data for placeholder` matches the troubleshooting guide.
- **Complete installation:** release tarball and installer now ship
  `examples/`, `gallery/`, `references/`, and `SKILL.md` into
  `~/.local/share/blood-pdf/`; examples are usable straight after install.
- **Letter QA fixed:** `financial-report` uses a single-line hero title so the
  example fits both A4 and Letter in 3 pages (callout no longer spills).
- **7 new templates (13 total):** `report` (general business report),
  `proposal` (3-page project proposal with Gantt timeline and ink glance
  band), `quotation` (dark banner, red total panel, acceptance lines),
  `resume` (one-page editorial CV with tinted sidebar), `certificate`
  (A4 landscape frame with seal), `menu` (cream full-bleed sheet with
  dotted leaders), and `newsletter` (2-page editorial with dark sidebar) —
  each with example JSON, rendered PDF, gallery preview, and tests.
- **Skill reference library:** `references/craft.md` (rules with numbers),
  `references/review.md` (blocking defects + 1–10 rubric + fix loop),
  `references/engine-limits.md` (verified CSS support/gaps),
  `references/document-types.md` (when to use which template), and
  `references/techniques/` (layout, data-viz, decorative recipes);
  `scripts/preview.sh` rasterises PDFs for visual QA.
- **Claude plugin packaging:** `.claude-plugin/marketplace.json`,
  `plugins/blood-pdf/.claude-plugin/plugin.json`, synced skill folder, and
  `blood-pdf-skill-<version>.zip` release asset; `gallery/overview.png`
  contact sheet embedded in README.
- **Tests:** all 13 templates rendered with page-count + MediaBox checks,
  Letter paper check for `financial-report`/`invoice`/`letter`, repository
  consistency tests (examples/gallery/index/skill sync/version), installer
  smoke checks for shipped examples/gallery/references.

## 0.5.0 — 2026-12-28

- Full visual redesign of all six templates around an editorial
  ink-and-blood system: warm-black ink and hairline rules carry the pages,
  blood red is reserved as accent, and each document class follows its own
  genre conventions — annual-report tables with ink-dark grand-total rows
  (financial-report), a fintech-style invoice with circular status stamp and dark
  total panel, law-firm letter typography with signature line (letter),
  keynote slides with one hero statistic per slide and a gradient title
  slide with arc cover art, a framed book cover with centered pull-quotes
  (book), and a Swiss-style A3 poster with ruled info rows and an outline
  watermark (poster)
- Slides: decorative progress rings removed (they duplicated the hero
  stat); example data cleaned accordingly (`ring_dash`/`ring_value` dropped)
- Print-craft fixes: book pull-quotes no longer spill onto a blank page,
  invoice grand-total contrast fixed, example PDFs and product gallery
  re-rendered from the new templates

## 0.4.0 — 2026-12-28

- Visual component vocabulary across templates: KPI sparklines (financial-report),
  SVG progress ring + cover art (slides), drop caps and pull-quotes (book),
  status stamp (invoice), background art (poster), book ornament asset
- Template assets resolve relative to the template file (rendered HTML is
  now written beside the template during rendering)
- SKILL.md gains design guidance: hierarchy, component catalog, typography,
  page rhythm, and print-craft rules for agents producing documents

## 0.3.0 — 2026-12-28

- Rebrand to the Blood identity: the previous generic navy/teal palette is
  replaced across all templates by blood red (`#e0112e` accents, `#8f0e22`
  bands/headers) with rose tints; green is kept only for positive financial
  deltas. Example PDFs and the product gallery re-rendered accordingly.

## 0.2.0 — 2026-12-28

- New templates for every paper class in the AGENTS.md standard:
  `slides` (16:9 presentation deck), `book` (A5 book with binding margins),
  and `poster` (A3 event poster), each with example data in `examples/`
- Template engine: nested `{{#each}}` loops (slides → bullets,
  chapters → paragraphs) and per-template paper hints
  (`<!-- blood-pdf:paper … -->`, overridden by `--paper`)
- Document templates no longer lock `@page size`, so `--paper Letter`
  (and other sizes) actually take effect on `financial-report`/`invoice`/`letter`
- `blood-pdf templates` lists a one-line description per built-in template
- Tests: nested-loop and paper-hint units, real-engine MediaBox assertions
  for all six templates

## 0.1.0 — 2026-12-28

First release. The foundation is the HTML-via-blood-browser approach
promoted from the `exp/html-blood-browser` research branch
(see `APPROACHES.md`).

- `blood-pdf` CLI (Python ≥3.9, stdlib only): `render`, `doctor`,
  `templates`, `version` commands
- Built-in template engine: HTML-escaped `{{dotted.path}}` substitution,
  `{{#each}}` loops with `{{@index}}`, aggregated missing-key errors
- `financial-report`, `invoice`, and `letter` templates + example data in `examples/`
- Installer: one command installs a checksum-verified release tarball
  (from a checkout or standalone), ensures the `blood-browser` 0.1.1 engine,
  handles PATH, supports `--uninstall`, and smoke-tests via `doctor`;
  packaging via `scripts/package-release.sh`, verified by `tests/install_smoke.sh`
- `SKILL.md`: setup and usage instructions for AI agents
- Test suite (`tests/`) with a stub engine + real-engine smoke render when available
