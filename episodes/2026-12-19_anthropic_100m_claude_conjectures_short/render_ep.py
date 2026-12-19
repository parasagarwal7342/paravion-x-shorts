"""PARAVION X v3 extension wrapper (19 Dec 2026): adds parameterized servers3d, money3d, and dna3d double-helix explainer."""
import sys, os, json, math, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, "/workspace/paravion-x-shorts")
import render_short_v3 as V3
from render_short_v3 import (
    V, R, L, W, H, CX, SS, ACC, INK, WHITE, RED,
    Cam, box, draw_solids, floor_grid, layer2x, flatten, light_bg,
    ease, smooth, clamp, lerp, extruded, head_tag, label_chip,
    photo_title, split_ab, wt, plane_photo, graded, to_frame
)

def sc_money3d_param(seg, lt, dur, words, i):
    ts = seg["_split"]
    label_target = float(seg.get("count_target", 100))
    prefix = seg.get("count_prefix", "$")
    suffix = seg.get("count_suffix", "M")
    def A(lt): return photo_title(seg, lt, dur, ts, yaw=(8, -3), pitch=(-3, 1), zoom=(1.0, 1.1))
    def B(lt):
        base = light_bg(lt + 5); q = clamp((lt - ts) / max(0.1, dur - ts))
        yaw = math.radians(lerp(-30, 14, smooth(q))); tgt = np.array([0, 1.5, 0]); Dc = 17.0
        cam = Cam(tgt + [math.sin(yaw) * Dc, 5.2, -math.cos(yaw) * Dc], tgt, fov=40, cy=1130)
        lay, d = layer2x(); floor_grid(d, cam, (-4, 4), (-4, 4), 1.0, (175, 175, 170, 140))
        solids = []; n = 10
        for j in range(n):
            k = ease((lt - ts - j * 0.06) / 0.35)
            if k <= 0: continue
            r_ = j // 5; c_ = j % 5
            x = -2.2 + c_ * 1.1; z = -0.8 + r_ * 1.5
            h = (0.9 + (j % 3) * 0.45) * k
            solids.append((box(x - 0.38, x + 0.38, 0, h, z - 0.38, z + 0.38), (34, 136, 78) if j % 2 == 0 else (242, 162, 36), 245))
        draw_solids(d, cam, solids)
        im = flatten(base.convert("RGB"), lay).convert("RGBA")
        val = int(round(label_target * ease((lt - ts) / 0.85)))
        extruded(im, cam, f"{prefix}{val}{suffix}", 5.0, 3.2, 0.0, size=150, depth=12)
        im = im.convert("RGB"); d2 = ImageDraw.Draw(im, "RGBA")
        head_tag(d2, seg.get("tag", ""), ease((lt - ts) / 0.4), True)
        if seg.get("chip"):
            tw_ = wt(words, seg.get("chip_word", ""), dur) - 0.1
            label_chip(d2, seg["chip"], CX, 1180, INK, ease((lt - tw_) / 0.25), 40)
        return im
    return split_ab(seg, lt, A, B)

def sc_servers3d(seg, lt, dur, words, i):
    ts = seg["_split"]
    target = int(seg.get("count_target", 102))
    suffix = seg.get("count_suffix", "M")
    def A(lt): return photo_title(seg, lt, dur, ts, yaw=(-7, 4), pitch=(2, -2), zoom=(1.0, 1.09))
    def B(lt):
        base = light_bg(lt + 5); q = clamp((lt - ts) / max(0.1, dur - ts))
        yaw = math.radians(lerp(-28, 16, smooth(q))); tgt = np.array([0, 1.6, 0]); Dc = 17.5
        cam = Cam(tgt + [math.sin(yaw) * Dc, 5.4, -math.cos(yaw) * Dc], tgt, fov=40, cy=1130)
        lay, d = layer2x(); floor_grid(d, cam, (-4, 4), (-4, 4), 1.0, (175, 175, 170, 140))
        solids = []
        n_racks = 12
        lit = int(round(n_racks * ease((lt - ts) / 0.95)))
        for j in range(n_racks):
            r_ = j // 4; c_ = j % 4
            x = -2.25 + c_ * 1.5; z = -1.5 + r_ * 1.5
            col = RED if j < lit else (55, 62, 74)
            solids.append((box(x - 0.42, x + 0.42, 0, 2.35, z - 0.36, z + 0.36), col, 245))
        draw_solids(d, cam, solids)
        im = flatten(base.convert("RGB"), lay).convert("RGBA")
        cnt = int(round(target * ease((lt - ts) / 0.9)))
        extruded(im, cam, f"{cnt}{suffix}", 5.0, 3.3, 0.0, size=148, depth=12)
        im = im.convert("RGB"); d2 = ImageDraw.Draw(im, "RGBA")
        head_tag(d2, seg.get("tag", ""), ease((lt - ts) / 0.4), True)
        if seg.get("chip"):
            tw_ = wt(words, seg.get("chip_word", ""), dur) - 0.1
            label_chip(d2, seg["chip"], CX, 1180, RED, ease((lt - tw_) / 0.25), 40)
        return im
    return split_ab(seg, lt, A, B)

