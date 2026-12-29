#!/usr/bin/env python3
"""Rebuild video/intro/cards/*.png from the current gallery/*.png first pages.

Run after the template gallery changes:
    python3 video/intro/build_cards.py
Needs Pillow. Cards are 424x600 on white: portrait pages fill the card,
landscape pages (slides, certificate) are letterboxed at 402 px wide.
The hand-built freeform.png ("or your own HTML") card is left untouched.
"""
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
GALLERY = HERE.parent.parent / "gallery"
OUT = HERE / "cards"

W, H, PAD = 424, 600, 11
ORDER = [
    "financial-report", "report", "proposal", "invoice", "quotation", "letter",
    "resume", "slides", "book", "certificate", "menu", "newsletter", "poster",
    "infographic",
]


def make_card(name):
    im = Image.open(GALLERY / f"{name}.png").convert("RGB")
    canvas = Image.new("RGB", (W, H), "white")
    target = W / H
    aspect = im.width / im.height
    if abs(aspect - target) / target < 0.03:
        # near-card aspect: cover and center-crop so nothing is stretched
        scale = max(W / im.width, H / im.height)
        nw, nh = round(im.width * scale), round(im.height * scale)
        resized = im.resize((nw, nh), Image.LANCZOS)
        left, top = (nw - W) // 2, (nh - H) // 2
        canvas.paste(resized.crop((left, top, left + W, top + H)), (0, 0))
    else:
        cw = W - 2 * PAD
        ch = round(im.height * cw / im.width)
        if ch > H - 2 * PAD:
            ch = H - 2 * PAD
            cw = round(im.width * ch / im.height)
        resized = im.resize((cw, ch), Image.LANCZOS)
        canvas.paste(resized, ((W - cw) // 2, (H - ch) // 2))
    out = OUT / f"{name}.png"
    canvas.save(out, optimize=True)
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name in ORDER:
        out = make_card(name)
        print(f"{out.relative_to(HERE)}  {Image.open(out).size}")


if __name__ == "__main__":
    main()
