# Shot 03 — «ققنوس» / Phoenix rise — Wan-family i2v brief

**Start frame:** `phoenix-first-frame-1920x1080.png` (or 2560×1440 — same crop, 16:9, clean, no baked text).
Aspect follows the uploaded image, so 16:9 comes for free.

---

## Which model

| Pick | Why |
|---|---|
| **Wan 3.0** (VIP) | Built for cinematic single shots, takes a first frame, and exposes seed + negative prompt + prompt-expansion toggle. That control set is what makes a retake repeatable. |
| **HappyHorse 1.1** (fallback) | "Consistency, rich detail" is what protects feather detail from melting. Use it if Wan 3.0 stays locked, or as an A/B test on the same prompt. |
| ~~Wan 3.0 Prime~~ | Meant for multi-shot story output. We need one unbroken take — the thing it adds is cut risk. |
| ~~HappyWan~~ | "Up to 45 s" is a length claim, not a quality claim. Long renders drift; we want 8 s. |
| ~~HappyWan Prime~~ | Sells lifelike faces and dialogue. Neither is in this shot. |

---

## The prompt (paste this — it is short on purpose)

> Static background. The phoenix beats its wings twice, slow and heavy, each downstroke driving it a little higher until it has risen a body-length above the peak; on the second upstroke the wings sweep wide and hold open at full span. Feathers flex and separate at the tips, embers shake loose and drift down toward the summit, thin smoke trails off the wing edges. Slow dolly in, low angle, one unbroken take. Warm god-rays stay fixed behind the peak, cyan rim light on the wing edges.

78 words. Wan drops details past ~120 words, and **one clear action** beats a choreography list — that is the whole reason the Seedance version had to go.

**Do not re-describe the phoenix, the mountains or the palette.** The model already sees them in the start frame; repeating them competes with the pixels and is the usual cause of drift.

---

## Settings

- **Mode:** first-frame image to video. **Duration 8 s** (2–30 s supported).
- **Resolution:** 1080p final. Test once at 720p if you want a cheap read on the wording.
- **Negative prompt:** `blurry, flickering, extra wings, second bird, deformed bird, melting feathers, morphing mountain, camera shake, fast zoom, cut, text, watermark`
- **Prompt expansion: OFF.** On, it rewrites and quietly adds camera moves.
- **Seed:** note the number on your first good take. Change one phrase at a time, keep the seed.
- **Duration note:** duration changes the latent shape, so a 5 s test is not a preview of the 8 s render. Judge wording at 8 s.

---

## If it comes back wrong

| Symptom | Fix |
|---|---|
| Whole frame boils, mountains breathe | "Static background" is already in — lower motion strength, keep the seed |
| Extra wing joints, split tail | Negative prompt is not firing; add `deformed bird, extra wings`, reduce motion |
| Bird rises too fast / leaves frame | Replace "a body-length" with "a little higher, staying centred in frame" |
| Clip feels frozen | Add a physics verb only: "embers pouring from the tail, smoke pouring off the wing edges" |
| Slow push-in ignored | Camera clause is already in sentence 1 — drop "one unbroken take" so it is not competing |

---

## On the end image

Wan 3.0's public mode list is **first-frame** i2v, not first-and-last. So skip the end frame — it buys nothing here and risks the model blending toward it. If your panel does expose a last-frame input, tell me and I will write one for that mode.

---

## When you hand it over

I need: 16:9, ≥1920×1080, no baked text, and the seed noted. This shot holds **7.7 s** in the cut, so an 8 s clip lands almost exactly; if the motion settles by 7 s I trim the tail, and if it runs short I hold the final frame. Audio mix is untouched either way.