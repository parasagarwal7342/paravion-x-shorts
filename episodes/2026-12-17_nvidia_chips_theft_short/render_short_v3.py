"""PARAVION X vertical Short v3 engine (17 Dec 2026): Google FTC/Gemini and Nvidia chip-theft Shorts.
Same channel theme and pipeline as the India-EU v2 Short: imports render_short.py (v1 wrapper: theme, captions, CTA,
source lines) and render_short_v2.py (software 3D: perspective planes, look-at camera, shaded solids), and adds
data-driven 3D scenes. Scenes are picked per segment by "fx" in script.json.

  hookpx     2.5D depth-parallax hook (sharp photo layer over a blurred far layer, camera dolly; reverse = loop end)
  money3d    photo on a 3D plane, then 3D cash-bundle stacks rising under an extruded counter
  toggle3d   3D phone slab; on-screen switch flips ON (our own UI graphic + Gemini logo, PD)
  podium3d   3D pedestal rises over a photo plane with an extruded '#1'
  search3d   3D browser card; the 'AI Overview' panel hinges away (our own graphic)
  quotestamp quote over a 3D photo plane, then a 3D stamp slab slams in
  map3d      photo on a 3D plane, then a tilted 3D map board with pins and a 3D truck / trailers
  crates3d   3D crates stack under an extruded value counter, over a photo plane
  cards3d    3D flipping fact cards
  stampchip  3D stamp slab, then a reported-claim chip

python3 render_short_v3.py <work_dir> [compose|voice|render|frames sid@t ...|all]
"""
import sys, os, json, math, subprocess
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, "/workspace/paravion-x-shorts")
import render_short as R
import render_short_v2 as V
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFilter
L = R.L
W, H, FPS = L.W, L.H, L.FPS
ACC, INK, WHITE, GREEN, RED, BGG, AMBER, BLUE = R.ACC, R.INK, R.WHITE, R.GREEN, R.RED, R.BGG, R.AMBER, V.BLUE
F, ease, norm, CX, spaced, fit_font, wrap = R.F, R.ease, R.norm, R.CX, R.spaced, R.fit_font, L.wrap
clamp, smooth, lerp, lerp3 = V.clamp, V.smooth, V.lerp, V.lerp3
Cam, box, draw_solids, floor_grid, layer2x, flatten = V.Cam, V.box, V.draw_solids, V.floor_grid, V.layer2x, V.flatten
quad, pproj, warp_onto, rotX, rotY, rotZ, plane_photo, graded, to_frame, light_bg, text_img = \
    V.quad, V.pproj, V.warp_onto, V.rotX, V.rotY, V.rotZ, V.plane_photo, V.graded, V.to_frame, V.light_bg, V.text_img
SS = V.SS; CACHE = V.CACHE
NVG = (118, 185, 0)

def wt(words, w, d): return R.word_t(words, w, d)

