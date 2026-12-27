"""Stage 2 - turn the voice block durations into a frame-exact timeline.

Reads  : build/vo/vo.json
Writes : data/timeline.json

Every scene length is lead + voice + tail, counted in FRAMES. Seconds only
appear at the edges, for humans. The total must be exactly 2494 frames.
"""

import json

import config as C

# which voice block belongs to which scene group
VO_FOR_SCENE = [1, 1, 2, 3, 4, 5, 6, 7, 8]
# block 1 covers two shots: the ash/title card, then the ignition/tagline
SPLIT_S1A = 232


def main():
    vo = json.loads((C.VO_DIR / "vo.json").read_text(encoding="utf-8"))
    dur = {b["n"]: b["duration"] for b in vo}

    frames, cursor = [], 0
    for i, block in enumerate(VO_FOR_SCENE):
        total = round((C.VO_LEAD[block - 1] + dur[block] + C.VO_TAIL[block - 1]) * C.FPS)
        if i == 0:
            frames += [SPLIT_S1A, total - SPLIT_S1A]
        elif i == 1:
            continue                       # already emitted as the second half of block 1
        else:
            frames.append(total)

    drift = sum(frames) - C.TOTAL_FRAMES
    if abs(drift) > 2:
        raise SystemExit(
            f"plan is {drift:+d} frames off the reference cut. "
            "Round-trip rounding cannot explain that - check VO_LEAD/VO_TAIL "
            "against data/timeline.json before changing anything."
        )
    if drift:
        print(f"note: absorbing {drift:+d} frames of rounding in the end card")
        frames[-1] -= drift

    assert sum(frames) == C.TOTAL_FRAMES == sum(s["frames"] for s in C.SCENES), \
        (sum(frames), C.TOTAL_FRAMES)

    scenes, start = [], 0
    for sc, n in zip(C.SCENES, frames):
        scenes.append(dict(id=sc["id"], frames=n, start_frame=start,
                           start=round(start / C.FPS, 3),
                           duration=round(n / C.FPS, 3),
                           src=str(sc["src"].relative_to(C.ROOT))))
        start += n

    # voice offsets: each block starts `lead` into its scene
    vo_offsets = []
    for i, sc in enumerate(scenes):
        if i == 1:
            continue                       # block 1 starts inside s1a, not s1b
        block = VO_FOR_SCENE[i]
        vo_offsets.append(dict(n=block, scene=sc["id"],
                               at=round(sc["start"] + C.VO_LEAD[block - 1], 3),
                               duration=dur[block]))

    cues = []
    for sc_id, card, at, fade, slide in C.CUES:
        s = next(x for x in scenes if x["id"] == sc_id)
        cues.append(dict(scene=sc_id, card=card, at=round(s["start"] + at, 3),
                         fade=fade, slide=slide))

    axes = next(x for x in scenes if x["id"] == "s4")
    for i, at in enumerate(C.AXES_LINES, 1):
        cues.append(dict(scene="s4", card=f"topics-layers/06-txt{i}.png",
                         at=round(axes["start"] + C.AXES_LEAD + at - 0.25, 3),
                         fade=0.45, slide=0))

    out = dict(fps=C.FPS, width=C.W, height=C.H, total_frames=C.TOTAL_FRAMES,
               total_seconds=round(C.TOTAL_FRAMES / C.FPS, 3),
               speech_seconds=round(sum(dur.values()), 3),
               scenes=scenes, vo=vo_offsets, cues=cues)

    C.DATA.mkdir(parents=True, exist_ok=True)
    (C.DATA / "timeline.json").write_text(json.dumps(out, indent=1, ensure_ascii=False),
                                          encoding="utf-8")

    for sc in scenes:
        print(f"  {sc['id']:>4}  {sc['start']:6.2f}s  {sc['frames']:4d} fr  {sc['duration']:6.3f}s")
    print(f"total {sum(frames)} frames / {sum(frames) / C.FPS:.3f} s -> data/timeline.json")


if __name__ == "__main__":
    main()