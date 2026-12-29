#!/usr/bin/env bash
# Rasterise PDF pages to PNG for visual QA (look-and-fix loop).
#
# usage: scripts/preview.sh <file.pdf> [outdir] [dpi]
#
# Tries, in order:
#   pdftoppm (poppler)      -> all pages
#   mutool draw (mupdf)     -> all pages
#   Python + PyMuPDF (fitz) -> all pages (uses $PYTHON, else python3/python)
#   macOS qlmanage / sips   -> first page only (prints a warning)
set -euo pipefail

if [ $# -lt 1 ]; then
  echo "usage: $0 <file.pdf> [outdir] [dpi]" >&2
  exit 2
fi
PDF="$1"
OUT="${2:-${TMPDIR:-/tmp}/pagola-preview}"
DPI="${3:-110}"
[ -f "$PDF" ] || { echo "error: PDF not found: $PDF" >&2; exit 1; }
PDF_ABS="$(cd "$(dirname "$PDF")" && pwd)/$(basename "$PDF")"
mkdir -p "$OUT"
rm -f "$OUT"/page-*.png "$OUT"/*.pdf.png.keep 2>/dev/null || true

created=""
if command -v pdftoppm >/dev/null 2>&1; then
  pdftoppm -png -r "$DPI" "$PDF_ABS" "$OUT/page"
  created="$(ls "$OUT"/page-*.png 2>/dev/null || true)"
elif command -v mutool >/dev/null 2>&1; then
  mutool draw -q -r "$DPI" -o "$OUT/page-%d.png" "$PDF_ABS" >/dev/null
  created="$(ls "$OUT"/page-*.png 2>/dev/null || true)"
else
  PY_BIN=""
  for cand in "${PYTHON:-}" python3 python; do
    [ -n "$cand" ] || continue
    if command -v "$cand" >/dev/null 2>&1 && "$cand" -c "import importlib.util,sys; sys.exit(0 if (importlib.util.find_spec('pymupdf') or importlib.util.find_spec('fitz')) else 1)" >/dev/null 2>&1; then
      PY_BIN="$cand"; break
    fi
  done
  if [ -n "$PY_BIN" ]; then
    "$PY_BIN" - "$PDF_ABS" "$OUT" "$DPI" <<'PY'
import sys
try:
    import pymupdf as fitz
except ImportError:
    import fitz
pdf, out, dpi = sys.argv[1], sys.argv[2], int(sys.argv[3])
doc = fitz.open(pdf)
for i, page in enumerate(doc, 1):
    page.get_pixmap(dpi=dpi).save(f"{out}/page-{i}.png")
print(f"rasterised {len(doc)} page(s)")
PY
    created="$(ls "$OUT"/page-*.png 2>/dev/null || true)"
  elif command -v qlmanage >/dev/null 2>&1; then
    base="$(basename "$PDF_ABS")"
    qlmanage -t -s $((DPI * 12)) -o "$OUT" "$PDF_ABS" >/dev/null 2>&1 || true
    if [ -f "$OUT/$base.png" ]; then
      mv "$OUT/$base.png" "$OUT/page-1.png"
      created="$OUT/page-1.png"
      echo "warning: qlmanage rasterises page 1 only; inspect other pages in a PDF viewer or install poppler/PyMuPDF." >&2
    fi
  elif command -v sips >/dev/null 2>&1; then
    sips -s format png "$PDF_ABS" --out "$OUT/page-1.png" >/dev/null 2>&1 || true
    [ -f "$OUT/page-1.png" ] && created="$OUT/page-1.png"
    echo "warning: sips rasterises page 1 only; inspect other pages in a PDF viewer or install poppler/PyMuPDF." >&2
  fi
fi

if [ -z "$created" ]; then
  echo "error: no PDF rasteriser available (need pdftoppm, mutool, Python PyMuPDF, or macOS qlmanage/sips)." >&2
  echo "Open the PDF in any viewer and inspect every page manually." >&2
  exit 1
fi

count="$(printf '%s\n' "$created" | grep -c . || true)"
echo "$OUT"
echo "created $count PNG(s) in $OUT — open and look at them before delivering."
