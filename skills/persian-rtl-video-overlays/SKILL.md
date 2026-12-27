---
name: persian-rtl-video-overlays
description: Typeset Persian/Arabic text as transparent PNG overlays for 1080p video, with correct RTL shaping, lower-third geometry, single-composite alpha, and a frame-level verification step. Use when building titles, cards, or lower thirds for Persian video in ffmpeg or a Python frame renderer.
version: 1.0.0
---

# Persian RTL video overlays

Video type in Persian fails in four specific ways: the letters do not join, the
line reads left-to-right, a semi-transparent panel darkens when it is animated,
and the crop origin travels with a pre-cropped strip. This skill encodes the
fixes, in the order they matter.

## When to use

- Building title cards, lower thirds, or list reveals for Persian/Arabic video.
- Working in ffmpeg's `drawtext`, or compositing PNGs in a Python frame loop.
- Any time a card has to fade, slide, or reveal line by line over moving footage.

## 1. Font and shaping

Use a text face with full Arabic-script coverage. **Noto Naskh Arabic** (Bold for
names and headings, Regular for body) is the safe default and ships with Windows
at `C:\Windows\Fonts\NotoNaskhArabic-Bold.ttf`.

```python
from PIL import ImageFont
font = ImageFont.truetype(r"C:\Windows\Fonts\NotoNaskhArabic-Bold.ttf", 96)
```

- Pillow **with libraqm** shapes Arabic correctly and handles bidi. Check with
  `ImageFont.core.HAVE_RAQM`; if it is `False`, either install a raqm-enabled
  Pillow wheel, or pre-shape with `arabic_reshaper` + `python-bidi` and never
  edit the string afterwards.
- Keep the ZWNJ (`\u200c`) in words like «می‌شود». Removing it changes the word.
- Persian digits (`۰۱۲۳۴۵۶۷۸۹`) are not Latin digits. Use them on screen even if
  the code stores ASCII.

**Prefer exporting the finished card to PNG and committing the PNG.** Rendering
type at build time makes the film depend on a font version, a shaping engine,
and an Arabic justification algorithm on every machine that rebuilds it.

## 2. Geometry: full-frame canvas, never a crop

Every overlay is **1920 × 1080 RGBA**, fully transparent except the type.

A pre-cropped strip carries its own origin. If you paste it at the animation
offset instead of its real `y`, every line lands at the top of the frame — and
if you widen the crop to "fix" it, the panel behind the text is composited a
second time and each line darkens.

```python
canvas = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
canvas.paste(line_sprite, (0, 0), line_sprite)   # position is baked into the sprite
```

Geometry that works at 1080p, measured from a shipped film:

| element | value |
|---|---|
| lower third top | `y = 584` |
| left margin | `x = 33` |
| right margin | `x = 1887` |
| one list line sprite | 604 × 45 px, placed at `x = 1168` for RTL text on the right |
| card heading | 64 px Bold; body 44 px Regular; name up to ~150 px |

Type follows the picture: if the subject is low-left, put the card upper-right
rather than moving the shot.

## 3. Alpha: composite the surface once

A semi-transparent panel is **not idempotent**. Compositing it twice darkens it
by its own opacity, and the seam is visible on a gradient.

Split the card into:

- **one panel layer**, composited once at scene start (alpha 253 of 255);
- **text sprites whose alpha comes from the glyphs alone**, composited per frame.

Fade a text sprite by scaling its alpha channel per frame:

```python
def with_alpha(img, k):
    if k >= 0.999:
        return img
    out = img.copy()
    out.putalpha(img.getchannel("A").point(lambda v: int(v * k)))
    return out

k = smoothstep((t - cue_at) / fade)          # 0 -> 1 over 0.45-1.15 s
frame = Image.alpha_composite(frame, with_alpha(sprite, k))
```

Never fade a crop of the finished card over the card. That is a second composite
with a moving offset — it produces strips and seams, both of which look like a
rendering bug and are actually a compositing one.

## 4. Timing

- Place the cue **0.15–0.25 s before** the spoken word, so the text is already
  there when the syllable lands.
- Fade 0.45 s for a line, 0.95–1.15 s for a whole card.
- A 14 px upward slide on the same smoothstep reads as "attached to the voice";
  a 10 px slide on a cropped strip reads as a seam.
- One emphasis lever at a time: bold, or large, or coloured — never all three.

## Verification (do not skip)

Export the frames at the boundaries and look at them. The moving picture forgives
everything; a still frame does not.

```bash
# the cue, the fade midpoint, and the settled state
ffmpeg -ss 1.30 -i build/segments/s1a.mp4 -frames:v 1 /tmp/cue.png
ffmpeg -ss 1.85 -i build/segments/s1a.mp4 -frames:v 1 /tmp/mid.png
ffmpeg -ss 3.20 -i build/segments/s1a.mp4 -frames:v 1 /tmp/settled.png
```

Check, in this order:

1. Do the letters join, and does the line read right-to-left?
2. Is the text inside the safe area on all four sides?
3. Is the panel one flat tone, with no strips or gradient bands?
4. Does the first line sit where the last line will sit — no drift between lines?
5. Is the logo still legible on **this** frame, not on the scene average?

## Pitfalls

- **`drawtext` with a Persian string** re-orders the glyphs unless the text is
  pre-shaped; the output looks like reversed letters. Use PNGs.
- **Cropping a card to animate it** moves the origin — bake the position instead.
- **Animating with `zoompan`** to fake motion on a still quantises per frame and
  reads as camera shake. Do transforms with float crop boxes in Pillow.
- **Choosing a logo colour from average luminance** fails on any scene that
  starts dark and ends bright. Sample the darkest frame.
- **A skill without a verification step is a wish.** The export-and-look step is
  the skill.