#!/usr/bin/env python3
"""Build gallery/ page previews and overview.png from examples/*.pdf.

Maintainer tool: needs Python with PyMuPDF (pymupdf/fitz) and Pillow.
Run after re-rendering examples:
    python3 scripts/build_gallery.py
"""
from pathlib import Path

try:
    import pymupdf as fitz
except ImportError:  # older PyMuPDF
    import fitz
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = ROOT / "examples"
GALLERY = ROOT / "gallery"

ORDER = [
    ("financial-report", "A4 · 3 pages"),
    ("report", "A4 · 2 pages"),
    ("proposal", "A4 · 3 pages"),
    ("invoice", "A4 · 1 page"),
    ("quotation", "A4 · 1 page"),
    ("letter", "A4 · 1 page"),
    ("resume", "A4 · 1 page"),
    ("newsletter", "A4 · 2 pages"),
    ("menu", "A4 · 1 page"),
    ("certificate", "A4 landscape"),
    ("slides", "16:9 · 6 slides"),
    ("book", "A5 · 4 pages"),
    ("poster", "A3 · 1 page"),
    ("infographic", "A4 · 1 page"),
]

INK = (27, 18, 21)
RED = (200, 16, 46)
PAPER = (244, 240, 238)
GREY = (210, 202, 198)