# ------------------------------------------------------------------ compose
def compose(work):
    img = work / "img"; S = json.loads((work / "script.json").read_text())
    for name in sorted({s["img"] for s in S["segments"] if s.get("fx") == "hookpx"}):
        src = Image.open(img / f"{name}.jpg").convert("RGB")
        bgp = src.resize((int(src.width * 1920 / src.height), 1920), Image.LANCZOS)
        x0 = (bgp.width - 1080) // 2
        bgp = bgp.crop((x0, 0, x0 + 1080, 1920)).filter(ImageFilter.GaussianBlur(40))
        Image.fromarray((np.asarray(bgp).astype(np.float32) * 0.55).astype(np.uint8)).save(img / f"{name}_far.jpg", quality=93)
        cr = S.get("hook_crop", {}).get(name, [0.0, 1.0])
        fg = src.crop((int(src.width * cr[0]), 0, int(src.width * cr[1]), src.height))
        fg = fg.resize((1080, int(fg.height * 1080 / fg.width)), Image.LANCZOS).convert("RGBA")
        a = np.full((fg.height, fg.width), 255, np.uint8); fe = min(170, fg.height // 4)
        for k in range(fe): a[fg.height - 1 - k, :] = int(255 * k / fe); a[k, :] = min(a[k, 0], int(255 * k / fe))
        a[:, :40] = (a[:, :40] * (np.arange(40) / 40)[None, :]).astype(np.uint8)
        a[:, -40:] = (a[:, -40:] * (np.arange(40)[::-1] / 40)[None, :]).astype(np.uint8)
        fg.putalpha(Image.fromarray(a)); fg.save(img / f"{name}_near.png")
        print("composed", name)

# ------------------------------------------------------------------ shared painters
def hook_text(d, seg, lt):
    txt = seg["big"]; base = seg.get("big_size", 112)
    sc = 1 + 0.10 * (1 - ease(lt / 0.22))          # slam-in, fully opaque from frame 0
    f0 = F(base); first, rest = txt.split(" ", 1)
    lines = [first] + wrap(rest, f0, R.MAXW + 40)
    f = F(int(base * sc)); lh = int(base * 1.12 * sc)
    y0 = seg.get("big_y", 1105) - (len(lines) - 1) * lh / 2
    bw = max(f.getlength(l) for l in lines)
    d.rounded_rectangle([CX - bw / 2 - 36, y0 - lh / 2 - 26, CX + bw / 2 + 36, y0 + (len(lines) - 0.5) * lh + 26], radius=18, fill=(0, 0, 0, 175))
    d.rectangle([CX - bw / 2 - 36, y0 - lh / 2 - 26, CX - bw / 2 - 24, y0 + (len(lines) - 0.5) * lh + 26], fill=ACC)
    hl = {norm(x) for x in seg.get("hl", [])}
    for i, ln in enumerate(lines):
        y = y0 + i * lh; x = CX - f.getlength(ln) / 2
        for wd in ln.split(" "):
            col = ACC if norm(wd) in hl else WHITE
            d.text((x, y), wd, font=f, fill=col + (255,), anchor="lm"); x += f.getlength(wd + " ")

def label_chip(d, txt, cx, cy, col, k=1.0, size=40, tcol=WHITE, font="head"):
    if k <= 0: return
    f = F(size, font); tw = f.getlength(txt)
    d.rounded_rectangle([cx - tw / 2 - 22, cy - size * 0.8, cx + tw / 2 + 22, cy + size * 0.8], radius=12, fill=col + (int(240 * k),))
    d.text((cx, cy), txt, font=f, fill=tcol + (int(255 * k),), anchor="mm")

def head_tag(d, txt, k, light, y=430):
    if not txt or k <= 0: return
    ft = fit_font(txt, R.MAXW, 40, "body"); tw = sum(ft.getlength(ch) for ch in txt) + 4 * (len(txt) - 1)
    if not light: d.rounded_rectangle([CX - tw / 2 - 24, y - 34, CX + tw / 2 + 24, y + 34], radius=12, fill=(10, 10, 10, int(200 * k)))
    spaced(d, (CX, y), txt, ft, ACC + (int(255 * k),), track=4)

def teaser(d, seg, lt, dur, light, y=1185):
    if not seg.get("teaser"): return
    tt = dur - 1.2
    if lt > tt:
        k = ease((lt - tt) / 0.3)
        d.text((CX, y), seg["teaser"], font=fit_font(seg["teaser"], R.MAXW, 48), fill=(INK if light else WHITE) + (int(255 * k),), anchor="mm")

def extruded(im, cam, txt, wv, yc, zc, size=200, depth=14, side=(150, 40, 14, 255), cx=0.0):
    front = text_img(txt, size, (255, 255, 255, 255)); sd = text_img(txt, size, side)
    hv = wv * front.height / front.width
    for k in range(depth, -1, -1):
        xy, _ = cam.proj(quad(wv, hv, cx=cx, cy=yc, z=zc + k * 0.035))
        warp_onto(im, front if k == 0 else sd, xy)
    return hv

def slab_stamp(base, txt, k, cy=640, col=None):
    st = V.stamp_img(txt); sw = min(R.MAXW + 60, st.width); sh = sw * st.height / st.width
    Q = quad(sw, sh); B_ = quad(sw, sh, z=34)
    def tf(P):
        P = rotZ(P, math.radians(-4 * k)); P = rotX(P, math.radians(55 * (1 - k))); P = rotY(P, math.radians(-18 * (1 - k)))
        P[:, 0] += CX - 540; P[:, 1] += 960 - cy; P[:, 2] += -1400 * (1 - k); return P
    Fq, Bq = pproj(tf(Q)), pproj(tf(B_))
    lay, d = layer2x()
    for a_, b_ in ((0, 1), (1, 2), (2, 3), (3, 0)):
        d.polygon([(x * SS, y * SS) for x, y in [Fq[a_], Fq[b_], Bq[b_], Bq[a_]]], fill=(110, 12, 12, 255))
    base.alpha_composite(lay.resize((W, H), Image.LANCZOS)); warp_onto(base, st, Fq)

def photo_bg(seg, lt, dur, p=None, dim=None, **kw):
    p = lt / dur if p is None else p
    return to_frame(plane_photo(graded(seg["img"]), p, **kw), seg.get("dim", 0.5) if dim is None else dim, lt)

def split_ab(seg, lt, A, B):
    ts = seg["_split"]
    if lt < ts: return A(lt), False
    if lt < ts + 0.25: return Image.blend(A(lt), B(lt), (lt - ts) / 0.25), True
    return B(lt), True

def photo_title(seg, lt, dur, ts, dim=0.55, **kw):
    im = photo_bg(seg, lt, max(ts, 0.1), p=clamp(lt / max(ts, 0.1)), dim=dim, **kw)
    d = ImageDraw.Draw(im, "RGBA"); R.title(d, seg, lt, False, False); return im

# ------------------------------------------------------------------ scenes
def sc_hookpx(seg, lt, dur, words, i):
    p = smooth(lt / dur)
    if seg.get("reverse"): p = 1 - p
    name = seg["img"]
    far = graded(f"{name}_far", 1080); k = ("near", name); near = CACHE.get(k)
    if near is None:
        nr = Image.open(V.WORK / "img" / f"{name}_near.png"); rgb = L.grade(nr.convert("RGB")); rgb.putalpha(nr.split()[-1])
        near = CACHE[k] = rgb
    cam = (lerp(-45, 45, p), lerp(10, -10, p)); push = lerp(0, 160, p)
    zf = 700 - push; sf_ = (zf + V.D) / V.D * 1.10
    base = V.warp_full(far, pproj(quad(1080 * sf_, 1920 * sf_, z=zf), cam)).convert("RGBA")
    zn = -push; sn = (zn + V.D) / V.D * seg.get("near_scale", 1.12)
    w, h = near.width * sn, near.height * sn
    top = seg.get("near_top", 870)
    warp_onto(base, near, pproj(quad(w, h, cy=top - h / 2, z=zn), cam))
    im = to_frame(base.convert("RGB"), seg.get("dim", 0.85), lt)
    d = ImageDraw.Draw(im, "RGBA"); hook_text(d, seg, lt)
    return im, False

def sc_money3d(seg, lt, dur, words, i):
    ts = seg["_split"]
    def A(lt): return photo_title(seg, lt, dur, ts, yaw=(8, -3), pitch=(-3, 1), zoom=(1.0, 1.1))
    def B(lt):
        base = light_bg(lt + 5); q = clamp((lt - ts) / max(0.1, dur - ts))
        yaw = math.radians(lerp(-30, 14, smooth(q))); tgt = np.array([0, 1.4, 0]); Dc = 17.0
        cam = Cam(tgt + [math.sin(yaw) * Dc, 5.0, -math.cos(yaw) * Dc], tgt, fov=40, cy=1130)
        lay, d = layer2x(); floor_grid(d, cam, (-4, 4), (-4, 4), 1.0, (175, 175, 170, 140))
        solids = []; n = int(36 * ease((lt - ts) / 0.9))
        cols = [(40, 120, 70), (52, 140, 82)]
        for j in range(n):
            gx, gz, lv = j % 3, (j // 3) % 3, j // 9
            x0 = -1.65 + gx * 1.15; z0 = -1.65 + gz * 1.15; y0 = lv * 0.55
            drop = 0.0
            solids.append((box(x0, x0 + 1.0, y0 + drop, y0 + 0.48 + drop, z0, z0 + 1.0), cols[(gx + gz + lv) % 2], 255))
        draw_solids(d, cam, solids)
        im = flatten(base, lay).convert("RGBA")
        v = 1e9 * ease((lt - ts) / 1.0); txt = "$" + f"{int(v):,}"
        extruded(im, cam, txt, 4.6, 4.0, 0.0, size=150, depth=12)
        im = im.convert("RGB"); d2 = ImageDraw.Draw(im, "RGBA")
        head_tag(d2, seg.get("tag", ""), ease((lt - ts) / 0.4), True)
        tw_ = wt(words, seg.get("chip_word", ""), dur) - 0.1
        label_chip(d2, seg.get("chip", ""), CX, 1180, INK, ease((lt - tw_) / 0.25), 40)
        return im
    return split_ab(seg, lt, A, B)

def phone_tex(k):
    key = ("phone", round(k, 2))
    if key in CACHE: return CACHE[key]
    im = Image.new("RGBA", (600, 1100), (250, 250, 252, 255)); d = ImageDraw.Draw(im)
    lg = Image.open(V.WORK / "img" / "gemini.jpg").convert("RGB"); lg.thumbnail((460, 200)); im.paste(lg, (300 - lg.width // 2, 120))
    d.text((300, 380), "KIDS' ACCOUNT", font=F(46), fill=INK, anchor="mm")
    d.rectangle([60, 430, 540, 434], fill=(220, 220, 220))
    d.text((70, 560), "AI chatbot", font=F(44, "body"), fill=INK, anchor="lm")
    on = lerp3((190, 190, 195), (40, 170, 90), smooth(k))
    d.rounded_rectangle([370, 515, 530, 605], radius=45, fill=tuple(int(c) for c in on))
    kx = lerp(415, 485, smooth(k)); d.ellipse([kx - 38, 522, kx + 38, 598], fill=WHITE, outline=(200, 200, 200), width=2)
    d.text((300, 700), "DEFAULT", font=F(40, "body"), fill=(120, 120, 120), anchor="mm")
    d.text((300, 790), "ON" if k > 0.5 else "OFF", font=F(120), fill=(ACC if k > 0.5 else (150, 150, 150)), anchor="mm")
    d.text((300, 930), "PARENT CONSENT: NONE" if k > 0.5 else "", font=F(34, "body"), fill=RED, anchor="mm")
    CACHE[key] = im; return im

def sc_toggle3d(seg, lt, dur, words, i):
    base = light_bg(lt + 2).convert("RGBA"); p = lt / dur
    yaw = math.radians(lerp(-26, 14, smooth(p))); tgt = np.array([0, 0.0, 0]); Dc = 13.0
    cam = Cam(tgt + [math.sin(yaw) * Dc, 1.6, -math.cos(yaw) * Dc], tgt, fov=44, cy=880)
    lay, d = layer2x()
    pw, ph = 3.0, 5.5
    sh = np.array([[-1.9, -3.0, -0.6], [1.9, -3.0, -0.6], [1.9, -3.0, 1.0], [-1.9, -3.0, 1.0]])
    xy, _ = cam.proj(sh); d.polygon([(x * SS, y * SS) for x, y in xy], fill=(0, 0, 0, 30))
    draw_solids(d, cam, [(box(-pw / 2 - 0.12, pw / 2 + 0.12, -ph / 2 - 0.12, ph / 2 + 0.12, 0.0, 0.3), (32, 34, 40), 255)])
    base.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    t_on = wt(words, seg.get("on_word", "on"), dur / 2) - 0.05
    k = clamp((lt - t_on) / 0.3)
    xy, _ = cam.proj(np.array([[-pw / 2, ph / 2, -0.01], [pw / 2, ph / 2, -0.01], [pw / 2, -ph / 2, -0.01], [-pw / 2, -ph / 2, -0.01]]))
    warp_onto(base, phone_tex(k), xy)
    im = base.convert("RGB"); d2 = ImageDraw.Draw(im, "RGBA")
    head_tag(d2, seg.get("tag", ""), ease(lt / 0.4), True)
    tu = wt(words, seg.get("chip_word", ""), dur) - 0.1
    xy, _ = cam.proj(np.array([[pw / 2 + 0.2, ph / 2 - 1.9, -0.1]]))
    kk = ease((lt - tu) / 0.25)
    if kk > 0: R.chip(d2, seg["chip"], float(xy[0][1]), RED, kk, 46, cx=min(float(xy[0][0]) + 40, 800))
    return im, True

def sc_podium3d(seg, lt, dur, words, i):
    p = lt / dur
    base = photo_bg(seg, lt, dur, yaw=(4, -4), pitch=(0, 0), zoom=(1.05, 1.12), dim=0.38).convert("RGBA")
    yaw = math.radians(lerp(-24, 18, smooth(p))); tgt = np.array([0, 1.6, 0]); Dc = 12.5
    cam = Cam(tgt + [math.sin(yaw) * Dc, 3.4, -math.cos(yaw) * Dc], tgt, fov=46, cy=1120)
    lay, d = layer2x()
    fl = np.array([[-6, 0, -6], [6, 0, -6], [6, 0, 6], [-6, 0, 6]], float)
    xy, _ = cam.proj(fl); d.polygon([(x * SS, y * SS) for x, y in xy], fill=(14, 16, 22, 220))
    floor_grid(d, cam, (-5, 5), (-5, 5), 1.0, (255, 255, 255, 30))
    g = ease((lt - 0.15) / 0.8); hh = max(0.05, 2.2 * g)
    draw_solids(d, cam, [(box(-1.3, 1.3, 0, 0.35, -1.3, 1.3), (60, 62, 70), 255), (box(-0.95, 0.95, 0.35, 0.35 + hh, -0.95, 0.95), ACC, 255)])
    im = flatten(base.convert("RGB"), lay).convert("RGBA")
    if g > 0.6:
        extruded(im, cam, "#1", 1.7, 0.35 + hh + 0.9, 0.0, size=200, depth=10)
    xy, _ = cam.proj(np.array([[0, 0.35 + hh * 0.5, -0.96]]))
    im = im.convert("RGB"); d2 = ImageDraw.Draw(im, "RGBA")
    if g > 0.3: d2.text((float(xy[0][0]), float(xy[0][1])), "$1B", font=F(96), fill=(255, 255, 255, int(255 * clamp((g - 0.3) / 0.3))), anchor="mm")
    head_tag(d2, seg.get("tag", ""), ease(lt / 0.4), False)
    tw_ = wt(words, seg.get("chip_word", ""), 1.0) - 0.1
    k2 = ease((lt - tw_) / 0.3)
    if k2 > 0 and seg.get("chip"):
        spaced(d2, (CX, 1185), seg["chip"], fit_font(seg["chip"], R.MAXW, 44), (255, 255, 255, int(255 * k2)), track=3)
    return im, False

def browser_tex():
    if "browser" in CACHE: return CACHE["browser"]
    im = Image.new("RGBA", (800, 1000), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 799, 999], radius=30, fill=WHITE, outline=(205, 205, 200), width=3)
    d.rounded_rectangle([0, 0, 799, 70], radius=30, fill=(232, 232, 228)); d.rectangle([0, 40, 799, 70], fill=(232, 232, 228))
    for j, c in enumerate([(230, 90, 80), (240, 190, 60), (90, 190, 100)]): d.ellipse([30 + j * 36, 24, 52 + j * 36, 46], fill=c)
    d.rounded_rectangle([50, 110, 750, 200], radius=45, outline=(190, 190, 190), width=4, fill=WHITE)
    d.text((100, 155), "photosynthesis homework", font=F(40, "body"), fill=(90, 90, 90), anchor="lm")
    for j in range(5):
        y = 560 + j * 85
        d.rounded_rectangle([60, y, 60 + [520, 600, 460, 560, 500][j], y + 22], radius=10, fill=(26, 90, 200) if j % 2 == 0 else (170, 170, 170))
        d.rounded_rectangle([60, y + 36, 60 + [640, 560, 620, 590, 600][j], y + 50], radius=7, fill=(210, 210, 210))
    CACHE["browser"] = im; return im

def ai_panel_tex():
    if "aipanel" in CACHE: return CACHE["aipanel"]
    im = Image.new("RGBA", (700, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 699, 299], radius=24, fill=(236, 230, 252), outline=(150, 120, 230), width=4)
    d.text((40, 55), "AI OVERVIEW", font=F(48), fill=(110, 70, 200), anchor="lm")
    for j in range(4): d.rounded_rectangle([40, 110 + j * 42, 40 + [600, 560, 610, 420][j], 130 + j * 42], radius=9, fill=(190, 175, 235))
    CACHE["aipanel"] = im; return im

def sc_search3d(seg, lt, dur, words, i):
    base = light_bg(lt + 9).convert("RGBA"); p = lt / dur
    yaw = math.radians(lerp(-16, 12, smooth(p))); pitch = math.radians(lerp(-14, -6, smooth(p))); cyw = 960 - 1000
    def tf(P):
        P = np.array(P, float); P[:, 1] -= cyw; P = rotX(P, pitch); P = rotY(P, yaw); P[:, 0] += CX - 540; P[:, 1] += cyw; P[:, 2] += 150; return P
    bw, bh = 760, 950
    lay, d = layer2x()
    Fq, Bq = pproj(tf(quad(bw, bh, cy=cyw, z=0))), pproj(tf(quad(bw, bh, cy=cyw, z=40)))
    for a_, b_ in ((0, 1), (1, 2), (2, 3), (3, 0)):
        d.polygon([(x * SS, y * SS) for x, y in [Fq[a_], Fq[b_], Bq[b_], Bq[a_]]], fill=(170, 170, 165, 255))
    base.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    warp_onto(base, browser_tex(), Fq)
    tc = wt(words, seg.get("cut_word", "without"), dur / 2) - 0.05
    th = math.radians(100 * smooth((lt - tc) / 0.55)); al = 1 - clamp((math.degrees(th) - 60) / 40)
    if al > 0:
        top = cyw + bh / 2 - 250; pwid, phh = 665, 285
        Q = np.array([[-pwid / 2, top, -2], [pwid / 2, top, -2], [pwid / 2, top - phh * math.cos(th), -2 - phh * math.sin(th)], [-pwid / 2, top - phh * math.cos(th), -2 - phh * math.sin(th)]], float)
        pg = ai_panel_tex()
        if al < 1: pg = pg.copy(); pg.putalpha(pg.split()[-1].point(lambda v: int(v * al)))
        warp_onto(base, pg, pproj(tf(Q)))
    im = base.convert("RGB"); d2 = ImageDraw.Draw(im, "RGBA")
    head_tag(d2, seg.get("tag", ""), ease(lt / 0.4), True)
    if lt > tc + 0.4:
        k = ease((lt - tc - 0.4) / 0.25); R.chip(d2, seg["chip"], 1185, ACC, k, 42)
    teaser(d2, seg, lt, dur, True, y=520)
    return im, True

def sc_quotestamp(seg, lt, dur, words, i):
    p = lt / dur
    t_st = wt(words, seg.get("stamp_word", ""), dur - 0.6) + seg.get("stamp_off", 0.15)
    k = ease(clamp((lt - t_st) / 0.28))
    shk = 9 * math.exp(-(lt - t_st - 0.28) * 14) * math.sin(lt * 90) if lt > t_st + 0.28 else 0
    base = to_frame(plane_photo(graded(seg["img"]), p, yaw=(-7, 4), pitch=(3, -1), zoom=(1.0, 1.07), cam=(shk, shk * 0.6)), seg.get("dim", 0.45), lt).convert("RGBA")
    if lt > t_st: slab_stamp(base, seg["stamp"], k, cy=seg.get("stamp_y", 560))
    im = base.convert("RGB"); d = ImageDraw.Draw(im, "RGBA"); R.quote(d, seg, lt)
    return im, False

PLACES = {"LA": (0.0, 0.0), "ONTARIO": (5.4, 0.1), "PALMDALE": (1.1, 5.9), "FONTANA": (7.5, 0.4)}
def truck_solids(x, z, col=(200, 200, 205), cab=True):
    s = [(box(x - 1.3, x + 1.1, 0.05, 0.85, z - 0.34, z + 0.34), col, 255)]
    if cab: s.append((box(x + 1.18, x + 1.72, 0.05, 0.7, z - 0.31, z + 0.31), (35, 38, 48), 255))
    return s

def sc_map3d(seg, lt, dur, words, i):
    ts = seg["_split"]
    def A(lt): return photo_title(seg, lt, dur, ts, yaw=(6, -4), pitch=(-2, 2), zoom=(1.0, 1.1))
    def B(lt):
        base = light_bg(lt + 4).convert("RGBA"); q = clamp((lt - ts) / max(0.1, dur - ts))
        two = seg.get("pins", 1) > 1
        tgt = np.array([3.6, 0, 2.9]) if two else np.array([3.4, 0, 0.6])
        yaw = math.radians(lerp(-14, 8, smooth(q))); Dc = 15.5 if two else 12.0
        cam = Cam(tgt + [math.sin(yaw) * Dc, 15.0 if two else 11.0, -math.cos(yaw) * Dc], tgt, fov=44, cy=930)
        lay, d = layer2x()
        board = np.array([[-2.5, 0, -2.5], [9.5, 0, -2.5], [9.5, 0, 8.5], [-2.5, 0, 8.5]], float)
        xy, _ = cam.proj(board); d.polygon([(x * SS, y * SS) for x, y in xy], fill=(222, 226, 218, 255), outline=(150, 150, 140, 255), width=3)
        floor_grid(d, cam, (-2.5, 9.5), (-2.5, 8.5), 1.0, (150, 155, 145, 70), y=0.005)
        for a_, b_ in (("LA", "ONTARIO"), ("ONTARIO", "FONTANA"), ("LA", "PALMDALE")):
            (ax, az), (bx, bz) = PLACES[a_], PLACES[b_]
            (pa, pb), _ = cam.proj(np.array([[ax, 0.01, az], [bx, 0.01, bz]]))
            d.line([(pa[0] * SS, pa[1] * SS), (pb[0] * SS, pb[1] * SS)], fill=(250, 200, 90, 255), width=9 * SS)
        solids = []
        ox, oz = PLACES["ONTARIO"]
        if seg.get("pins", 1) == 1:
            m = smooth((lt - ts) / 1.3); tx = lerp(9.0, ox + 0.3, m)
            solids += truck_solids(tx, oz - 0.45)
            if m > 0.2: solids.append((box(tx + 1.6 + 2.0 * (1 - m), tx + 2.3 + 2.0 * (1 - m), 0.05, 0.35, oz - 0.62, oz - 0.28), (25, 25, 30), 255))
        else:
            solids += truck_solids(ox + 0.3, oz - 0.45)
            px_, pz_ = PLACES["PALMDALE"]; m = ease((lt - wt(words, seg.get("drop_word", "Palmdale."), ts + 0.6) + 0.35) / 0.4)
            if m > 0: solids += truck_solids(px_ + 0.4, pz_ - 0.5, col=(225, 190, 160), cab=False) if m >= 1 else [(box(px_ - 0.45, px_ + 1.15, 0.05 + 3 * (1 - m), 0.55 + 3 * (1 - m), pz_ - 0.72, pz_ - 0.28), (225, 190, 160), 255)]
        draw_solids(d, cam, solids)
        im = flatten(base.convert("RGB"), lay).convert("RGB"); d2 = ImageDraw.Draw(im, "RGBA")
        pins = [("LOS ANGELES", "LA", (120, 120, 120), 0.0), ("ONTARIO" + (" · DEC 9" if seg.get("pins", 1) == 1 else ""), "ONTARIO", ACC, 0.3)]
        if seg.get("pins", 1) > 1: pins.append(("PALMDALE · TRAILER 2", "PALMDALE", ACC, wt(words, seg.get("drop_word", "Palmdale."), ts + 0.6) - ts - 0.2))
        for lab, key, col, dl in pins:
            k = ease((lt - ts - dl) / 0.3)
            if k <= 0: continue
            x, z = PLACES[key]; (pb, pt), _ = cam.proj(np.array([[x, 0, z], [x, 1.4 * k, z]]))
            d2.line([tuple(pb), tuple(pt)], fill=col + (255,), width=6); d2.ellipse([pb[0] - 10, pb[1] - 6, pb[0] + 10, pb[1] + 6], fill=col + (255,))
            label_chip(d2, lab, min(max(float(pt[0]), 200), 760), float(pt[1]) - 34, col, k, 38)
        if seg.get("pins", 1) == 1 and lt > ts + 1.2:
            xy, _ = cam.proj(np.array([[ox + 1.0, 0.9, oz - 0.45]])); blink = int(lt * 6) % 2
            d2.ellipse([xy[0][0] - 16, xy[0][1] - 16, xy[0][0] + 16, xy[0][1] + 16], fill=(RED if blink else (40, 90, 230)) + (255,))
        head_tag(d2, seg.get("tag", ""), ease((lt - ts) / 0.4), True)
        if seg.get("chip"):
            tw_ = wt(words, seg.get("chip_word", ""), dur) - 0.1; R.chip(d2, seg["chip"], 1185, INK, ease((lt - tw_) / 0.25), 40)
        return im
    return split_ab(seg, lt, A, B)

def sc_crates3d(seg, lt, dur, words, i):
    p = lt / dur
    base = photo_bg(seg, lt, dur, yaw=(4, -4), pitch=(0, 0), zoom=(1.05, 1.12), dim=0.36).convert("RGBA")
    cam = Cam(lerp3((5.0, 7.5, -14.0), (-4.0, 6.8, -13.0), smooth(p)), (0, 2.2, 2), fov=46, cy=1040)
    lay, d = layer2x()
    fl = np.array([[-10, 0, -6], [10, 0, -6], [10, 0, 14], [-10, 0, 14]], float)
    xy, _ = cam.proj(fl); d.polygon([(x * SS, y * SS) for x, y in xy], fill=(14, 16, 22, 225))
    floor_grid(d, cam, (-9, 9), (-6, 13), 1.5, (255, 255, 255, 30))
    solids = []; n = 18
    for j in range(n):
        tj = 0.1 + j * 0.07; k = ease(clamp((lt - tj) / 0.25))
        if k <= 0: continue
        gx, gz, lv = j % 3, (j // 3) % 2, j // 6
        x0 = -2.4 + gx * 1.65; z0 = 1.0 + gz * 1.65; y0 = lv * 1.25 + 3.0 * (1 - k)
        col = NVG if (gx + gz + lv) % 2 == 0 else (60, 64, 72)
        solids.append((box(x0, x0 + 1.5, y0, y0 + 1.15, z0, z0 + 1.5), col, 255))
    draw_solids(d, cam, solids)
    im = flatten(base.convert("RGB"), lay).convert("RGBA")
    v = 200 * ease(lt / 1.1); txt = "$" + f"{v:.0f}M+"
    extruded(im, cam, txt, 4.6, 5.3, 2.0, size=200, depth=14, side=(40, 70, 0, 255))
    im = im.convert("RGB"); d2 = ImageDraw.Draw(im, "RGBA")
    head_tag(d2, seg.get("tag", ""), ease(lt / 0.4), False)
    tw_ = wt(words, seg.get("chip_word", ""), 1.4) - 0.1
    label_chip(d2, seg.get("chip", ""), CX, 1185, ACC, ease((lt - tw_) / 0.25), 40)
    return im, False

def fact_card(a, b, hi):
    k = ("fcard", a, b, hi)
    if k not in CACHE:
        im = Image.new("RGBA", (780, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, 779, 169], radius=16, fill=ACC if hi else WHITE, outline=(200, 200, 196), width=2)
        if not hi: d.rectangle([0, 0, 14, 169], fill=ACC)
        d.text((44, 85), a, font=F(44, "body"), fill=WHITE if hi else (90, 90, 90), anchor="lm")
        d.text((745, 85), b, font=fit_font(b, 470, 72), fill=WHITE if hi else INK, anchor="rm")
        CACHE[k] = im
    return CACHE[k]

def sc_cards3d(seg, lt, dur, words, i):
    p = lt / dur; im = light_bg(lt + 1).convert("RGBA")
    yaw = math.radians(lerp(18, 4, smooth(p))); n = len(seg["cards"])
    for j, (a, b, w_) in enumerate(seg["cards"]):
        tj = wt(words, w_, 0.1 + j * 0.8) - 0.15; k = clamp((lt - tj) / 0.42)
        if k <= 0: continue
        ang = math.radians(92 * (1 - ease(k)) - 8 * math.sin(math.pi * k))
        Q = rotX(quad(780, 170), ang); Q[:, 1] += 960 - (690 + j * 215); Q[:, 0] += CX - 540
        Q = rotY(Q - [CX - 540, 0, 0], yaw) + [CX - 540, 0, 0]
        warp_onto(im, fact_card(a, b, j == n - 1), pproj(Q))
    lay, d = layer2x(); im = im.convert("RGB"); d2 = ImageDraw.Draw(im, "RGBA")
    head_tag(d2, seg.get("tag", ""), ease(lt / 0.4), True)
    tl = wt(words, seg.get("chip_word", ""), dur - 0.8) + 0.1
    k2 = ease((lt - tl) / 0.25)
    if k2 > 0: R.chip(d2, seg["chip"], 1140, INK, k2, 44)
    teaser(d2, seg, lt, dur, True, y=1220) if lt > tl + 0.6 else None
    return im, True

def sc_stampchip(seg, lt, dur, words, i):
    p = lt / dur; t_st = 0.05
    shk = 9 * math.exp(-(lt - 0.33) * 14) * math.sin(lt * 90) if lt > 0.33 else 0
    base = to_frame(plane_photo(graded(seg["img"]), p, yaw=(-5, 4), pitch=(4, 1), zoom=(1.0, 1.06), cam=(shk, shk * 0.6)), seg.get("dim", 0.42), lt).convert("RGBA")
    slab_stamp(base, seg["stamp"], ease(clamp((lt - t_st) / 0.28)), cy=600)
    im = base.convert("RGB"); d = ImageDraw.Draw(im, "RGBA")
    head_tag(d, seg.get("tag", ""), ease(lt / 0.4), False, y=430)
    tf_ = wt(words, seg.get("chip_word", "FBI"), dur / 2) - 0.1; k = ease((lt - tf_) / 0.3)
    if k > 0:
        R.chip(d, seg["chip"], 860, ACC, k, 44)
        spaced(d, (CX, 960), seg.get("chip_sub", ""), F(34, "body"), (255, 255, 255, int(235 * k)), track=4)
    return im, False

V.SCENES.update({"hookpx": sc_hookpx, "money3d": sc_money3d, "toggle3d": sc_toggle3d, "podium3d": sc_podium3d,
                 "search3d": sc_search3d, "quotestamp": sc_quotestamp, "map3d": sc_map3d, "crates3d": sc_crates3d,
                 "cards3d": sc_cards3d, "stampchip": sc_stampchip})

# ------------------------------------------------------------------ SFX on 3D reveals
def music_and_sfx(total, marks):
    WORK = V.WORK
    S = json.loads((WORK / "script.json").read_text()); wa = json.loads((WORK / "words.json").read_text())
    t = 0.0; extra = []
    for s in S["segments"]:
        info = sf.info(str(WORK / "vo" / f"{s['id']}.wav")); dur = info.frames / info.samplerate + L.PAD_AFTER
        ws = [tuple(x) for x in wa[s["id"]]["w"]]; w_ = lambda w, d: R.word_t(ws, w, d)
        if s.get("split_word"): extra.append(("whoosh", t + w_(s["split_word"], dur / 2) - s.get("split_lead", 0.3) - 0.15))
        fx = s.get("fx")
        if fx == "money3d": extra.append(("stamp", t + w_(s.get("chip_word", ""), dur - 0.5) - 0.1))
        if fx == "toggle3d": extra += [("stamp", t + w_(s.get("on_word", "on"), dur / 2)), ("stamp", t + w_(s.get("chip_word", ""), dur - 0.5) - 0.1)]
        if fx == "podium3d": extra += [("whoosh", t + 0.1), ("stamp", t + 0.85)]
        if fx == "search3d": extra.append(("whoosh", t + w_(s.get("cut_word", "without"), dur / 2) - 0.1))
        if fx == "quotestamp": extra.append(("stamp", t + w_(s.get("stamp_word", ""), dur - 0.6) + s.get("stamp_off", 0.15) + 0.28))
        if fx == "map3d" and s.get("pins", 1) > 1: extra.append(("stamp", t + w_(s.get("drop_word", "Palmdale."), dur - 0.6) + 0.05))
        if fx == "crates3d": extra += [("whoosh", t + 0.1), ("stamp", t + 1.1)]
        if fx == "cards3d": extra += [("stamp", t + w_(c[2], 0.5) + 0.25) for c in s["cards"]]
        if fx == "stampchip": extra += [("stamp", t + 0.33), ("stamp", t + w_(s.get("chip_word", "FBI"), dur / 2) - 0.1)]
        t += dur
    mus, sfx = R._ms(total, list(marks) + extra)
    return mus * R.MUSIC_GAIN, sfx
L.music_and_sfx = music_and_sfx


def align_only(work):
    from faster_whisper import WhisperModel
    model = WhisperModel("small.en", compute_type="int8")
    S = json.loads((work / "script.json").read_text()); cache = work / "words.json"
    wa = json.loads(cache.read_text()) if cache.exists() else {}
    for s in S["segments"]:
        wav = work / "vo" / f"{s['id']}.wav"; key = s["text"] + "|" + str(os.path.getmtime(wav))
        if wa.get(s["id"], {}).get("key") != key: wa[s["id"]] = {"key": key, "w": L.align(s["text"], wav, model)}
        wa[s["id"]]["lead"] = 0.0
    cache.write_text(json.dumps(wa)); print("aligned")

def test_frames(work, spec):
    S = json.loads((work / "script.json").read_text()); wa = json.loads((work / "words.json").read_text())
    starts, t, durs = {}, 0.0, {}
    for s in S["segments"]:
        info = sf.info(str(work / "vo" / f"{s['id']}.wav")); dur = info.frames / info.samplerate + L.PAD_AFTER
        starts[s["id"]] = t; durs[s["id"]] = dur; t += dur
    L.TOTAL = t
    for sid, lt in spec:
        i, s = next((k, x) for k, x in enumerate(S["segments"]) if x["id"] == sid)
        words = [tuple(x) for x in wa[sid]["w"]]
        V.prep(s, words, durs[sid])
        V.frame(s, lt, starts[sid] + lt, durs[sid], words, i).save(work / f"tf_{sid}_{lt}.png")
    print("total", round(t, 2))

if __name__ == "__main__":
    work = Path(sys.argv[1]).resolve(); V.WORK = work; R.WORK = work; step = sys.argv[2] if len(sys.argv) > 2 else "all"
    S = json.loads((work / "script.json").read_text())
    R.CTA_TXT = S.get("cta", R.CTA_TXT)
    if step in ("compose", "all"): compose(work)
    if step in ("voice", "all"): R.voice(work)
    if step in ("align",): align_only(work)
    if step == "frames":
        test_frames(work, [(a.split("@")[0], float(a.split("@")[1])) for a in sys.argv[3:]])
    if step in ("render", "all"):
        L.main(str(work))
        tmp = work / "final_tp.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(work / "final_video.mp4"), "-c:v", "copy",
                        "-af", "loudnorm=I=-14:TP=-2.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                        "-movflags", "+faststart", str(tmp)], check=True)
        os.replace(tmp, work / "final_video.mp4"); print("true-peak pass done")
