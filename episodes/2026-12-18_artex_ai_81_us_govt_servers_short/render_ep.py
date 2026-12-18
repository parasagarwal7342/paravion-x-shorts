"""PARAVION X v3 extension wrapper (18 Dec 2026): adds servers3d, orbit3d, and parameterized money3d."""
import sys, os, json, math, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
import soundfile as sf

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
    amt_b = float(seg.get("amount_b", 1.0))
    def A(lt): return photo_title(seg, lt, dur, ts, yaw=(8, -3), pitch=(-3, 1), zoom=(1.0, 1.1))
    def B(lt):
        base = light_bg(lt + 5); q = clamp((lt - ts) / max(0.1, dur - ts))
        yaw = math.radians(lerp(-30, 14, smooth(q))); tgt = np.array([0, 1.5, 0]); Dc = 17.0
        cam = Cam(tgt + [math.sin(yaw) * Dc, 5.2, -math.cos(yaw) * Dc], tgt, fov=40, cy=1130)
        lay, d = layer2x(); floor_grid(d, cam, (-4, 4), (-4, 4), 1.0, (175, 175, 170, 140))
        solids = []; n = int(36 * ease((lt - ts) / 0.9))
        cols = [(40, 120, 70), (52, 140, 82)]
        for j in range(n):
            gx, gz, lv = j % 3, (j // 3) % 3, j // 9
            x0 = -1.65 + gx * 1.15; z0 = -1.65 + gz * 1.15; y0 = lv * 0.55
            solids.append((box(x0, x0 + 1.0, y0, y0 + 0.48, z0, z0 + 1.0), cols[(gx + gz + lv) % 2], 255))
        draw_solids(d, cam, solids)
        im = flatten(base, lay).convert("RGBA")
        v = amt_b * ease((lt - ts) / 1.0)
        txt = f"${v:.1f}B" if amt_b >= 2.0 else "$" + f"{int(v * 1e9):,}"
        extruded(im, cam, txt, 4.6, 4.1, 0.0, size=185 if amt_b >= 2.0 else 150, depth=14)
        im = im.convert("RGB"); d2 = ImageDraw.Draw(im, "RGBA")
        head_tag(d2, seg.get("tag", ""), ease((lt - ts) / 0.4), True)
        tw_ = wt(words, seg.get("chip_word", ""), dur) - 0.1
        label_chip(d2, seg.get("chip", ""), CX, 1180, INK, ease((lt - tw_) / 0.25), 40)
        return im
    return split_ab(seg, lt, A, B)

def sc_servers3d(seg, lt, dur, words, i):
    """3D server racks rising on a perspective floor with red breach lighting + extruded counter."""
    ts = seg["_split"]
    target = int(seg.get("count_target", 81))
    def A(lt): return photo_title(seg, lt, dur, ts, yaw=(7, -3), pitch=(-3, 1), zoom=(1.0, 1.09))
    def B(lt):
        base = light_bg(lt + 4); q = clamp((lt - ts) / max(0.1, dur - ts))
        yaw = math.radians(lerp(-28, 16, smooth(q))); tgt = np.array([0, 1.6, 0]); Dc = 16.5
        cam = Cam(tgt + [math.sin(yaw) * Dc, 5.0, -math.cos(yaw) * Dc], tgt, fov=40, cy=1120)
        lay, d = layer2x(); floor_grid(d, cam, (-4.5, 4.5), (-4.5, 4.5), 1.0, (175, 175, 170, 140))
        solids = []
        k_rise = ease((lt - ts) / 0.85)
        breached_n = int(12 * ease((lt - ts - 0.15) / 1.1))
        idx = 0
        for gx in range(4):
            for gz in range(3):
                x0 = -2.35 + gx * 1.25
                z0 = -1.6 + gz * 1.25
                h = (2.1 + 0.35 * ((gx + gz) % 2)) * k_rise
                if h > 0.08:
                    col = (195, 42, 34) if idx < breached_n else (46, 52, 64)
                    solids.append((box(x0, x0 + 0.85, 0.0, h, z0, z0 + 0.85), col, 255))
                idx += 1
        draw_solids(d, cam, solids)
        im = flatten(base, lay).convert("RGBA")
        cnt = int(round(target * ease((lt - ts) / 1.05)))
        extruded(im, cam, f"{cnt} SERVERS", 4.8, 4.0, 0.0, size=140, depth=12)
        im = im.convert("RGB"); d2 = ImageDraw.Draw(im, "RGBA")
        head_tag(d2, seg.get("tag", ""), ease((lt - ts) / 0.4), True)
        tw_ = wt(words, seg.get("chip_word", ""), dur) - 0.1
        label_chip(d2, seg.get("chip", ""), CX, 1180, RED, ease((lt - tw_) / 0.25), 40)
        return im
    return split_ab(seg, lt, A, B)

def sc_orbit3d(seg, lt, dur, words, i):
    """3D satellite constellation ring orbiting over a photo plane with extruded 66 SATS counter."""
    p = lt / dur
    base = to_frame(plane_photo(graded(seg["img"]), p, yaw=(-6, 5), pitch=(3, -1), zoom=(1.0, 1.08)), seg.get("dim", 0.42), lt).convert("RGBA")
    yaw = math.radians(lerp(-24, 22, smooth(p))); tgt = np.array([0, 0.4, 0]); Dc = 15.0
    cam = Cam(tgt + [math.sin(yaw) * Dc, 4.4, -math.cos(yaw) * Dc], tgt, fov=42, cy=920)
    lay, d = layer2x()
    solids = []
    # Central 3D core globe-cube proxy + 12 orbiting 3D satellite nodes on 2 tilted rings
    solids.append((box(-0.75, 0.75, -0.75, 0.75, -0.75, 0.75), (36, 98, 168), 235))
    n_vis = int(12 * ease(lt / 0.9))
    for j in range(n_vis):
        ang = (j / 12.0) * math.tau + p * 1.4
        ring_tilt = 0.55 if j % 2 == 0 else -0.55
        r = 3.1
        sx = math.cos(ang) * r
        sz = math.sin(ang) * r
        sy = math.sin(ang) * r * ring_tilt * 0.45
        solids.append((box(sx - 0.24, sx + 0.24, sy - 0.14, sy + 0.14, sz - 0.24, sz + 0.24), (242, 162, 36), 255))
    draw_solids(d, cam, solids)
    im = flatten(base, lay).convert("RGBA")
    cnt = int(round(66 * ease(lt / 0.95)))
    extruded(im, cam, f"{cnt} SATS", 4.6, 2.9, 0.0, size=155, depth=12)
    im = im.convert("RGB"); d2 = ImageDraw.Draw(im, "RGBA")
    head_tag(d2, seg.get("tag", ""), ease(lt / 0.4), False, y=420)
    tw_ = wt(words, seg.get("chip_word", ""), dur / 2) - 0.1
    label_chip(d2, seg.get("chip", ""), CX, 1185, ACC, ease((lt - tw_) / 0.25), 40)
    return im, False

V.SCENES.update({"money3d": sc_money3d_param, "servers3d": sc_servers3d, "orbit3d": sc_orbit3d})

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
