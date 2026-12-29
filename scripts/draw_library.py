#!/usr/bin/env python3
"""Draw brand/library.png (1920x1080) from the current gallery first pages.

Maintainer tool: needs Pillow and macOS system fonts (Georgia / Helvetica).
Run after scripts/build_gallery.py whenever the template gallery changes:
    python3 scripts/draw_library.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
GALLERY = ROOT / "gallery"
OUT = ROOT / "brand" / "library.png"

W, H = 1920, 1080
PAPER = (242, 237, 227)
INK = (23, 19, 15)
MUTED = (107, 98, 89)
LINE = (216, 208, 196)
RED = (140, 31, 24)

ORDER = [
    "financial-report", "report", "proposal", "invoice", "quotation", "letter",
    "resume", "slides", "book", "certificate", "menu", "newsletter", "poster",
    "infographic",
]

FONT_CANDIDATES = {
    "serif_bold": ["/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
                   "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"],
    "serif": ["/System/Library/Fonts/Supplemental/Georgia.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"],
    "serif_italic": ["/System/Library/Fonts/Supplemental/Georgia Italic.ttf",
                     "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf"],
    "sans": ["/System/Library/Fonts/Helvetica.ttc",
             "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"],
    "sans_bold": ["/System/Library/Fonts/Helvetica.ttc",
                  "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"],
}


def font(kind, size):
    for p in FONT_CANDIDATES[kind]:
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            continue
    return ImageFont.load_default()


def tracked(draw, xy, text, fnt, fill, tracking=0):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + tracking
    return x


im = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(im)

# ---------- left column ----------
logo = Image.open(ROOT / "brand" / "logo.png").convert("RGBA")
lw = 430
lh = int(logo.height * lw / logo.width)
logo = logo.resize((lw, lh), Image.LANCZOS)
im.paste(logo, (92, 64), logo)

tracked(d, (104, 238), "THE LIBRARY", font("sans_bold", 17), MUTED, 3.2)

d.text((94, 278), "14", font=font("serif_bold", 214), fill=INK)
d.text((94, 512), "templates.", font=font("serif_bold", 96), fill=INK)
d.text((98, 628), "14 art directions.", font=font("serif_italic", 42), fill=MUTED)

lines = [
    "Reports & proposals",
    "Invoices, quotations & letters",
    "Slides & books",
    "Certificates & résumés",
    "Menus, posters & infographics",
]
y = 722
for line in lines:
    tracked(d, (104, y + 7), "—", font("sans_bold", 18), RED, 0)
    d.text((140, y), line, font=font("sans", 26), fill=INK)
    y += 46

tracked(d, (104, 994), "HTML TEMPLATES + JSON DATA · PRINT-READY PDF", font("sans_bold", 15), MUTED, 1.7)
tracked(d, (104, 1022), "GITHUB.COM/MAULANASHALIHIN/PAGOLA-PDF", font("sans_bold", 15), MUTED, 1.7)

# ---------- right grid: 14 templates + brand card ----------
gx, gy = 642, 64
cols, rows = 5, 3
gap = 16
cw = (W - gx - 64 - gap * (cols - 1)) // cols
ch = (H - gy - 64 - gap * (rows - 1)) // rows

cells = []
for name in ORDER:
    g = Image.open(GALLERY / f"{name}.png").convert("RGB")
    g.thumbnail((cw - 30, ch - 28), Image.LANCZOS)
    cells.append(("page", g))

# 14th cell: brand card
brand_cell = Image.new("RGB", (cw, ch), INK)
bd = ImageDraw.Draw(brand_cell)
mark = Image.open(ROOT / "brand" / "mark-dark.png").convert("RGBA")
mw = 66
mh = int(mark.height * mw / mark.width)
mark = mark.resize((mw, mh), Image.LANCZOS)
brand_cell.paste(mark, ((cw - mw) // 2, 58), mark)
bd.text((cw // 2, 152), "or your own", font=font("serif_italic", 30), fill=PAPER, anchor="ma")
bd.text((cw // 2, 192), "HTML", font=font("serif_bold", 46), fill=(255, 92, 116), anchor="ma")
tracked(bd, (cw // 2 - 74, 254), "COPY · EDIT · RENDER", font("sans_bold", 13), (185, 171, 158), 1.4)
cells.append(("brand", brand_cell))

for i, (kind, cell_im) in enumerate(cells):
    r, c = divmod(i, cols)
    x = gx + c * (cw + gap)
    y = gy + r * (ch + gap)
    if kind == "page":
        d.rectangle([x, y, x + cw, y + ch], fill=(251, 248, 242), outline=LINE)
        px = x + (cw - cell_im.width) // 2
        py = y + (ch - cell_im.height) // 2
        im.paste(cell_im, (px, py))
        d.rectangle([px, py, px + cell_im.width - 1, py + cell_im.height - 1], outline=(226, 219, 208))
    else:
        im.paste(cell_im, (x, y))

im.save(OUT, optimize=True)
print(f"wrote {OUT} ({W}x{H})")