def sc_dna3d(seg, lt, dur, words, i):
    """3D rotating DNA double-helix explainer over a photo plane with extruded 270 LEADS counter."""
    p = lt / dur
    base = to_frame(plane_photo(graded(seg["img"]), p, yaw=(-6, 5), pitch=(3, -1), zoom=(1.0, 1.08)), seg.get("dim", 0.46), lt).convert("RGBA")
    yaw = math.radians(lerp(-26, 26, smooth(p))); tgt = np.array([0, 0.3, 0]); Dc = 15.5
    cam = Cam(tgt + [math.sin(yaw) * Dc, 3.6, -math.cos(yaw) * Dc], tgt, fov=42, cy=930)
    lay, d = layer2x()
    solids = []
    n_pairs = 12
    vis = int(round(n_pairs * ease(lt / 0.85)))
    for j in range(vis):
        ang = j * 0.58 + p * 2.4
        y = -2.4 + j * 0.44
        r = 1.65
        x1, z1 = math.cos(ang) * r, math.sin(ang) * r
        x2, z2 = -x1, -z1
        solids.append((box(x1 - 0.26, x1 + 0.26, y - 0.16, y + 0.16, z1 - 0.26, z1 + 0.26), (36, 150, 210), 255))
        solids.append((box(x2 - 0.26, x2 + 0.26, y - 0.16, y + 0.16, z2 - 0.26, z2 + 0.26), (242, 162, 36), 255))
        # rung bridge in center
        xm, zm = (x1 + x2) * 0.25, (z1 + z2) * 0.25
        solids.append((box(min(x1, x2) * 0.45, max(x1, x2) * 0.45, y - 0.07, y + 0.07, min(z1, z2) * 0.45, max(z1, z2) * 0.45), (225, 232, 240), 220))
    draw_solids(d, cam, solids)
    im = flatten(base, lay).convert("RGBA")
    target = int(seg.get("count_target", 270))
    suffix = seg.get("count_suffix", " LEADS")
    cnt = int(round(target * ease(lt / 0.95)))
    extruded(im, cam, f"{cnt}{suffix}", 4.8, 3.0, 0.0, size=145, depth=12)
    im = im.convert("RGB"); d2 = ImageDraw.Draw(im, "RGBA")
    head_tag(d2, seg.get("tag", ""), ease(lt / 0.4), False, y=420)
    tw_ = wt(words, seg.get("chip_word", ""), dur / 2) - 0.1
    label_chip(d2, seg.get("chip", ""), CX, 1185, ACC, ease((lt - tw_) / 0.25), 40)
    return im, False

V.SCENES.update({"money3d": sc_money3d_param, "servers3d": sc_servers3d, "dna3d": sc_dna3d})

if __name__ == "__main__":
    work = Path(sys.argv[1]).resolve(); V.WORK = work; R.WORK = work; step = sys.argv[2] if len(sys.argv) > 2 else "all"
    S = json.loads((work / "script.json").read_text())
    R.CTA_TXT = S.get("cta", R.CTA_TXT)
    if step in ("compose", "all"): V3.compose(work)
    if step in ("voice", "all"): R.voice(work)
    if step in ("render", "all"):
        L.main(str(work))
        tmp = work / "final_tp.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(work / "final_video.mp4"), "-c:v", "copy",
                        "-af", "loudnorm=I=-14:TP=-2.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                        "-movflags", "+faststart", str(tmp)], check=True)
        os.replace(tmp, work / "final_video.mp4"); print("true-peak pass done")
