# Pagola intro video

**Final render:** [`pagola-intro.mp4`](pagola-intro.mp4) — 50.0 s, 1920×1080, 30 fps, H.264 + AAC stereo 48 kHz, 4.1 MB (faststart).
**Posters:** [`pagola-intro-poster.png`](pagola-intro-poster.png) (library wall, frame at 18.4 s) and [`pagola-intro-poster-compare.png`](pagola-intro-poster-compare.png) (scene 3, frame at 24.6 s).
**Source:** [`intro/timeline.json`](intro/timeline.json) (scene timings + ElevenLabs word alignments), [`intro/build_scene.py`](intro/build_scene.py) → [`intro/scene.json`](intro/scene.json) (Arteria scene), [`intro/build_cards.py`](intro/build_cards.py) → `intro/cards/` (cards baked from `gallery/` plus the hand-built `freeform.png`), [`intro/script.md`](intro/script.md) (script, voice + word timings, mix), `intro/vo/` (raw ElevenLabs clips), `intro/audio/voiceover.mp3` and `intro/audio/soundtrack.mp3` (mixed bed).

The film is in English: voiceover by **George — Warm, Captivating
Storyteller** (`JBFqnCBsd6RMkjVDRZzb`), model **Eleven v4** (`eleven_v4`),
generated with the **ElevenLabs CLI 1.21.0** (`convert_with_timestamps` for
word-level timing); stability 0.38, similarity 0.8, style 0.45, speaker
boost on, speed 0.97; pauses over 0.34 s trimmed, `atempo=1.12`, 48 kHz.
Music: **"Your Breath" — Eugenio Mininni** (Mixkit track 634, Mixkit Stock
Music Free License), cut to 50 s with fades and ducked under the voiceover;
final mix −16.0 LUFS, peak −1.8 dBFS. Motion graphics are drawn by
**Arteria** from one JSON scene; no browser, Node, or video editor involved.
Encoded with ffmpeg.

## Scenes (total 50.00 s)

| # | Scene | Start (s) | Duration (s) | Voice starts (s) | Content |
|---|---|---|---|---|---|
| 1 | `open` | 0.00 | 7.00 | 0.40 | Pagola logo; "Beautiful documents used to take hours. Now they take one sentence." / "Meet Pagola." |
| 2 | `library` | 7.00 | 12.50 | 7.40 | Count to **14**; 14 template cards + "or your own HTML" (5×3 wall); "14 art directions · 7 paper classes" checklist |
| 3 | `cursor` | 19.50 | 6.00 | 19.80 | "It doesn't look generated. It looks designed." — plain doc → Report template |
| 4 | `workflow` | 25.50 | 8.00 | 25.80 | `invoice.json` → `pagola render invoice \` → `invoice.pdf` + page QA scan |
| 5 | `engine` | 33.50 | 8.50 | 33.80 | The binary: **600 KB** pagola CLI (`pagola CLI · native Blood binary`); no frameworks or toolchain; 0.01 s invoice render |
| 6 | `close` | 42.00 | 8.00 | 42.50 | Pagola logo; "From prompt to print."; github.com/maulanashalihin/pagola-pdf |

## Rebuild

```bash
python3 intro/build_cards.py                 # re-bake the template cards from gallery/ (Pillow)
python3 intro/build_scene.py                 # timeline.json -> scene.json
cd intro
arteria check scene.json                     # 1920x1080, 30 fps, 6 scenes, 50.00 s, 1500 frames, 0 warnings
arteria render scene.json -o /tmp/pagola-intro.mp4 --crf 18 --preset medium
ffmpeg -y -i /tmp/pagola-intro.mp4 -c copy -movflags +faststart ../pagola-intro.mp4
ffmpeg -y -ss 18.4 -i ../pagola-intro.mp4 -frames:v 1 ../pagola-intro-poster.png
ffmpeg -y -ss 24.6 -i ../pagola-intro.mp4 -frames:v 1 ../pagola-intro-poster-compare.png
```

The scene references `cards/*.png`, `gallery/*.png`, `audio/soundtrack.mp3`
and `../../brand/logo-dark.png`. To regenerate the voiceover, see
`intro/script.md`; the raw per-scene clips and word alignments drive the
reveal timings.