def font(size, bold=False):
    candidates = [
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/HelveticaNeue.ttc",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for path in candidates:
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            continue
    return ImageFont.load_default()


def render_first_pages():
    GALLERY.mkdir(exist_ok=True)
    for name, _ in ORDER:
        pdf = EXAMPLES / f"{name}.pdf"
        doc = fitz.open(str(pdf))
        page = doc[0]
        pix = page.get_pixmap(dpi=100)
        pix.save(str(GALLERY / f"{name}.png"))
        print(f"gallery/{name}.png  ({len(doc)} pages in example)")
    # Deck generator preview (not part of the 14-template overview).
    deck_pdf = EXAMPLES / "deck.pdf"
    if deck_pdf.exists():
        doc = fitz.open(str(deck_pdf))
        doc[0].get_pixmap(dpi=100).save(str(GALLERY / "deck.png"))
        print(f"gallery/deck.png  ({len(doc)} slides in pagola deck example)")


def build_overview():
    tw, fh, lh, pad, cols = 420, 540, 36, 18, 4
    rows = (len(ORDER) + 3 + cols - 1) // cols
    W = pad + cols * (tw + pad)
    H = pad + rows * (lh + fh + pad)
    sheet = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(sheet)
    f_label = font(22, bold=True)
    f_sub = font(17)

    for idx, (name, meta) in enumerate(ORDER):
        r, c = divmod(idx, cols)
        x = pad + c * (tw + pad)
        y = pad + r * (lh + fh + pad)
        draw.rectangle([x, y, x + tw, y + lh], fill=INK)
        draw.rectangle([x + 12, y + 11, x + 22, y + 21], fill=RED)
        draw.text((x + 32, y + 6), name, fill=(255, 255, 255), font=f_label)
        label_w = draw.textlength(name, font=f_label)
        draw.text((x + 42 + label_w, y + 10), meta, fill=(201, 154, 162), font=f_sub)
        draw.rectangle([x, y + lh, x + tw, y + lh + fh], fill=(255, 255, 255))
        im = Image.open(GALLERY / f"{name}.png").convert("RGB")
        scale = min((tw - 16) / im.width, (fh - 16) / im.height)
        nw, nh = int(im.width * scale), int(im.height * scale)
        im = im.resize((nw, nh), Image.LANCZOS)
        sheet.paste(im, (x + (tw - nw) // 2, y + lh + (fh - nh) // 2))
        draw.rectangle([x, y, x + tw, y + lh + fh], outline=GREY)

    def tile_origin(idx):
        r, c = divmod(idx, cols)
        return pad + c * (tw + pad), pad + r * (lh + fh + pad)

    # tile 14: brand / info card
    x, y = tile_origin(len(ORDER))
    draw.rectangle([x, y, x + tw, y + lh + fh], fill=INK)
    mark = Image.open(ROOT / "brand" / "mark-dark.png").convert("RGBA")
    mh = 66
    mw = int(mark.width * mh / mark.height)
    mark = mark.resize((mw, mh), Image.LANCZOS)
    sheet.paste(mark, (x + 34, y + 32), mark)
    draw.text((x + 34, y + 110), "pagola", fill=(255, 255, 255), font=font(46, bold=True))
    draw.text((x + 34, y + 184), "HTML templates + JSON data", fill=(243, 198, 204), font=font(23))
    draw.text((x + 34, y + 220), "to print-ready PDF", fill=(243, 198, 204), font=font(23))
    draw.rectangle([x + 34, y + 270, x + 110, y + 274], fill=RED)
    lines = [
        "14 templates · 7 paper classes",
        "A distinct direction per document",
        "Tested recipes · review rubric",
        "One command: pagola render",
    ]
    yy = y + 304
    for line in lines:
        draw.text((x + 34, yy), line, fill=(255, 255, 255), font=font(21))
        yy += 38
    draw.text((x + 34, y + lh + fh - 48), "github.com/maulanashalihin/pagola-pdf",
              fill=(201, 154, 162), font=font(17))

    # tile 15: palette / art-direction card (user-facing: palettes are editable)
    x, y = tile_origin(len(ORDER) + 1)
    draw.rectangle([x, y, x + tw, y + lh + fh], fill=(251, 246, 238))
    draw.text((x + 34, y + 44), "Art directions", fill=INK, font=font(30, bold=True))
    draw.text((x + 34, y + 90), "no house kit — each template its own", fill=(125, 98, 106), font=font(18))
    swatches = [
        ("Ink", "#181512", (24, 21, 18)),
        ("Paper", "#f4efe5", (244, 239, 229)),
        ("Pine", "#1c4a3a", (28, 74, 58)),
        ("Navy", "#1d3857", (29, 56, 87)),
        ("Oxblood", "#6e1220", (110, 18, 32)),
        ("River teal", "#14535a", (20, 83, 90)),
    ]
    sy = y + 150
    for label, hexv, rgb in swatches:
        draw.rectangle([x + 34, sy, x + 104, sy + 42], fill=rgb, outline=GREY)
        draw.text((x + 124, sy + 8), label, fill=INK, font=font(21, bold=True))
        draw.text((x + 250, sy + 10), hexv, fill=(125, 98, 106), font=font(19))
        sy += 58
    draw.rectangle([x + 34, y + lh + fh - 64, x + tw - 34, y + lh + fh - 63], fill=GREY)
    draw.text((x + 34, y + lh + fh - 48), "palette · type · edit CSS for your brand",
              fill=(125, 98, 106), font=font(18))

    # tile 16: user-facing flow (not the internal agent QA loop)
    x, y = tile_origin(len(ORDER) + 2)
    draw.rectangle([x, y, x + tw, y + lh + fh], fill=INK)
    draw.text((x + 34, y + 44), "How it works", fill=(255, 255, 255), font=font(30, bold=True))
    draw.rectangle([x + 34, y + 90, x + 90, y + 93], fill=RED)
    steps = [
        ("1", "Describe the document", "report · invoice · book · deck"),
        ("2", "Agent fills the content", "picks or adapts a template"),
        ("3", "One command renders it", "pagola render …"),
        ("4", "Checked PDF delivered", "every page reviewed first"),
    ]
    sy = y + 126
    for num, title, sub in steps:
        draw.text((x + 34, sy), num, fill=RED, font=font(34, bold=True))
        draw.text((x + 78, sy + 2), title, fill=(255, 255, 255), font=font(22, bold=True))
        draw.text((x + 78, sy + 32), sub, fill=(201, 154, 162), font=font(18))
        sy += 92
    draw.text((x + 34, y + lh + fh - 48), "14 templates · 20+ tested techniques",
              fill=(201, 154, 162), font=font(17))

    # tile 17: playbooks shelf
    x, y = tile_origin(len(ORDER) + 3)
    draw.rectangle([x, y, x + tw, y + lh + fh], fill=(251, 246, 238))
    draw.text((x + 34, y + 44), "Playbooks", fill=INK, font=font(30, bold=True))
    draw.text((x + 34, y + 90), "pick one layout by eye", fill=(125, 98, 106), font=font(18))
    rows_pl = [
        "Book covers — 6 layouts",
        "Posters — 4 art-led layouts",
        "Infographics — 4 data layouts",
        "Book interiors — prose system",
    ]
    yy = y + 150
    for line in rows_pl:
        draw.rectangle([x + 34, yy + 7, x + 43, yy + 16], fill=RED)
        draw.text((x + 58, yy), line, fill=INK, font=font(21))
        yy += 58
    draw.rectangle([x + 34, y + lh + fh - 64, x + tw - 34, y + lh + fh - 63], fill=GREY)
    draw.text((x + 34, y + lh + fh - 48), "cover · poster · infographic · interior",
              fill=(125, 98, 106), font=font(18))

    # tile 18: art & data shelf
    x, y = tile_origin(len(ORDER) + 4)
    draw.rectangle([x, y, x + tw, y + lh + fh], fill=INK)
    draw.text((x + 34, y + 44), "Art & data", fill=(255, 255, 255), font=font(30, bold=True))
    draw.rectangle([x + 34, y + 90, x + 90, y + 93], fill=RED)
    rows_ad = [
        "Real artwork or sourced data",
        "Free stock via blood-browser",
        "Licence + resolution checks",
        "Data source line in the footer",
    ]
    yy = y + 132
    for line in rows_ad:
        draw.text((x + 34, yy), "—", fill=RED, font=font(20, bold=True))
        draw.text((x + 62, yy), line, fill=(255, 255, 255), font=font(20))
        yy += 64
    draw.text((x + 34, y + lh + fh - 48), "media shelf · no invented numbers",
              fill=(201, 154, 162), font=font(18))

    # tile 19: inside the skill
    x, y = tile_origin(len(ORDER) + 5)
    draw.rectangle([x, y, x + tw, y + lh + fh], fill=(251, 246, 238))
    draw.text((x + 34, y + 44), "Inside the skill", fill=INK, font=font(30, bold=True))
    draw.text((x + 34, y + 90), "references + examples + gallery", fill=(125, 98, 106), font=font(18))
    rows_sk = [
        "20+ tested CSS recipes",
        "Engine limits + full-bleed build",
        "Review rubric 1–10",
        "Look-and-fix loop",
    ]
    yy = y + 150
    for line in rows_sk:
        draw.rectangle([x + 34, yy + 7, x + 43, yy + 16], fill=RED)
        draw.text((x + 58, yy), line, fill=INK, font=font(21))
        yy += 58
    draw.rectangle([x + 34, y + lh + fh - 64, x + tw - 34, y + lh + fh - 63], fill=GREY)
    draw.text((x + 34, y + lh + fh - 48), "one command: pagola render",
              fill=(125, 98, 106), font=font(18))

    out = GALLERY / "overview.png"
    sheet.save(out, optimize=True)
    print(f"gallery/overview.png  ({W}x{H})")


if __name__ == "__main__":
    render_first_pages()
    build_overview()
