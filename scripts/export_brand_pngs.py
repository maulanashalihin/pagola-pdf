#!/usr/bin/env python3
"""Export transparent PNGs from brand/*.svg (maintainer tool).

Needs Python with PyMuPDF (pymupdf/fitz). SVG sources are the master assets;
PNGs are regenerated from them at the widths below.
    python3 scripts/export_brand_pngs.py
"""
from pathlib import Path

try:
    import pymupdf as fitz
except ImportError:
    import fitz

ROOT = Path(__file__).resolve().parent.parent
BRAND = ROOT / "brand"

TARGETS = {
    "logo": 1800,
    "logo-dark": 1800,
    "mark": 512,
    "mark-dark": 512,
    "wordmark": 1400,
    "wordmark-dark": 1400,
    "icon": 1024,
}


def main():
    for name, width in TARGETS.items():
        svg = BRAND / f"{name}.svg"
        doc = fitz.open(str(svg))
        rect = doc[0].rect
        zoom = width / rect.width
        pix = doc[0].get_pixmap(matrix=fitz.Matrix(zoom, zoom), alpha=True)
        out = BRAND / f"{name}.png"
        pix.save(str(out))
        print(f"{out.relative_to(ROOT)}  {pix.width}x{pix.height}")


if __name__ == "__main__":
    main()
