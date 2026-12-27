"""Single source of truth for the Qoqnoos teaser build.

Every script imports from here. Nothing below the repo root is hard-coded:
clone the repository, install the requirements, and the paths resolve.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ---- source material -------------------------------------------------------
VO_TAKE = ROOT / "assets" / "audio" / "vo-full-take-105s.wav"
MUSIC = ROOT / "assets" / "audio" / "music-bed.mp3"
ROAR = ROOT / "assets" / "audio" / "phoenix-roar.wav"      # optional; skipped if absent
STILLS = ROOT / "assets" / "stills"
OVERLAYS = ROOT / "assets" / "overlays"
BRAND = ROOT / "assets" / "brand"
POSTER = ROOT / "assets" / "poster"
CLIP = ROOT / "assets" / "video" / "phoenix-5s-720p.mp4"

# ---- build output ----------------------------------------------------------
BUILD = ROOT / "build"          # intermediate, git-ignored
VO_DIR = BUILD / "vo"
SEG_DIR = BUILD / "segments"
AUDIO_DIR = BUILD / "audio"
DATA = ROOT / "data"
RENDERS = ROOT / "renders"

# ---- format ----------------------------------------------------------------
W, H, FPS = 1920, 1080, 30
TOTAL_FRAMES = 2494
TOTAL_SECONDS = TOTAL_FRAMES / FPS          # 83.1333

# ---- brand placement -------------------------------------------------------
LOGO = BRAND / "logo-white.png"
LOGO_H = 96                                  # px, scaled from 1024 square
LOGO_XY = (52, H - LOGO_H - 44)              # bottom-left, 44 px margin
LOGO_SHADOW = dict(offset=(2, 2), blur=5, opacity=0.55)

# ---- audio targets ---------------------------------------------------------
VO_LUFS = -16.0          # per block, before the mix
BED_LUFS = -24.0         # music bed
MIX_LUFS = -15.0         # final integrated
SAMPLE_RATE = 48000
DUCK = dict(threshold=0.09, ratio=3.5, attack=45, release=750, makeup=1)

# ---- scene table -----------------------------------------------------------
# frames are authoritative; `src` is a still, a card, or a pre-built segment.
SCENES = [
    dict(id="s1a", src=STILLS / "01-ash.png",       frames=232, zoom=(1.03, 1.08), centre=((0.50, 0.52), (0.50, 0.50))),
    dict(id="s1b", src=STILLS / "02-ignition.png",  frames=202, zoom=(1.12, 1.04), centre=((0.50, 0.50), (0.50, 0.50))),
    dict(id="s2",  src=SEG_DIR / "s2_cfr.mp4",      frames=263, zoom=None,        centre=None),
    dict(id="s3",  src=STILLS / "06-creator.png",   frames=178, zoom=(1.09, 1.02), centre=((0.48, 0.50), (0.50, 0.50))),
    dict(id="s4",  src=STILLS / "05-hope.png",      frames=713, zoom=(1.05, 1.13), centre=((0.50, 0.48), (0.52, 0.50))),
    dict(id="s5",  src=STILLS / "05-hope.png",      frames=211, zoom=(1.20, 1.10), centre=((0.50, 0.52), (0.50, 0.50))),
    dict(id="s6",  src=STILLS / "07-prize.png",     frames=220, zoom=(1.04, 1.10), centre=((0.50, 0.50), (0.50, 0.50))),
    dict(id="s7",  src=STILLS / "08-bootcamp.png",  frames=210, zoom=(1.06, 1.00), centre=((0.50, 0.48), (0.50, 0.50))),
    dict(id="s8",  src=POSTER / "endcard-1920x1080.png", frames=265, zoom=(1.00, 1.035), centre=((0.50, 0.50), (0.50, 0.50))),
]

# overlay cue sheet: (scene, card, in_seconds_relative_to_scene, fade_seconds, slide_px)
CUES = [
    ("s1a", "01-title.png",   1.30, 1.15,  0),
    ("s1b", "02-tagline.png", 2.85, 0.95, 14),
    ("s5",  "05-open.png",    0.20, 0.95, 14),
    ("s6",  "04-prize.png",   0.35, 0.95, 14),
    ("s7",  "07-bootcamp.png",0.35, 0.95, 14),
]

# the five-axes card is one panel plus five text layers, never a re-composited crop
AXES_PANEL = ("s4", "topics-layers/06-base.png", 0.15, 0.70)
AXES_LINES = [3.14, 6.94, 11.00, 14.96, 19.46]     # seconds into s4's VO
AXES_LEAD = 0.35                                    # VO offset inside the scene

# voice blocks: lead-in and tail per scene, and the pause length used when re-stitching
VO_LEAD = [1.55, 0.25, 0.30, 0.35, 0.30, 0.30, 0.30, 0.55]
VO_TAIL = [0.86, 0.50, 0.49, 0.54, 0.45, 0.46, 0.50, 4.29]
PAUSE   = [0.55, 0.34, 0.34, 0.44, 0.34, 0.42, 0.34, 0.48]