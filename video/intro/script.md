# Intro video script (English)

**Format:** 1920×1080, 30 fps, 50.00 s, English voiceover.
**Voice:** ElevenLabs CLI 1.21.0 · model `eleven_v4` · voice **George — Warm, Captivating Storyteller** (`JBFqnCBsd6RMkjVDRZzb`) · stability 0.38, similarity 0.8, style 0.45, speaker boost on, speed 0.97 · raw `mp3_44100_128` + `convert_with_timestamps` word alignment · pauses > 0.34 s trimmed, `atempo=1.12`, 48 kHz.
**Music:** "Your Breath" — Eugenio Mininni (Mixkit track 634, Mixkit Stock Music Free License); 50 s cut from 0.44 s of the source, fade in 0.12 s, fade out `st=45.6 d=4.3`, pre-gain −9.8 dB, ducked 5 dB under the voiceover.
**Mix:** voiceover normalised to −17.1 LUFS (`alimiter` −4.5 dBFS), final mix **−16.0 LUFS**, peak **−1.8 dBFS** (AAC stereo 48 kHz).
**Graphics:** Arteria — `scene.json` in this folder; 14 template cards + freeform card baked from `gallery/*.png`.
**Thumbnail frame:** `pagola-intro.mp4` prepends one frame (1/30 s) of `brand/library.png` (= `video/pagola-intro-thumbnail.png`) before the film so WhatsApp/X link and video previews show the template library; audio is delayed by the same frame (50.03 s total).

## Narration and timing

| # | Scene | Scene start | VO start | Clip length | Narration |
|---|---|---|---|---|---|
| 1 | `open` | 0.00 | 0.40 | 5.65 s | Beautiful documents used to take hours. Now they take one sentence. Meet Pagola. |
| 2 | `library` | 7.00 | 7.40 | 10.88 s | Fourteen print-ready templates. Reports that win the room. Invoices that get paid. Decks, books, menus, certificates. Every format your business runs on. |
| 3 | `cursor` | 19.50 | 19.80 | 5.08 s | Most AI documents look like AI documents. This one looks designed. |
| 4 | `workflow` | 25.50 | 25.80 | 7.09 s | Your agent fills the JSON. One command renders the PDF. And every page is checked before it reaches you. |
| 5 | `engine` | 33.50 | 33.80 | 7.79 s | One six-hundred kilobyte binary. No frameworks, no toolchain. A full invoice, rendered in ten milliseconds. |
| 6 | `close` | 42.00 | 42.50 | 5.01 s | Pagola. From prompt to print. Free and open source, available now. |

## Word timings from ElevenLabs (seconds from clip start, post-tempo)

- **VO1 (open):** Beautiful@0.00 documents@0.50 used@1.07 to@1.25 take@1.36 hours.@1.64 Now@2.57 they@2.93 take@3.07 one@3.36 sentence.@3.57 Meet@4.64 Pagola.@4.93
- **VO2 (library):** Fourteen@0.00 print-ready@0.64 templates.@1.14 Reports@2.21 that@2.79 win@2.93 the@3.14 room.@3.52 Invoices@3.95 that@4.52 get@4.73 paid.@4.88 Decks,@5.80 books,@6.38 menus,@6.95 certificates.@7.52 Every@8.59 format@8.95 your@9.30 business@9.52 runs@10.02 on.@10.23
- **VO3 (cursor):** Most@0.00 AI@0.36 documents@0.71 look@1.36 like@1.57 AI@1.79 documents.@2.36 This@3.25 one@3.43 looks@3.79 designed.@4.00
- **VO4 (workflow):** Your@0.00 agent@0.29 fills@0.71 the@1.07 JSON.@1.45 One@2.02 command@2.23 renders@2.66 the@3.09 PDF.@3.23 And@4.23 every@4.45 page@4.88 is@5.09 checked@5.41 before@5.66 it@5.95 reaches@6.05 you.@6.45
- **VO5 (engine):** One@0.00 six-hundred@0.36 kilobyte@0.93 binary.@1.36 No@2.29 frameworks,@2.50 no@3.29 toolchain.@3.50 A@4.57 full@4.71 invoice,@5.00 rendered@5.71 in@6.14 ten@6.39 milliseconds.@6.57
- **VO6 (close):** Pagola.@0.02 From@1.00 prompt@1.21 to@1.64 print.@1.79 Free@2.57 and@2.93 open@3.07 source,@3.43 available@4.21 now.@4.50

## Voiceover notes

- Raw clips: `vo/vo1.mp3` … `vo/vo6.mp3`; processed word manifest: `vo/words.json`.
- For the Pagola rebrand VO1 (“Meet Pagola.”), VO2 (“Fourteen …”) and VO5 (“One six-hundred kilobyte binary.”) were regenerated with the same voice/settings; VO6 reuses **“Pagola.”** from the new VO1 joined to the existing “From prompt to print. Free and open source, available now.” tail (same voice, same settings) after the ElevenLabs character quota ran out. Replace `vo/vo6.mp3` with a single fresh take and re-run the processing when quota allows.
- Generation command:

```bash
elevenlabs text-to-speech convert_with_timestamps \
  --text "Pagola. From prompt to print. Free and open source, available now." \
  --voice-id JBFqnCBsd6RMkjVDRZzb --model-id eleven_v4 \
  --voice-settings.stability 0.38 --voice-settings.similarity-boost 0.8 \
  --voice-settings.style 0.45 --voice-settings.use-speaker-boost true \
  --voice-settings.speed 0.97 \
  --output-format mp3_44100_128 --format json
```

Decode `audio_base64` from the JSON response to an MP3 and use
`normalized_alignment` for timing; trim gaps > 0.34 s, apply `atempo=1.12`
and resample to 48 kHz. Voice offsets in ms: vo1 400, vo2 7400, vo3 19800,
vo4 25800, vo5 33800, vo6 42500.

## On-screen facts

The `pagola` CLI binary is 620,979 bytes (~606 KiB, shown as 600 KB): one
native binary with no runtime dependencies. The invoice example renders in
0.01 s on this machine (pagola 0.10.0). `blood-browser` is a separate
prerequisite binary installed outside the pagola binary and is not counted
in the 600 KB.

## Render

```bash
arteria check scene.json
arteria render scene.json -o /tmp/pagola-intro.mp4 --crf 18 --preset medium
ffmpeg -y -i /tmp/pagola-intro.mp4 -c copy -movflags +faststart ../pagola-intro.mp4
```
