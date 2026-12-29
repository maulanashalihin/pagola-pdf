// Draw the Pagola README hero banner (light + dark) with Bediz.
// https://github.com/code-a-man/bediz
//
// Usage:
//   npm install --no-save @code-a-man/bediz
//   node scripts/draw_readme_banner.mjs [outDir]      # default: brand/
//
// Outputs readme-light.png and readme-dark.png (1600x460, transparent rounded
// corners). The collage uses the real first pages from gallery/*.png so the
// banner always shows the current template designs. Tagline/meta use Inter
// (OFL, see brand/OFL-Inter.txt); the script downloads the variable font once
// into the OS temp dir if missing.

import { existsSync } from 'node:fs'
import { mkdir, readFile, writeFile } from 'node:fs/promises'
import os from 'node:os'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { createCanvas, GlobalFonts, loadImage } from '@code-a-man/bediz'

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
const OUT = path.resolve(process.argv[2] || path.join(ROOT, 'brand'))

const FONT_URL =
  'https://raw.githubusercontent.com/google/fonts/main/ofl/inter/Inter%5Bopsz%2Cwght%5D.ttf'
const FONT_PATH = process.env.INTER_FONT_PATH || path.join(os.tmpdir(), 'pagola-Inter-var.ttf')

async function ensureFont() {
  if (!existsSync(FONT_PATH)) {
    const res = await fetch(FONT_URL)
    if (!res.ok) throw new Error(`Inter download failed: HTTP ${res.status}`)
    await writeFile(FONT_PATH, Buffer.from(await res.arrayBuffer()))
  }
  const registered = GlobalFonts.registerFromPath(FONT_PATH, 'Inter')
  if (!registered) throw new Error(`could not register ${FONT_PATH}`)
}

const W = 1600
const H = 460
const RADIUS = 24

const THEMES = {
  light: {
    bg: '#f4efe5',
    text: '#1b1215',
    meta: '#6b6259',
    arrow: '#8c1f18',
    border: 'rgba(27,18,21,0.12)',
    shadow: 'rgba(27,18,21,0.18)',
    lockup: 'brand/logo.png',
  },
  dark: {
    bg: '#17130f',
    text: '#f2ede3',
    meta: '#b9ab9e',
    arrow: '#ff5c74',
    border: 'rgba(242,237,227,0.16)',
    shadow: 'rgba(0,0,0,0.55)',
    lockup: 'brand/logo-dark.png',
  },
}

// Real template pages shown on the right — update names if the gallery changes.
const PAGES = [
  { file: 'gallery/financial-report.png', h: 238, dy: 12, angle: -2.2 },
  { file: 'gallery/poster.png', h: 238, dy: 0, angle: 1.4 },
  { file: 'gallery/menu.png', h: 238, dy: 12, angle: -1.2 },
  { file: 'gallery/book.png', h: 238, dy: 0, angle: 2.0 },
]

function drawTracked(ctx, text, x, y, tracking) {
  ctx.letterSpacing = `${tracking}px`
  ctx.fillText(text, x, y)
  const w = ctx.measureText(text).width
  ctx.letterSpacing = '0px'
  return w
}

async function drawBanner(themeName) {
  const t = THEMES[themeName]
  const canvas = createCanvas(W, H)
  const ctx = canvas.getContext('2d')
  ctx.imageSmoothingEnabled = true
  ctx.imageSmoothingQuality = 'high'

  ctx.save()
  ctx.beginPath()
  ctx.roundRect(0, 0, W, H, RADIUS)
  ctx.clip()
  ctx.fillStyle = t.bg
  ctx.fillRect(0, 0, W, H)

  // ---- left editorial block ----
  const lockup = await loadImage(await readFile(path.join(ROOT, t.lockup)))
  // logo.svg is 378.9x128.1 with 4px padding; PNG is 1800x609 with 19px padding.
  const lw = 480
  const lh = (lw * lockup.height) / lockup.width
  const lx = 88 - (19 / 1800) * lw
  const ly = 38 - (19 / 609) * lh
  ctx.drawImage(lockup, lx, ly, lw, lh)

  ctx.textBaseline = 'alphabetic'
  ctx.fillStyle = t.text
  ctx.font = '600 38px Inter'
  ctx.fillText('HTML templates + JSON data', 88, 252)

  ctx.fillStyle = t.arrow
  ctx.fillText('→', 88, 304)
  const arrowW = ctx.measureText('→').width
  ctx.fillStyle = t.text
  ctx.fillText('print-ready PDF', 88 + arrowW + 12, 304)

  // meta strip
  ctx.font = '700 15px Inter'
  ctx.fillStyle = t.meta
  const metaItems = ['14 TEMPLATES', '14 ART DIRECTIONS', 'ONE COMMAND']
  let mx = 88
  const metaY = 366
  metaItems.forEach((item, i) => {
    if (i > 0) {
      ctx.fillStyle = t.arrow
      ctx.fillRect(mx + 4, metaY - 9, 7, 7)
      mx += 25
      ctx.fillStyle = t.meta
      ctx.font = '700 15px Inter'
    }
    mx += drawTracked(ctx, item, mx, metaY, 2.1)
    mx += 2
  })

  // ---- right collage of real gallery pages ----
  const areaLeft = 835
  const areaRight = 1552
  const gap = 16
  const widths = []
  const images = []
  for (const p of PAGES) {
    const img = await loadImage(await readFile(path.join(ROOT, p.file)))
    images.push(img)
    widths.push((p.h * img.width) / img.height)
  }
  const totalWidth = widths.reduce((a, b) => a + b, 0) + gap * (PAGES.length - 1)
  const scale = Math.min(1, (areaRight - areaLeft) / totalWidth)
  let x = areaLeft + ((areaRight - areaLeft) - totalWidth * scale) / 2
  PAGES.forEach((p, i) => {
    const img = images[i]
    const w = widths[i] * scale
    const h = p.h * scale
    const cx = x + w / 2
    const cy = 62 + p.dy + h / 2
    ctx.save()
    ctx.translate(cx, cy)
    ctx.rotate((p.angle * Math.PI) / 180)
    ctx.shadowColor = t.shadow
    ctx.shadowBlur = 26
    ctx.shadowOffsetY = 10
    ctx.fillStyle = '#ffffff'
    ctx.fillRect(-w / 2, -h / 2, w, h)
    ctx.shadowColor = 'transparent'
    ctx.shadowBlur = 0
    ctx.shadowOffsetY = 0
    ctx.drawImage(img, -w / 2, -h / 2, w, h)
    ctx.strokeStyle = t.border
    ctx.lineWidth = 1
    ctx.strokeRect(-w / 2, -h / 2, w, h)
    ctx.restore()
    x += w + gap
  })

  ctx.restore()

  // inner hairline
  ctx.save()
  ctx.beginPath()
  ctx.roundRect(0.75, 0.75, W - 1.5, H - 1.5, RADIUS - 0.5)
  ctx.strokeStyle = t.border
  ctx.lineWidth = 1.5
  ctx.stroke()
  ctx.restore()

  return canvas
}

await ensureFont()
await mkdir(OUT, { recursive: true })
for (const theme of ['light', 'dark']) {
  const png = await (await drawBanner(theme)).encode('png')
  const out = path.join(OUT, `readme-${theme}.png`)
  await writeFile(out, png)
  console.log(`wrote ${out} (${W}x${H}, ${png.length} bytes)`)
}
