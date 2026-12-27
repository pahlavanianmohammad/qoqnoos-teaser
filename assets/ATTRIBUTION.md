# Assets — what each folder is, and where it came from

**دارایی‌ها — هر پوشه چیست و از کجا آمده**

| path | contents | origin |
|---|---|---|
| `audio/vo-full-take-105s.wav` | the single narration take, 24 kHz mono | Gemini 3.8 Flash TTS, AI Studio, one pass |
| `audio/vo-b01..b08.mp3` | the eight blocks used in the mix | cut from the take at silence, pauses rewritten |
| `audio/music-bed.mp3` | the bed, 1.7 MB | **royalty-free**, licensed by the organiser for this film — see `LICENSE.md` §4 |
| `audio/music-ducked-stem.m4a` | the bed after sidechain, for verification | rendered by `s4_mix.py --stem` |
| `audio/phoenix-roar.wav` | the clip's own audio, envelope-shaped | extracted from the 5 s clip |
| `stills/` | nine 16:9 frames, 2752×1536 | text-to-image generation |
| `stills/03b-phoenix-first-frame.png` | the first frame of the clip, 1440p | extracted, used as the transition target |
| `stills/04-black-gold-CUT.png` | the derricks scene | generated, **cut from the film** — kept as a record of the decision |
| `overlays/` | seven full-frame RGBA cards | typeset in Noto Naskh Arabic, exported as PNG |
| `overlays/topics-layers/` | one panel + five 604×45 text sprites | split so the semi-transparent panel is composited once |
| `poster/poster-original.jpg` | the organiser's poster, 896×1141 | supplied |
| `poster/endcard-1920x1080.png` | the end card | poster + re-set type, composed |
| `brand/logo-white.png`, `logo-black.png` | the monogram, 1024², transparent | the organiser's identity |
| `brand/logo-gold.png`, `logo-colour.png` | colour variants | the organiser's identity |
| `video/phoenix-5s-720p.mp4` | 121 frames, 24 fps, 1280×720 | image-to-video generation |
| `skills/skill-evolution-suggestions.png` | the CREATE NEW SKILLS panel, 410×416 | screenshot of the QwenWork task panel, taken after the build |

## Two notes worth keeping

**The cut scene is in the repository.** `04-black-gold-CUT.png` exists so that the decision in `docs/04-decisions.md#4` can be checked by looking at what was rejected. A folder of only the good takes is a portfolio; a folder with the rejected one is a record.

**The overlay cards are PNGs, not a script.** They could have been generated at render time from text and a font — and that would have made the repository more elegant and the build more fragile (font versions, shaping engines, and Arabic justification between machines). The cards are the thing that shipped; they are committed as the thing that shipped. If you re-typeset them, keep the lower third at y = 584 and the axis sprites at 604 × 45.