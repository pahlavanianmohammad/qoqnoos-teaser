# Thirteen things that broke

Everything below happened on one 83-second teaser. None of it was visible in the final file; all of it was visible in the renders before it.

They are grouped by how much they cost, not by how interesting they are. Each entry is the same shape: what you see, why it happens, what actually fixed it, and the rule worth keeping.

---

### 1. The 0.13-second drift

**Symptom.** Everything after the phoenix scene landed a beat late. Not enough to look broken — enough that the narrator described the next image over the previous one. Total runtime read 83.27 s when the plan said 83.13 s.

**Cause.** The phoenix segment had **263 frames** but a **container duration of 8.9 s** — `avg_frame_rate` was 2630/89, not 30. The segment had been produced by `minterpolate`, which writes a variable-rate stream; the concat demuxer trusts the container, not the frame count. Every file after it inherited a 0.133 s offset.

**Fix.** Re-encode the segment to true CFR before concatenation:

```
ffmpeg -i s2.mp4 -vf fps=30 -frames:v 263 -r 30 s2_cfr.mp4
```

`nb_read_frames=263`, `duration=8.766667`. The final file then measured 2494 frames and 83.133 s exactly.

**Rule.** A timeline is counted in frames. Verify `nb_read_frames` on every segment you are about to concatenate — `duration` alone will lie to you, and it lies silently.

---

### 2. The strips behind the list

**Symptom.** The five-item card revealed line by line, and behind each revealed line a faint darker rectangle appeared. Five strips instead of one panel.

**Cause.** Two mistakes stacked. The list overlay is a *semi-transparent* dark panel (alpha 253) with white type on top. Revealing a line meant bumping a 66 px crop of that card over an identical-looking base — which composites the panel a second time, so each strip darkened by the panel's own opacity. Then an 10 px slide-in made it worse: the crop no longer aligned with the pixels underneath, so its edges became visible seams.

**What failed first.** Widening the crops to a full 84 px line pitch and removing the slide. Still strips — because the "base" had the items erased and refilled by interpolation between neighbouring rows, so base and crop were never pixel-identical.

**Fix.** Stop compositing the panel more than once. Split the card into a **panel layer** (composited once, at scene start) and **five text-only layers** whose alpha comes from the glyphs alone, with the slide removed. Text fading in over a panel is clean; a panel fading in over a panel is not.

**Rule.** Composite any semi-transparent surface exactly once. Everything that animates on top of it should be opaque marks, not copies of the surface.

---

### 3. The watermark rectangle

**Symptom.** `delogo` erased the generator's corner mark — and left an obvious rectangular smear, horizontal banding inside it, clearly visible on a smooth sunset.

**Cause.** `delogo` interpolates from the region's own border pixels. On a gradient sky that should be invisible; in practice it stitches four edges together and the seams read as bands. A box blur has the mirror problem: on a smooth gradient a blur is invisible, but a blurred *rectangle* against a sharp gradient still shows its corners.

**Fix.** Rebuild the background instead of filtering it. Decode every frame, take the row above the mark and the bottom row of the frame, and interpolate the region column-by-column between them, then add σ≈1.6 of grain so it matches the surrounding noise. 121 frames in numpy, no ffmpeg filter.

**Rule.** A watermark on a smooth, low-detail background is a *reconstruction* problem, not a blur problem. If the background has structure, the honest answer is crop or reframe.

---

### 4. Music that vanished under the voice

**Symptom.** "In some places the music was just shut so the voiceover could be heard." The voice was already loud enough; the bed was disappearing.

**Measurement.** Rendering the bed alone, with and without the sidechain, and diffing the envelopes:

| | median duck under VO | deepest duck | release |
|---|---|---|---|
| first mix | 9.3 dB | 22.5 dB | 300 ms |
| second mix | 4.3 dB | 13.6 dB | 750 ms |

**Cause.** `sidechaincompress` had been set to `threshold=0.045:ratio=10` — near-limiting on every syllable — with a 300 ms release, so the bed snapped down and snapped back up between phrases. It read as a broken fader, not as ducking.

**Fix.** `threshold=0.09:ratio=3.5:attack=45:release=750`, bed raised 2 dB, and the depth verified by measurement rather than by ear.

**Rule.** Ducking has a target number, not a vibe. Render the bed in isolation and diff it; if the deepest duck exceeds ~12 dB on speech, the music will sound switched off.

---

### 5. The poster that was an eight-page worksheet

**Symptom.** The final scene was queued to be rebuilt around "the poster attached to this message". The attachment on disk was a 4.65 MB PDF: eight A4 pages, mean luminance 245, zero extractable text, page one a mirrored school exercise sheet.

**Cause.** A wrong file was attached. Nothing in the filename or the extension said so — it arrived in an `Audios/` folder between the WAV and its transcript, and the message text asserted it was the poster.

**Fix.** Nothing elegant. I said so, built a typographic stand-in card, and asked for the real file. The poster eventually arrived as a 896 × 1141 JPG on the desktop.

**Rule.** Before building a scene around an attachment, prove what it is: page count, dimensions, a thumbnail, one glance. "It should be here" is not evidence that it is.

---

### 6. `MEDIA_SUBMISSION_UNKNOWN`, twice

**Symptom.** Video generation jobs returned `MEDIA_SUBMISSION_UNKNOWN` — `http_status: 0`, `retryable: false`, `terminal: true`, no `task_id` that would ever resolve. Image generation in the same session worked. A later image re-submission failed the same way.

**Cause.** Upstream/transport: the request never reached the queue. Not moderation, not the prompt — the prompt had already worked once.

**Decision.** Not retried. An unknown outcome can mean "not queued" or "queued and billing now"; resubmitting blindly risks two jobs, two charges and two divergent assets. The task ID was recorded, the failure reported plainly, and the plan changed to work with what existed.

