# Infographic reference layouts

Four tested, data-led infographic layouts on A4 (210×297 mm). The
built-in `infographic` template supports all four via the `layout` JSON
field (`pulse`, `hero`, `bars`, `timeline`); each layout is also a
complete standalone HTML file with `{{placeholders}}` here. **Look at
`sheet-1.jpg` first** and pick by eye — that is how you choose. Every
layout needs real verified data (the user's data or a cited public source).
Artwork is optional and supports the data story; it never replaces it.

## Pick one

| # | Layout | `layout` | File | Mood | Best for | Fields |
|---|---|---|---|---|---|---|
| 01 | Pulse | `pulse` | [01-pulse.html](01-pulse.html) | editorial, bold, quantitative | ranked categories + one hero stat | hero, bars[], stats[] |
| 02 | Hero Stat | `hero` | [02-hero.html](02-hero.html) | direct, one-number story | a single dominant statistic + comparisons | hero, stats[], bars% |
| 03 | Ranked Bars | `bars` | [03-bars.html](03-bars.html) | clear, comparative, analytical | category rankings + one takeaway | bars%, hero, stats[] |
| 04 | Timeline | `timeline` | [04-timeline.html](04-timeline.html) | narrative, chronological | policy history, milestones, programme narrative | timeline[], hero, stats[] |

Default when in doubt: **01 Pulse** (`layout: "pulse"` in the built-in
`infographic`). Use **02 Hero Stat** when one number is the whole story;
**03 Ranked Bars** for a category ranking with a clear takeaway;
**04 Timeline** for chronological stories.

## Shared data schema

All four layouts accept the same JSON shape (unused fields are ignored):

```json
{
  "layout": "pulse",
  "kicker": "Publisher / brief label",
  "period": "PLACE · PERIOD",
  "title": "Short editorial title",
  "deck": "One-sentence thesis.",
  "hero_value": "68%",
  "hero_label": "what the hero number means",
  "hero_note": "one supporting sentence",
  "chart_title": "Chart title",
  "chart_note": "Unit / period",
  "bars": [
    {"label": "North", "value": "92%", "pct": 92, "h_px": 267, "bar_class": ""}
  ],
  "stats": [
    {"value": "54%", "label": "2020 baseline", "note": "context"}
  ],
  "timeline_title": "Policy milestones",
  "side_label": "At a glance",
  "timeline": [
    {"marker": "2018", "title": "First network", "note": "context"}
  ],
  "source": "Source: dataset name, year",
  "footer": "Publisher · issue"
}
```

- `bars[].pct` is the bar's share of the available track width (0–100) for
  the horizontal layouts; `bars[].h_px` is the bar height in CSS px for
  the vertical Pulse layout (zero baseline, max ~290).
- `bar_class` is `"hi"` on the one bar that carries the finding and `""`
  on the rest. Do not colour bars randomly.
- See [`sample.json`](sample.json) for a complete filled example; it is
  the same data as `examples/infographic.json`.

## How to use a reference

1. Open the chosen HTML file and read it fully. Its header comment lists
   its fields and data rules.
2. Copy it to `infographic.html` beside your `data.json`.
3. Replace the data with real numbers from the user or a cited source;
   recompute `pct`/`h_px` from the real values — never type a bar height
   that does not match its label.
4. Render it (`Pagola render infographic.html --data data.json -o
   infographic.pdf`) — or use the built-in template with `"layout":
   "pulse" | "hero" | "bars" | "timeline"`. Check it stays one A4 page and
   that the source line is present.
5. Follow [`../infographic.md`](../infographic.md) for the gain/loss
   rubric and data rules; for an optional illustration use
   [`../media.md`](../media.md).
