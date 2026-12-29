# Data-display recipes

> These are technique recipes, **not a house style**. Read `../craft.md` §0–1
> (anti-slop + art direction) first; use a recipe only when the content needs
> it. Some recipes (stamps, watermarks, gradients, frames) are legacy options
> — do not add them by default.

All data displays are static CSS/SVG and accept values from JSON. Keep one
accent colour (red or ink) per chart; reserve green/amber for status text.

> Making a 16:9 deck? `pagola deck` already draws column, bar, line, area,
> donut, 100% stacked and waterfall charts as inline SVG from numeric JSON
> (plus flow, timeline, matrix, funnel and Gantt diagrams). Use the recipes
> below for A4 documents or bespoke HTML slides — see `../slides.md`.

## 1. KPI strip with sparklines (`financial-report`)

```html
<div class="kpis">
  {{#each kpis}}<div class="kpi">
    <div class="label">{{label}}</div>
    <div class="value">{{value}}</div>
    <div class="note {{note_class}}">{{note}}</div>
    <div class="spark">{{#each spark}}<span style="height:{{.}}px"></span>{{/each}}</div>
  </div>{{/each}}
</div>
```
```css
.kpis { display: flex; padding: 10px 0 11px; border-bottom: 1px solid var(--line); }
.kpi { flex: 1; padding-right: 16px; margin-right: 16px; border-right: 1px solid var(--line); }
.kpi:last-child { border-right: none; margin-right: 0; padding-right: 0; }
.kpi .value { font-size: 27pt; font-weight: 800; color: var(--ink); line-height: 1; margin: 5px 0 4px; }
.kpi .note { font-size: 9pt; font-weight: 700; color: #0e7a5f; }
.kpi .note.neutral { color: var(--muted); font-weight: 600; }
.kpi .spark { display: flex; align-items: flex-end; height: 22px; margin-top: 7px;
              border-bottom: 1px solid var(--line); }
.kpi .spark span { display: block; width: 5px; background: var(--red); margin-right: 3px; }
.kpi .spark span:last-child { background: var(--ink); margin-right: 0; }
```
Sparkline values in JSON are bar heights in px (scale so the max is 22).
Separators are hairlines between cards — no card borders/shadows needed.

## 2. Gridlined vertical bar chart (`financial-report`)

```html
<div class="chart-box avoid-break">
  <div class="chart-head"><div class="chart-title">Revenue by Quarter — 2026</div>
    <div class="chart-sub">IDR billions · FY 2026 total: 4,280</div></div>
  <div class="qchart">
    {{#each quarters}}<div class="qcol"><div class="qval">{{value}}</div>
      <div class="qbar {{bar_class}}" style="height:{{height_px}}px"></div></div>{{/each}}
  </div>
  <div class="qlabels">{{#each quarters}}<div>{{label}}</div>{{/each}}</div>
</div>
```
```css
.chart-box { border: 1px solid var(--line); background: #fff; break-inside: avoid; }
.qchart { display: flex; align-items: stretch; height: 128px; padding: 14px 28px 0;
          border-bottom: 2px solid var(--ink);
          background-image: repeating-linear-gradient(to top, #f1e4e7 0px, #f1e4e7 1px,
                                                       transparent 1px, transparent 44px); }
.qcol { flex: 1; display: flex; flex-direction: column; justify-content: flex-end; align-items: center; }
.qbar { width: 56px; background: var(--red); border-radius: 2px 2px 0 0; }
.qbar.last { background: var(--ink); }
.qval { font-size: 10pt; font-weight: 800; color: var(--ink); margin-bottom: 6px; }
.qlabels { display: flex; padding: 7px 28px 8px; }
.qlabels div { flex: 1; text-align: center; font-size: 9pt; font-weight: 700; color: var(--muted); }
```
Bar heights must be precomputed in JSON (`height_px` ≤ chart height − 20px
so value labels fit). Highlight only the final/hero bar in ink.

## 3. Horizontal segment bars (`financial-report`)

```html
<div class="seg-row"><div class="seg-name">{{name}}</div>
  <div class="seg-track"><div class="seg-fill {{bar_class}}" style="width:{{width_pct}}%"></div></div>
  <div class="seg-val">{{value_label}}</div></div>
```
```css
.seg-row { display: flex; align-items: center; margin-bottom: 13px; }
.seg-name { width: 52mm; font-size: 10pt; font-weight: 600; color: var(--ink); }
.seg-track { flex: 1; height: 9px; background: var(--line-soft); margin: 0 14px; }
.seg-fill { height: 9px; background: var(--red); }
.seg-fill.b2 { background: var(--deep); }
.seg-fill.b3 { background: #c25a6b; }
.seg-fill.b4 { background: #e0acb5; }
.seg-val { width: 34mm; text-align: right; font-size: 10pt; font-weight: 800; color: var(--ink); }
```

## 4. Progress bars with status tags (`report`)

