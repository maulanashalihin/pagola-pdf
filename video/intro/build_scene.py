"""Build video/intro/scene.json from timeline.json (Arteria scene)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "scene.json"
TL = json.loads((HERE / "timeline.json").read_text())

C = {
    "ink": "#1b1215", "deep": "#7a0c1f", "red": "#c8102e", "hot": "#ff5c74",
    "hot2": "#ff8fa3", "cream": "#fbf6ee", "paper": "#f6eee4", "rose": "#f3c6cc",
    "pink": "#ffb3bc", "muted": "#7d626a", "body": "#43323a", "line": "#e7d5d9",
    "panel": "#231a1e", "panel2": "#2b1e23", "stroke": "#3a2a30", "soft": "#fbe9eb",
    "white": "#ffffff", "clear": "#00000000"
}


def text(text, x, y, size, color="cream", weight=700, font="flex", anchor=None, **kw):
    d = {"type": "text", "text": text, "font": font, "size": size, "color": color, "x": x, "y": y}
    if font == "flex":
        d["weight"] = weight
    if anchor:
        d["anchor"] = anchor
    d.update(kw)
    return d


def rect(x, y, w, h, fill=None, radius=None, stroke=None, sw=None, **kw):
    d = {"type": "rect", "x": x, "y": y, "w": w, "h": h}
    if fill is not None:
        d["fill"] = fill
    if radius is not None:
        d["radius"] = radius
    if stroke is not None:
        d["stroke"] = stroke
        d["strokeWidth"] = sw if sw is not None else 2
    d.update(kw)
    return d


def circle(x, y, d, color, sw=2, *args, **kw):
    op = kw.pop("opacity", args[0] if args else 1.0)
    return rect(x, y, d, d, fill=C["clear"], radius=d / 2, stroke=color, sw=sw, opacity=op, **kw)


def image(src, x, y, w, h, **kw):
    d = {"type": "image", "src": src, "x": x, "y": y, "w": w, "h": h}
    d.update(kw)
    return d


S = {s["id"]: s for s in TL["scenes"]}
scenes = []

# ------------------------------------------------------------------ SCENE 1 — open (7.0 s)
d = S["open"]["dur"]
s1 = {"id": "open", "duration": d, "background": C["ink"], "layers": []}
L = s1["layers"]
L += [
    circle(1630, 870, 1180, "#5c0c18", 2, 0.75, animate={"scale": [[0, 1], [d, 1.04, "linear"]]}),
    circle(1680, 920, 860, "#8a1224", 2, 0.85, animate={"scale": [[0, 1], [d, 1.07, "linear"]]}),
    circle(1730, 970, 560, "#c8102e", 2, 0.65, animate={"scale": [[0, 1], [d, 1.1, "linear"]]}),
    circle(1760, 1000, 280, "#ff5c74", 1.5, 0.55, animate={"scale": [[0, 1], [d, 1.14, "linear"]]}),
    rect(118, 135, 13, 13, fill=C["red"], anchor="left", start=0.0, enter={"type": "up", "duration": 0.4, "distance": 14}),
    text("HTML + JSON  ·  PRINT-READY PDF", 146, 141, 26, color=C["pink"], weight=700, font="mono", anchor="left",
         letterSpacing=0.12, check=False, start=0.02, enter={"type": "up", "duration": 0.45, "distance": 18}),
]
L.append(image("../../brand/logo-dark.png", 112, 300, 560, 190, anchor="left", start=0.04,
               enter={"type": "up", "duration": 0.65, "distance": 38},
               animate={"scale": [[0.04, 0.96], [0.8, 1, "out-expo"], [5.22, 1], [5.46, 1.028, "out-cubic"], [5.86, 1, "in-out-cubic"]]}))
L += [
    text("Beautiful documents used to take hours.", 112, 545, 66, color=C["cream"], weight=560, anchor="left",
         letterSpacing=-0.012, start=0.36,
         enter={"type": "rise", "by": "word", "stagger": 0.14, "duration": 0.55}),
    text(["Now they take ", {"text": "one sentence.", "color": C["hot"]}], 112, 650, 94, color=C["cream"],
         weight=790, anchor="left", letterSpacing=-0.025, start=2.93,
         enter={"type": "rise", "by": "word", "stagger": 0.16, "duration": 0.55}),
]
scenes.append(s1)

# ------------------------------------------------------------------ SCENE 2 — library (12.5 s)
d = S["library"]["dur"]
s2 = {"id": "library", "duration": d, "background": C["deep"],
      "transition": {"type": "push-up", "duration": 0.55}, "layers": []}
L = s2["layers"]
L += [
    circle(1600, 880, 1020, "#9b1029", 2, 0.45, animate={"scale": [[0, 1], [d, 1.05, "linear"]]}),
    circle(1680, 950, 700, "#c8102e", 1.5, 0.3),
    rect(108, 95, 13, 13, fill=C["pink"], anchor="left", start=0.14, enter={"type": "up", "duration": 0.35, "distance": 12}),
    text("THE LIBRARY", 136, 101, 26, color=C["pink"], weight=700, font="mono", anchor="left",
         letterSpacing=0.16, check=False, start=0.16, enter={"type": "up", "duration": 0.4, "distance": 16}),
    text("{value}", 104, 292, 236, color=C["pink"], weight=900, anchor="left", decimals=0,
         opacity=0, animate={"opacity": [[0.38, 0], [0.54, 1, "out-cubic"]],
                             "value": [[0.38, 0], [1.0, 14, "out-expo"]]}),
    text("templates.", 108, 452, 78, color=C["cream"], weight=780, anchor="left", letterSpacing=-0.02,
         start=1.46, enter={"type": "rise", "by": "char", "stagger": 0.025, "duration": 0.45}),
    text("14 art directions  ·  7 paper classes", 110, 524, 30, color="#e8bfc4", weight=550, anchor="left",
         letterSpacing=0.02, check=False, start=1.84, enter={"type": "up", "duration": 0.4, "distance": 14}),
]
list_items = [
    ("Reports & proposals", 2.57),
    ("Invoices, quotations & letters", 4.31),
    ("Slides & books", 6.16),
    ("Menus & newsletters", 7.31),
    ("Certificates & résumés", 7.88),
    ("Posters & infographics", 8.95),
    ("Or your own HTML", 9.31),
]
for i, (label, t) in enumerate(list_items):
    y = 606 + i * 43
    col = C["hot"] if i == len(list_items) - 1 else C["soft"]
    dash = C["hot2"] if i == len(list_items) - 1 else C["pink"]
    L.append(text([{"text": "—  ", "color": dash}, {"text": label, "color": col}], 112, y, 33,
                  color=col, weight=580, anchor="left", letterSpacing=0.005, start=t,
                  enter={"type": "up", "duration": 0.38, "distance": 16}))

grid = [
    "financial-report", "report", "proposal", "invoice", "quotation",
    "letter", "resume", "slides", "book", "certificate",
    "menu", "newsletter", "poster", "infographic", "freeform",
]
cols = 5
w, h = 196, 277
xs = [770, 990, 1210, 1430, 1650]
ys = [203, 501, 799]
for i, name in enumerate(grid):
    r, c = divmod(i, cols)
    t = 0.40 + i * 0.055
    x = xs[c]
    L.append(image(f"cards/{name}.png", x, ys[r], w, h, radius=8,
                   shadow={"color": "#22050b99", "blur": 24, "y": 13},
                   start=t, enter={"type": "up", "duration": 0.46, "distance": 30},
                   animate={"scale": [[t, 0.94], [t + 0.52, 1, "out-expo"]]},
                   check=False))
scenes.append(s2)

# ------------------------------------------------------------------ SCENE 3 — design (6.0 s)
d = S["cursor"]["dur"]
s3 = {"id": "cursor", "duration": d, "background": C["cream"],
      "transition": {"type": "wipe-left", "duration": 0.5}, "layers": []}
L = s3["layers"]
L += [
    circle(1560, 470, 1080, C["ink"], 1.5, 0.08, animate={"scale": [[0, 0.94], [d, 1.03, "linear"]]}),
    rect(108, 104, 13, 13, fill=C["red"], anchor="left", start=0.08, enter={"type": "up", "duration": 0.35, "distance": 12}),
    text("THE DIFFERENCE", 136, 110, 26, color=C["red"], weight=700, font="mono", anchor="left",
         letterSpacing=0.16, check=False, start=0.10, enter={"type": "up", "duration": 0.4, "distance": 16}),
    # left statement
    text("It doesn't", 104, 236, 94, color=C["ink"], weight=840, anchor="left", letterSpacing=-0.03,
         start=0.26, enter={"type": "rise", "by": "word", "stagger": 0.12, "duration": 0.5}),
    text("look generated.", 106, 342, 94, color=C["muted"], weight=720, anchor="left", letterSpacing=-0.03,
         start=1.50, enter={"type": "rise", "by": "word", "stagger": 0.14, "duration": 0.5}),
    text("It looks", 104, 552, 102, color=C["ink"], weight=780, anchor="left", letterSpacing=-0.03,
         start=3.50, enter={"type": "rise", "by": "word", "stagger": 0.12, "duration": 0.5}),
    text("designed.", 102, 668, 138, color=C["red"], weight=900, anchor="left", letterSpacing=-0.035,
         start=4.24, enter={"type": "rise", "by": "char", "stagger": 0.035, "duration": 0.5}),
]

# plain "generated" page mock (left card)
card_x, card_y, card_w, card_h = 960, 252, 340, 481
L += [
    rect(card_x, card_y, card_w, card_h, fill=C["white"], radius=6, stroke="#e2d7d9", sw=1.5,
         anchor="top-left", shadow={"color": "#1b121514", "blur": 18, "y": 8}, start=0.18,
         enter={"type": "up", "duration": 0.45, "distance": 24}),
    text("quarterly_report_final_v3.docx", card_x + 24, 278, 13, color="#b3a8ab", font="mono", anchor="left",
         check=False, start=0.66, enter={"type": "fade", "duration": 0.3}),
    text("Quarterly Report", card_x + 24, 314, 30, color="#6f6468", font="sans", anchor="left",
         check=False, start=0.70, enter={"type": "fade", "duration": 0.3}),
    rect(card_x + 24, 362, 292, 1.5, fill="#e6dfe1", anchor="top-left", check=False, start=0.74,
         enter={"type": "fade", "duration": 0.3}),
]
bar_widths = [292, 248, 270, 214, 292, 236, 262, 176]
for i, bw in enumerate(bar_widths):
    L.append(rect(card_x + 24, 390 + i * 28, bw, 10, fill="#e7e0e2", radius=5, anchor="top-left",
                  start=0.78 + i * 0.03, enter={"type": "up", "duration": 0.3, "distance": 8}, check=False))
L += [
    rect(card_x + 24, 686, 292, 1.5, fill="#e6dfe1", anchor="top-left", check=False, start=1.10,
         enter={"type": "fade", "duration": 0.3}),
    text("Page 1 of 12", card_x + 24, 698, 13, color="#b3a8ab", font="mono", anchor="left", check=False,
         start=1.14, enter={"type": "fade", "duration": 0.3}),
    text("LOOKS GENERATED", card_x, 764, 24, color="#8a7b80", font="mono", anchor="left", letterSpacing=0.12,
         check=False, start=1.02, enter={"type": "up", "duration": 0.35, "distance": 10}),
]
# designed page (right card) + arrow + label
L += [
    text("→", 1350, 482, 60, color=C["red"], weight=700, start=3.52, enter={"type": "fade", "duration": 0.3}),
    rect(1386, 238, 368, 509, fill=C["clear"], radius=12, stroke=C["hot"], sw=3, opacity=0, anchor="top-left",
         animate={"opacity": [[3.95, 0], [4.15, 0.9, "out-cubic"], [4.95, 0, "in-out-cubic"]]}, check=False),
    image("../../gallery/report.png", 1400, card_y, 340, card_h, radius=4, anchor="top-left",
          shadow={"color": "#1b121540", "blur": 30, "y": 16}, opacity=0,
          animate={"opacity": [[3.40, 0], [3.62, 1, "out-cubic"]],
                   "x": [[3.40, 1500], [4.0, 1400, "out-expo"]]}),
    text("LOOKS DESIGNED", 1400, 764, 24, color=C["red"], font="mono", anchor="left", letterSpacing=0.12,
         check=False, start=3.95, enter={"type": "up", "duration": 0.35, "distance": 10}),
]
scenes.append(s3)

# ------------------------------------------------------------------ SCENE 4 — workflow (8.0 s)
d = S["workflow"]["dur"]
s4 = {"id": "workflow", "duration": d, "background": C["ink"],
      "transition": {"type": "push-up", "duration": 0.55}, "layers": []}
L = s4["layers"]
L += [
    circle(1760, 980, 760, "#5c0c18", 2, 0.5),
    rect(108, 86, 13, 13, fill=C["red"], anchor="left", start=0.14, enter={"type": "up", "duration": 0.35, "distance": 12}),
    text("THE WORKFLOW", 136, 92, 26, color=C["pink"], weight=700, font="mono", anchor="left",
         letterSpacing=0.16, check=False, start=0.16, enter={"type": "up", "duration": 0.4, "distance": 16}),
]
L.append(rect(540, 430, 880, 470, fill=C["panel"], radius=18, stroke=C["stroke"], sw=1.5,
              start=0.22, enter={"type": "up", "duration": 0.5, "distance": 34}))
L += [
    circle(128, 222, 12, C["hot"], 0, 1, opacity=0.9, start=0.40, enter={"type": "fade", "duration": 0.3}),
    circle(152, 222, 12, "#9b5562", 0, 1, opacity=0.9, start=0.44, enter={"type": "fade", "duration": 0.3}),
    circle(176, 222, 12, "#4c3940", 0, 1, opacity=0.9, start=0.48, enter={"type": "fade", "duration": 0.3}),
    text("invoice.json", 204, 228, 25, color=C["pink"], font="mono", anchor="left", start=0.42, check=False,
         enter={"type": "fade", "duration": 0.35}),
    rect(540, 262, 844, 1, fill=C["stroke"], opacity=0.9, start=0.42, enter={"type": "fade", "duration": 0.3}),
]
code_lines = [
    [{"text": "{", "color": C["muted"]}],
    [{"text": '"invoice": ', "color": C["hot2"]}, {"text": '"INV/2026/0128",', "color": C["cream"]}],
    [{"text": '"client": ', "color": C["hot2"]}, {"text": '"PT Cakra Logistik",', "color": C["cream"]}],
    [{"text": '"items": ', "color": C["hot2"]}, {"text": "[ 3 line items ],", "color": C["cream"]}],
    [{"text": '"total": ', "color": C["hot2"]}, {"text": '"Rp163,725,000"', "color": C["cream"]}],
    [{"text": "}", "color": C["muted"]}],
]
code_times = [0.62, 0.80, 0.98, 1.16, 1.34, 1.52]
for i, (chunks, t) in enumerate(zip(code_lines, code_times)):
    L.append(text(chunks, 132, 300 + i * 52, 32, color=C["cream"], font="mono", anchor="left", start=t,
                  enter={"type": "up", "duration": 0.32, "distance": 14}))
L.append(rect(540, 800, 880, 124, fill=C["panel2"], radius=14, stroke=C["stroke"], sw=1.5,
              start=2.05, enter={"type": "up", "duration": 0.45, "distance": 26}))
L.append(text([{"text": "$ ", "color": C["hot"]}, {"text": "pagola render invoice \\", "color": C["cream"]}],
              132, 776, 31, color=C["cream"], font="mono", anchor="left", start=2.36,
              enter={"type": "type", "duration": 0.45}))
L.append(text([{"text": "    ", "color": C["cream"]}, {"text": "--data invoice.json -o invoice.pdf", "color": C["cream"]}],
              132, 826, 31, color=C["cream"], font="mono", anchor="left", start=2.86,
              enter={"type": "type", "duration": 0.55}))
inv_x, inv_y, inv_w, inv_h = 1435, 390, 330, 467
L.append(text("invoice.pdf", inv_x, 124, 25, color=C["pink"], font="mono", check=False, opacity=0,
              animate={"opacity": [[3.26, 0], [3.56, 1, "out-cubic"]]}))
L.append(image("../../gallery/invoice.png", inv_x, inv_y, inv_w, inv_h, radius=6,
               shadow={"color": "#000000aa", "blur": 42, "y": 22}, opacity=0, rotate=3,
               animate={"opacity": [[3.2, 0], [3.46, 1, "out-cubic"]],
                        "x": [[3.2, 1910], [3.9, inv_x, "out-expo"]],
                        "rotate": [[3.2, 3.5], [3.9, 0, "out-expo"]]}))
L.append(rect(inv_x, inv_y, inv_w, inv_h, fill=C["clear"], radius=8, stroke=C["hot"], sw=3, opacity=0,
              animate={"opacity": [[4.58, 0], [4.80, 1, "out-cubic"]]}))
L.append(rect(inv_x, 170, inv_w - 12, 4, fill=C["hot"], radius=2, opacity=0,
              shadow={"color": "#ff5c7488", "blur": 18, "y": 0},
              animate={"y": [[4.68, 170], [5.78, 596, "in-out-cubic"]],
                       "opacity": [[4.58, 0], [4.72, 0.95], [5.72, 0.95], [5.92, 0, "out-cubic"]]}))
L.append(text("every page checked before delivery", inv_x, 718, 33, color=C["pink"], weight=560,
              start=5.86, enter={"type": "up", "duration": 0.4, "distance": 16}))
scenes.append(s4)

# ------------------------------------------------------------------ SCENE 5 — engine (8.5 s)
d = S["engine"]["dur"]
s5 = {"id": "engine", "duration": d, "background": C["cream"],
      "transition": {"type": "push-up", "duration": 0.55}, "layers": []}
L = s5["layers"]
L += [
    rect(108, 102, 13, 13, fill=C["red"], anchor="left", start=0.14, enter={"type": "up", "duration": 0.35, "distance": 12}),
    text("THE ENGINE", 136, 108, 26, color=C["red"], weight=700, font="mono", anchor="left",
         letterSpacing=0.16, check=False, start=0.16, enter={"type": "up", "duration": 0.4, "distance": 16}),
    text("One engine.", 104, 252, 104, color=C["ink"], weight=830, anchor="left", letterSpacing=-0.025,
         start=0.24, enter={"type": "rise", "by": "word", "stagger": 0.1, "duration": 0.5}),
    text("Zero bloat.", 104, 398, 104, color=C["red"], weight=830, anchor="left", letterSpacing=-0.025,
         start=2.45, enter={"type": "rise", "by": "word", "stagger": 0.1, "duration": 0.5}),
    rect(936, 390, 1.5, 380, fill=C["line"], opacity=0.9, start=0.5, enter={"type": "fade", "duration": 0.5}),
    text("{value}", 1010, 336, 300, color=C["ink"], weight=900, anchor="left", decimals=0,
         letterSpacing=-0.04, opacity=0, start=0.62,
         animate={"opacity": [[0.60, 0], [0.72, 1, "out-cubic"]],
                  "value": [[0.62, 0], [1.32, 24, "out-expo"]]}),
    text("MB", 1404, 404, 108, color=C["red"], weight=850, anchor="left", letterSpacing=-0.02,
         start=1.56, enter={"type": "up", "duration": 0.35, "distance": 18}),
    text("single binary  ·  blood-browser 0.1.12", 1022, 522, 33, color=C["muted"], weight=560, anchor="left",
         letterSpacing=0.01, start=1.92, enter={"type": "up", "duration": 0.4, "distance": 14}),
    rect(104, 662, 0, 1.5, fill=C["line"], anchor="left",
         animate={"w": [[4.0, 0], [4.56, 1712, "out-expo"]]}),
    text("0.01s", 104, 800, 156, color=C["red"], weight=860, anchor="left", letterSpacing=-0.035,
         start=4.76, enter={"type": "rise", "by": "char", "stagger": 0.035, "duration": 0.5}),
    text("invoice render  ·  measured on this machine", 108, 898, 29, color=C["muted"], weight=540, anchor="left",
         start=5.22, check=False, enter={"type": "up", "duration": 0.4, "distance": 12}),
    text("Beautiful PDFs", 1024, 760, 66, color=C["ink"], weight=760, anchor="left", letterSpacing=-0.02,
         start=5.42, enter={"type": "rise", "by": "word", "stagger": 0.12, "duration": 0.5}),
    text([{"text": "in ", "color": C["ink"]}, {"text": "milliseconds.", "color": C["red"]}], 1024, 846, 66,
         color=C["ink"], weight=760, anchor="left", letterSpacing=-0.02, start=6.50,
         enter={"type": "rise", "by": "word", "stagger": 0.1, "duration": 0.5}),
]
scenes.append(s5)

# ------------------------------------------------------------------ SCENE 6 — close (8.0 s)
d = S["close"]["dur"]
s6 = {"id": "close", "duration": d, "background": C["ink"],
      "transition": {"type": "push-up", "duration": 0.55}, "layers": []}
L = s6["layers"]
L += [
    circle(1620, 760, 1000, "#5c0c18", 2, 0.55, animate={"scale": [[0, 1], [d, 1.04, "linear"]]}),
    circle(1680, 820, 720, "#8a1224", 2, 0.55, animate={"scale": [[0, 1], [d, 1.06, "linear"]]}),
    circle(1740, 880, 460, "#c8102e", 1.5, 0.45),
    image("../../brand/logo-dark.png", 960, 350, 640, 216, shadow={"color": "#00000055", "blur": 40, "y": 18},
          start=0.12, enter={"type": "up", "duration": 0.6, "distance": 34},
          animate={"scale": [[0.12, 0.96], [0.8, 1, "out-expo"]]}),
    text([{"text": "From prompt ", "color": C["cream"]}, {"text": "to print.", "color": C["hot"]}], 960, 586, 104,
         color=C["cream"], weight=840, letterSpacing=-0.03, start=1.45,
         enter={"type": "rise", "by": "word", "stagger": 0.18, "duration": 0.5}),
    text("FREE & OPEN SOURCE  ·  AVAILABLE NOW", 960, 742, 27, color=C["pink"], weight=700, font="mono",
         check=False, letterSpacing=0.14, start=3.03, enter={"type": "up", "duration": 0.4, "distance": 14}),
    rect(960, 846, 1700, 1, fill=C["stroke"], opacity=0.9, start=3.15, enter={"type": "fade", "duration": 0.5}),
    text("github.com/maulanashalihin/pagola-pdf", 960, 896, 28, color="#c99aa2", font="mono", check=False,
         start=3.41, enter={"type": "up", "duration": 0.4, "distance": 12}),
]
scenes.append(s6)

scene = {
    "size": [1920, 1080],
    "fps": 30,
    "background": C["ink"],
    "colors": C,
    "motionBlur": 0,
    "audio": [{"src": "audio/soundtrack.mp3", "at": 0}],
    "scenes": scenes,
}
OUT.write_text(json.dumps(scene, indent=2), encoding="utf-8")
print("wrote", OUT, "bytes", OUT.stat().st_size, "scenes", len(scenes), "total", round(sum(s["duration"] for s in scenes), 3))
