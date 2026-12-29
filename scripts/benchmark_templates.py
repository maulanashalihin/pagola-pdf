#!/usr/bin/env python3
"""Benchmark the shipped templates across HTML engines on identical input.

Every HTML engine receives the *same* filled HTML file, produced once by
`pagola render <template> --data examples/<template>.json --keep-html`.
Each engine runs its own native backend — no Python engine is routed through
pagola/blood-browser:
    pagola  → Blood binary + blood-browser engine
    weasyprint → WeasyPrint CLI (HTML/CSS)
    xhtml2pdf  → xhtml2pdf (HTML → ReportLab)
    chromium   → Chromium via Playwright (headless shell)

Maintainer tool. Needs `pagola` on PATH (or ~/.local/bin), `weasyprint`,
and a Python with `xhtml2pdf`, `reportlab`, `playwright` (+ its Chromium
build), `pypdf`, and optionally `psutil` installed (the research venv under
financial-report/.venv qualifies). Run on macOS for the /usr/bin/time -l
memory measurement:

    financial-report/.venv/bin/python scripts/benchmark_templates.py
    financial-report/.venv/bin/python scripts/benchmark_templates.py \
        --templates financial-report invoice --runs 5
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_TEMPLATES = ["financial-report", "invoice"]

XHTML2PDF_RUNNER = """\
import sys
from pathlib import Path
from xhtml2pdf import pisa
src, dst = Path(sys.argv[1]), Path(sys.argv[2])
with src.open("rb") as f, dst.open("wb") as out:
    result = pisa.CreatePDF(f, dest=out, encoding="utf-8")
if result.err:
    sys.exit(1)
"""

CHROMIUM_RUNNER = """\
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
src, dst = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto(src.as_uri(), wait_until="load")
    page.pdf(path=str(dst), prefer_css_page_size=True, print_background=True)
    browser.close()
"""

TIME_L = Path("/usr/bin/time")
MAX_RSS_RE = re.compile(r"maximum resident set size")


def which_pagola() -> str:
    found = shutil.which("pagola")
    if found:
        return found
    local = Path.home() / ".local/bin/pagola"
    return str(local) if local.exists() else "pagola"


def run(cmd: list[str], stdout=subprocess.DEVNULL) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=ROOT, stdout=stdout, stderr=subprocess.DEVNULL)


def run_timed(cmd: list[str]) -> float:
    t0 = time.perf_counter()
    proc = run(cmd)
    elapsed = time.perf_counter() - t0
    if proc.returncode != 0:
        raise RuntimeError(f"command failed ({proc.returncode}): {' '.join(cmd[:2])}")
    return elapsed


def max_rss_mb(cmd: list[str]) -> float | None:
    """Peak RSS in MB from /usr/bin/time -l (macOS); None if unavailable."""
    if not TIME_L.exists():
        return None
    try:
        proc = subprocess.run(
            [str(TIME_L), "-l", *cmd], cwd=ROOT,
            stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True,
        )
    except OSError:
        return None
    for line in proc.stderr.splitlines():
        if MAX_RSS_RE.search(line):
            parts = line.split()
            # macOS prints "<bytes> maximum resident set size"; Linux prints
            # "<KB> maximum resident set size" — handle macOS here.
            return int(parts[0]) / (1024 * 1024)
    return None


def pdf_info(path: Path) -> tuple[str, int | None]:
    size = path.stat().st_size
    pages = None
    try:
        from pypdf import PdfReader
        pages = len(PdfReader(str(path)).pages)
    except Exception:
        pass
    if size >= 1024 * 1024:
        human = f"{size / (1024 * 1024):.1f} MB"
    else:
        human = f"{round(size / 1024)} KB"
    return human, pages


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--templates", nargs="+", default=DEFAULT_TEMPLATES)
    parser.add_argument("--runs", type=int, default=5)
    parser.add_argument("--python", default=sys.executable,
                        help="Python with xhtml2pdf/playwright (default: this interpreter)")
    parser.add_argument("--memory-runs", type=int, default=3)
    args = parser.parse_args()

    python = args.python
    tmp = Path(tempfile.mkdtemp(prefix="pagola-bench-"))
    (tmp / "xhtml2pdf_runner.py").write_text(XHTML2PDF_RUNNER, encoding="utf-8")
    (tmp / "chromium_runner.py").write_text(CHROMIUM_RUNNER, encoding="utf-8")
    blood = which_pagola()
    engines = ["pagola", "xhtml2pdf", "chromium", "weasyprint"]

    try:
        for template in args.templates:
            html = tmp / f"{template}.html"
            run([blood, "render", template, "--data", f"examples/{template}.json",
                 "-o", str(tmp / f"{template}-blood.pdf"), "--keep-html", str(html)])
            # keep template-relative assets (book cover) resolvable
            assets = ROOT / "templates/assets"
            if assets.exists() and not (tmp / "assets").exists():
                os.symlink(assets, tmp / "assets")
            cmds = {
                "pagola": [blood, "render", template, "--data",
                              f"examples/{template}.json", "-o",
                              str(tmp / f"{template}-blood.pdf")],
                "weasyprint": ["weasyprint", str(html), str(tmp / f"{template}-weasy.pdf")],
                "xhtml2pdf": [python, str(tmp / "xhtml2pdf_runner.py"), str(html),
                              str(tmp / f"{template}-xhtml.pdf")],
                "chromium": [python, str(tmp / "chromium_runner.py"), str(html),
                             str(tmp / f"{template}-chromium.pdf")],
            }
            out_paths = {
                "pagola": tmp / f"{template}-blood.pdf",
                "weasyprint": tmp / f"{template}-weasy.pdf",
                "xhtml2pdf": tmp / f"{template}-xhtml.pdf",
                "chromium": tmp / f"{template}-chromium.pdf",
            }
            print(f"\n## {template} ({args.runs} warm runs)")
            print("| Engine | Compose (median) | Max RSS | PDF size | Pages |")
            print("|---|---|---|---|---|")
            for engine, cmd in cmds.items():
                try:
                    run(cmd)  # warm-up
                    times = [run_timed(cmd) for _ in range(args.runs)]
                except (RuntimeError, OSError) as exc:
                    print(f"| {engine} | failed: {exc} | | | |")
                    continue
                mems = [max_rss_mb(cmd) for _ in range(args.memory_runs)]
                mems = [m for m in mems if m is not None]
                mem = f"{statistics.median(mems):.0f} MB" if mems else "—"
                size, pages = pdf_info(out_paths[engine])
                print(f"| {engine} | {statistics.median(times):.2f}s | {mem} | {size} | {pages or '—'} |")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