**Rule.** Distinguish *failed* from *unknown*. One can be retried; the other needs a human decision. If a pipeline step is unknown, stop that branch — don't re-roll it.

---

### 7. The whip that read as datamosh

**Symptom.** First attempt at a whip-pan transition: 7-tap horizontal average at up to 150 px. It looked like a corrupted file — duplicate edges, ghost frames, no sense of direction.

**Cause.** Rolling a frame and averaging N copies is not motion blur, it's a ghost stack; at 150 px the taps are far enough apart to read as separate images, and `np.roll` wraps content around the frame edges.

**Fix.** 70 px maximum, a warm bloom at the peak to sell the acceleration, and a 1.5 s warm grade on the incoming shot so the orange→cyan clash is bridged rather than hidden. Three candidates were rendered and compared on contact sheets; the whip version won over a gold bloom and a light-bar swipe.

**Rule.** Motion blur needs a single dominant direction and a short throw. Once you can count the copies, it's a bug.

---

### 8. The sound effect applied to silence

**Symptom.** The clip's own roar, meant to swell as the phoenix appeared, was inaudible — and its envelope was shaping nothing.

**Cause.** Filter order:

```
adelay=14250,volume=volume='if(lt(t,1.3),0.46,...,0.20)'
```

`adelay` pads silence at the head, so by the time `volume` evaluates `t`, `t=0` is 14 seconds of nothing. The loud opening of the envelope landed on silence and the effect itself played at the quiet tail value for its entire length.

**Fix.** `volume=volume='...':eval=frame` **before** `adelay`.

**Rule.** Time-dependent filters must sit upstream of anything that shifts time. `adelay`, `atrim`, `asetpts` are all timeline edits; expression filters want the original clock.

---

### 9. Five lines all drawn at y = 0

**Symptom.** The five-axis card showed the heading, then all five bullet lines stacked on top of each other at the very top of the frame.

**Cause.** Each line was pre-cropped to its own 1920×66 strip and pasted at `(0, offset)`. The offset was the animation, not the position — the strip's own band position was never added.

**Fix.** Pre-compose each line onto a full 1920×1080 transparent canvas at its real y, then animate that.

**Rule.** When compositing pre-cropped assets, the crop's origin travels with it. Either bake the position into the asset or carry `(x0, y0)` in the same struct as the image.

---

### 10. Four bytes per pixel down a three-byte pipe

**Symptom.** The whip-transition build died with `BrokenPipeError` on the last third of its frames. The first two variants encoded fine.

**Cause.** One branch returned a `float32` array where the rest returned `uint8`. `tobytes()` on float32 emits 4 bytes per pixel into a pipe declared as `rgb24`. ffmpeg's first frames were fine, then it desynchronised and exited; the writer kept pushing into a closed pipe.

**Fix.** `np.ascontiguousarray(fr, dtype=np.uint8).tobytes()` on every frame, on every branch.

**Rule.** A raw pixel pipe has no schema. Normalise dtype and contiguity at the single point where you write, never at the point where you compute.

---

### 11. The invisible BOM

**Symptom.**

```
[concat] Line 1: unknown keyword '﻿file'
```

A concat list that looked perfect in an editor, printed correctly, and refused to parse.

**Cause.** PowerShell's `Set-Content -Encoding utf8` writes a UTF-8 BOM. The concat demuxer reads the first token of line one and gets `\ufefffile`.

**Fix.** Write the list from Python with `encoding="utf-8", newline="\n"` — no BOM.

**Rule.** Any file a media tool will parse as a script should be written by code you control, with the encoding stated. Shell redirection is not a file writer.

---

### 12. The logo that disappeared

**Symptom.** The mark was visible on eight scenes and gone on the ninth. The corner it sat in measured 10–57 luminance against a mark of 31 — black on near-black.

**Cause.** The choice of black or white logo was made from the *average* corner brightness of the whole scene, and that scene starts dark and ends bright.

**Fix.** White mark everywhere, with a 5 px, 55 % shadow offset by 2 px so it holds on mid-tones. The black file stays in the repo for genuinely light frames.

**Rule.** Pick a logo colour from the darkest frame of the shot, not the average. And give a white mark a shadow; it costs one composite and buys every background.

---

### 13. The shaky stills

**Symptom.** The first cut was made of stills and the client said they looked "a little bit shaky". Nothing in the footage was moving, so nothing should have been shaking.

**Cause.** `zoompan`. It quantises the zoom factor per frame, so a slow push advances in visible single-pixel jumps — a slow crawl of micro-judder that reads as camera shake.

**Fix.** Do the move in Python with sub-pixel sampling: `Image.resize((1920, 1080), BICUBIC, box=(x0, y0, x1, y1))` with float coordinates, easing the zoom with a smoothstep. The same push becomes continuous.

**Rule.** Never animate a transform with an integer-quantised filter. If the motion is slow, the quantisation is the whole outcome.

---

## The pattern

Thirteen failures, four shapes:

- **Time encoded in two places.** Container duration vs frame count; `adelay` vs expression time. Fixed by making frames the only unit and putting clock-dependent filters first.
- **Alpha composited twice.** A semi-transparent surface is not idempotent. Fixed by compositing surfaces once and animating opaque marks over them.
- **Taste standing in for measurement.** "The music feels cut off" became a 9.3 dB number; "the logo is too faint" became a 10–57 luminance reading.
- **Trusting an input.** A worksheet that was called a poster, a container duration that was called a duration.

Every one of them was found by looking at a single still frame, not by watching the video. Export frames at the boundaries — first frame, last frame, the frame where the cut happens — and look at them. The moving picture forgives everything.