```html
<div class="prog">
  <div class="prog-head"><span class="prog-name">{{name}}</span>
    <span class="prog-right"><span class="pct">{{pct}}%</span>
      <span class="tag {{tag_class}}">{{status}}</span></span></div>
  <div class="prog-track"><div class="prog-fill {{bar_class}}" style="width:{{width_pct}}%"></div></div>
  <div class="prog-note">{{note}}</div>
</div>
```
```css
.prog { margin-bottom: 13px; break-inside: avoid; }
.prog-head { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 5px; }
.prog-name { font-size: 10pt; font-weight: 700; color: var(--ink); }
.prog-right .pct { color: var(--ink); font-weight: 800; margin-right: 8px; }
.prog-right .tag { font-size: 8pt; font-weight: 800; letter-spacing: 1.2px;
                   text-transform: uppercase; color: #0e7a5f; }
.prog-right .tag.risk { color: #a85b1e; }
.prog-track { height: 10px; background: var(--line-soft); }
.prog-fill { height: 10px; background: var(--red); }   /* .b2 deep, .b3 #c25a6b, .b4 #e0acb5 */
```
Always print the status as words next to the number; colour is reinforcement,
not the only signal.

## 5. Gantt timeline (`proposal`)

```html
<div class="trow">
  <div class="tname">{{workstream}}</div>
  <div class="ttrack"><div class="tbar {{bar_class}}"
       style="margin-left:{{start_pct}}%; width:{{width_pct}}%"></div></div>
  <div class="tperiod">{{period}}</div>
</div>
```
```css
.trow { display: flex; align-items: center; margin-bottom: 12px; break-inside: avoid; }
.tname { width: 46mm; font-size: 9.5pt; font-weight: 700; color: var(--ink); }
.ttrack { flex: 1; height: 12px; background: var(--line-soft); margin: 0 12px; }
.tbar { height: 12px; background: var(--red); }  /* b2 deep, b3 #c25a6b, b4 #e0acb5, b5 ink */
.tperiod { width: 26mm; text-align: right; font-size: 8.5pt; font-weight: 700; color: var(--muted); }
```
`start_pct` + `width_pct` ≤ 100. Add a header scale row with matching
columns (Week 1 / Week 6 / Week 12) and, if the page has room, three
checkpoint cards (`.ms`) below the bars.

## 6. Accounting tables and total panels

```css
table.data { width: 100%; border-collapse: collapse; font-size: 10pt; }
table.data th { font-size: 8pt; font-weight: 800; letter-spacing: 1.2px;
  text-transform: uppercase; color: var(--muted); text-align: right; padding: 8px 10px;
  border-top: 2px solid var(--ink); border-bottom: 1px solid var(--line); }
table.data th:first-child { text-align: left; }
table.data td { padding: 7px 10px; text-align: right; border-bottom: 1px solid var(--line-soft); }
table.data td:first-child { text-align: left; color: var(--ink); }
table.data tbody tr:nth-child(even) td { background: #fcf6f7; }
table.data tr.subtotal td { font-weight: 700; background: var(--tint-2) !important;
  border-top: 1px solid var(--ink); }
table.data tr.grand td { font-weight: 800; color: #fff; background: var(--ink) !important; }
table.data tr.grand td:first-child { color: #fff; }
table.data tr.grand .up { color: #8fe3c3; }
table.data tr.grand .down { color: #ffc48f; }
```
On a dark grand row, override delta colours (green/amber need lighter
tints) so they stay legible. Total panel for invoices/proposals:

```css
.totals .grand { display: flex; justify-content: space-between; align-items: baseline;
  background: var(--ink); padding: 11px 14px; border-radius: 3px; }
.totals .grand span:first-child { color: #f3c6cc; font-size: 9pt; font-weight: 700;
  letter-spacing: 1.5px; text-transform: uppercase; }
.totals .grand span:last-child { color: #fff; font-size: 15pt; font-weight: 800; }
```
The last-child selector on `.grand` must restate `color: #fff` explicitly
(a more specific `.totals .row span:last-child` rule otherwise wins and
paints the total ink-on-ink — a bug fixed in v0.5.0).

## 7. Rotated circular stamp (`invoice`)

```html
<div class="stamp"><i>{{invoice.status}}</i></div>
```
```css
.stamp { position: absolute; left: -122px; top: 30px; width: 98px; height: 98px;
  border-radius: 50%; border: 2.5px solid var(--red); color: var(--red);
  transform: rotate(-12deg); opacity: 0.92;
  display: flex; align-items: center; justify-content: center; }
.stamp i { font-style: normal; width: 80px; height: 80px; border-radius: 50%;
  border: 1px solid var(--red); display: flex; align-items: center; justify-content: center;
  font-weight: 800; font-size: 13pt; letter-spacing: 2.5px; }
```
Position the stamp inside `.totals` (which is `position: relative`) so it
sits beside the total panel without overlapping amount text. Use only for
state words such as PAID / DUE / VOID.
