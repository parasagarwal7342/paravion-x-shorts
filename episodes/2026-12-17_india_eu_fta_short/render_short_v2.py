"""PARAVION X vertical Short v2: India-EU FTA (17 Dec 2026), with genuine 3D explainer motion.
Builds on the v1 episode wrapper (render_short.py: channel theme, hook text, 3-5-word captions, CTA, source lines),
which itself wraps the channel renderer longform.py with the longform_vertical settings.

New in v2 (software 3D in numpy/PIL: real perspective projection, painter-sorted shaded faces, perspective warps):
  hook/end   2.5D depth parallax: sharp leaders layer over a blurred far layer, camera dolly; end reverses to loop
  s02        Berlaymont photo on a tilting 3D plane, then a rotating NASA Blue Marble globe turning from India to
             Europe with a glowing India-Brussels trade arc and a container ship travelling along it
  s03        quote over a 3D-tilting portrait plane
  s04        3D port scene: extruded '90.7%' counter, a gate that swings open, containers flowing through
  s05        3D extruded bar (EU car duty) shrinking 110% to 10% with a ghost of the old height, camera orbit
  s06        3D flipping, stacked deal cards (Canada Dec 12, US Dec 14, EU Dec 16)
  s07        3D stamp slab slams onto the European Parliament photo, then a 3D desk calendar flips to MID-2027 (EXPECTED)

python3 render_short_v2.py <work_dir> [compose|render|frames|all]
"""
import sys, os, json, math, subprocess
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, "/workspace/paravion-x-shorts")
import render_short as R          # v1 wrapper: theme constants, hook_text, title, quote, caption, cta, src_line
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFilter
L = R.L
W, H, FPS = L.W, L.H, L.FPS
ACC, INK, WHITE, GREEN, RED, BGG, AMBER = R.ACC, R.INK, R.WHITE, R.GREEN, R.RED, R.BGG, R.AMBER
BLUE = (30, 90, 170)
F, ease, norm, CX, spaced, fit_font = R.F, R.ease, R.norm, R.CX, R.spaced, R.fit_font
SS = 2
WORK = None
CACHE = {}

def clamp(x, a=0., b=1.): return max(a, min(b, x))
def smooth(x): x = clamp(x); return x * x * (3 - 2 * x)
def lerp(a, b, k): return a + (b - a) * k
def lerp3(a, b, k): return tuple(lerp(x, y, k) for x, y in zip(a, b))

# ------------------------------------------------------------------ images
def graded(name, maxw=1700):
    k = ("g", name, maxw)
    if k not in CACHE:
        im = Image.open(WORK / "img" / f"{name}.jpg").convert("RGB")
        if im.width > maxw: im = im.resize((maxw, int(im.height * maxw / im.width)), Image.LANCZOS)
        CACHE[k] = L.grade(im)
    return CACHE[k]

def to_frame(img_rgb, dim, t, vig=True):
    a = np.asarray(img_rgb).astype(np.float32)
    a = a * (L.vignette() if vig else 1.0) * dim
    return L.finish(a, t)

# ------------------------------------------------------------------ perspective helpers
def coeffs(dst, src):
    A, B = [], []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); B.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B.append(v)
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()

def warp_onto(canvas, src, dst, resample=Image.BICUBIC):
    dst = np.asarray(dst, float)
    x0 = int(max(0, math.floor(dst[:, 0].min()))); y0 = int(max(0, math.floor(dst[:, 1].min())))
    x1 = int(min(canvas.width, math.ceil(dst[:, 0].max()))); y1 = int(min(canvas.height, math.ceil(dst[:, 1].max())))
    if x1 - x0 < 2 or y1 - y0 < 2: return
    sw, sh = src.size
    c = coeffs(dst - [x0, y0], [(0, 0), (sw, 0), (sw, sh), (0, sh)])
    canvas.alpha_composite(src.transform((x1 - x0, y1 - y0), Image.PERSPECTIVE, c, resample), (x0, y0))

def warp_full(src, dst):
    sw, sh = src.size
    return src.transform((W, H), Image.PERSPECTIVE, coeffs(dst, [(0, 0), (sw, 0), (sw, sh), (0, sh)]), Image.BICUBIC)

# pixel-unit world (origin = screen centre, y up, z away from viewer), camera at z = -D
D = 2200.0
def rotX(P, a):
    c, s = math.cos(a), math.sin(a); P = np.array(P, float); y, z = P[..., 1].copy(), P[..., 2].copy()
    P[..., 1] = y * c - z * s; P[..., 2] = y * s + z * c; return P
def rotY(P, a):
    c, s = math.cos(a), math.sin(a); P = np.array(P, float); x, z = P[..., 0].copy(), P[..., 2].copy()
    P[..., 0] = x * c + z * s; P[..., 2] = -x * s + z * c; return P
def rotZ(P, a):
    c, s = math.cos(a), math.sin(a); P = np.array(P, float); x, y = P[..., 0].copy(), P[..., 1].copy()
    P[..., 0] = x * c - y * s; P[..., 1] = x * s + y * c; return P
def pproj(P, cam=(0., 0.)):
    P = np.asarray(P, float); s = D / (P[..., 2] + D)
    return np.stack([W / 2 + (P[..., 0] - cam[0]) * s, H / 2 - (P[..., 1] - cam[1]) * s], -1)
def quad(w, h, cx=0., cy=0., z=0.):
    return np.array([[cx - w / 2, cy + h / 2, z], [cx + w / 2, cy + h / 2, z], [cx + w / 2, cy - h / 2, z], [cx - w / 2, cy - h / 2, z]])

def plane_photo(img, p, yaw=(6, -5), pitch=(2, -2), zoom=(1.0, 1.08), cover=1.32, cam=(0., 0.), zoff=0.):
    """Photo on a 3D plane: the camera pushes in while the plane turns (real perspective)."""
    s = max(W * cover / img.width, H * cover / img.height)
    z = D / lerp(zoom[0], zoom[1], p) - D + zoff
    Q = quad(img.width * s, img.height * s)
    Q = rotX(rotY(Q, math.radians(lerp(*yaw, p))), math.radians(lerp(*pitch, p)))
    Q[:, 2] += z
    return warp_full(img, pproj(Q, cam))

# ------------------------------------------------------------------ tiny 3D engine (look-at camera, shaded faces)
class Cam:
    def __init__(s, pos, tgt, fov=45, cy=H / 2, cx=W / 2):
        s.p = np.array(pos, float); fw = np.array(tgt, float) - s.p; s.fw = fw / np.linalg.norm(fw)
        r = np.cross([0, 1, 0], s.fw); s.r = r / np.linalg.norm(r); s.u = np.cross(s.fw, s.r)
        s.f = (H / 2) / math.tan(math.radians(fov) / 2); s.cx, s.cy = cx, cy
    def proj(s, P):
        d = np.asarray(P, float) - s.p
        x, y, z = d @ s.r, d @ s.u, d @ s.fw
        z = np.maximum(z, 1e-3)
        return np.stack([s.cx + s.f * x / z, s.cy - s.f * y / z], -1), z

FACES = [[0, 4, 6, 2], [1, 3, 7, 5], [0, 1, 5, 4], [2, 6, 7, 3], [0, 2, 3, 1], [4, 5, 7, 6]]
def box(x0, x1, y0, y1, z0, z1):
    return np.array([[(x0, x1)[i & 1], (y0, y1)[(i >> 1) & 1], (z0, z1)[(i >> 2) & 1]] for i in range(8)], float)
LIGHT = np.array([-0.5, 0.9, -0.65]); LIGHT /= np.linalg.norm(LIGHT)

def draw_solids(d, cam, solids, ss=SS):
    """solids: list of (corners(8,3), rgb, alpha). Back-face cull, painter-sort, flat shade."""
    faces = []
    for C, col, al in solids:
        cen = C.mean(0)
        for f in FACES:
            P = C[f]; fc = P.mean(0)
            n = np.cross(P[1] - P[0], P[3] - P[0]); nn = np.linalg.norm(n)
            if nn < 1e-9: continue
            n /= nn
            if np.dot(n, fc - cen) < 0: n = -n
            if np.dot(n, cam.p - fc) <= 0: continue
            sh = 0.52 + 0.48 * max(0., float(np.dot(n, LIGHT)))
            faces.append((float(np.linalg.norm(cam.p - fc)), P, tuple(int(min(255, c * sh)) for c in col), al))
    faces.sort(key=lambda x: -x[0])
    for _, P, c, al in faces:
        xy, z = cam.proj(P)
        pts = [(float(x) * ss, float(y) * ss) for x, y in xy]
        d.polygon(pts, fill=c + (al,), outline=tuple(int(v * 0.62) for v in c) + (min(255, al + 20),), width=2)

def floor_grid(d, cam, xr, zr, step, col, ss=SS, y=0.):
    for x in np.arange(xr[0], xr[1] + 1e-6, step):
        (a, b), _ = cam.proj(np.array([[x, y, zr[0]], [x, y, zr[1]]]))
        d.line([(a[0] * ss, a[1] * ss), (b[0] * ss, b[1] * ss)], fill=col, width=2)
    for z in np.arange(zr[0], zr[1] + 1e-6, step):
        (a, b), _ = cam.proj(np.array([[xr[0], y, z], [xr[1], y, z]]))
        d.line([(a[0] * ss, a[1] * ss), (b[0] * ss, b[1] * ss)], fill=col, width=2)

def layer2x(): 
    lay = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0)); return lay, ImageDraw.Draw(lay, "RGBA")
def flatten(base_rgb, lay):
    im = base_rgb.convert("RGBA"); im.alpha_composite(lay.resize((W, H), Image.LANCZOS)); return im

def text_img(txt, size, col, w="head", pad=10):
    f = F(size, w); tw = int(f.getlength(txt)) + 2 * pad; bb = f.getbbox(txt); th = bb[3] - bb[1] + 2 * pad
    im = Image.new("RGBA", (tw, th), (0, 0, 0, 0)); ImageDraw.Draw(im).text((pad, pad - bb[1]), txt, font=f, fill=col)
    return im

def light_bg(t):
    k = ("lightbg",)
    if k not in CACHE:
        y, x = np.mgrid[0:H, 0:W]
        r = np.sqrt(((x - W / 2) / W) ** 2 + ((y - H * 0.5) / H) ** 2)
        g = np.clip(1.0 - 0.10 * r, 0, 1)[..., None]
        CACHE[k] = (np.array(BGG, np.float32)[None, None, :] * g + 6 * (1 - g)).astype(np.float32)
    return L.finish(CACHE[k].copy(), t)

# ------------------------------------------------------------------ compose (parallax layers)
def compose(work):
    img = work / "img"
    src = Image.open(img / "trio.jpg").convert("RGB")
    bgp = src.resize((int(src.width * 1920 / src.height), 1920), Image.LANCZOS)
    x0 = (bgp.width - 1080) // 2
    bgp = bgp.crop((x0, 0, x0 + 1080, 1920)).filter(ImageFilter.GaussianBlur(40))
    Image.fromarray((np.asarray(bgp).astype(np.float32) * 0.55).astype(np.uint8)).save(img / "trio_far.jpg", quality=93)
    cx0, cx1 = int(src.width * 0.215), int(src.width * 0.80)
    fg = src.crop((cx0, 0, cx1, src.height)); fg = fg.resize((1080, int(fg.height * 1080 / fg.width)), Image.LANCZOS).convert("RGBA")
    a = np.full((fg.height, fg.width), 255, np.uint8)
    for k in range(170): a[fg.height - 1 - k, :] = int(255 * k / 170)
    a[:, :40] = (a[:, :40] * (np.arange(40) / 40)[None, :]).astype(np.uint8)
    a[:, -40:] = (a[:, -40:] * (np.arange(40)[::-1] / 40)[None, :]).astype(np.uint8)
    fg.putalpha(Image.fromarray(a)); fg.save(img / "trio_near.png")
    print("composed trio_far / trio_near")

# ------------------------------------------------------------------ scenes
def sc_hook(seg, lt, dur, words, i):
    p = smooth(lt / dur)
    if seg.get("reverse"): p = 1 - p
    far = graded("trio_far", 1080); near = CACHE.get("near")
    if near is None:
        nr = Image.open(WORK / "img" / "trio_near.png"); rgb = L.grade(nr.convert("RGB")); rgb.putalpha(nr.split()[-1])
        near = CACHE["near"] = rgb
    cam = (lerp(-45, 45, p), lerp(10, -10, p)); push = lerp(0, 160, p)
    zf = 700 - push; sf_ = (zf + D) / D * 1.10
    Q = quad(1080 * sf_, 1920 * sf_, z=zf)
    base = warp_full(far, pproj(Q, cam)).convert("RGBA")
    zn = -push; sn = (zn + D) / D * 1.12
    w, h = near.width * sn, near.height * sn
    top = 960 - 90 * 1.0                           # leaders' layer top edge near the frame top
    Qn = quad(w, h, cy=top - h / 2 + 30, z=zn)
    warp_onto(base, near, pproj(Qn, cam))
    im = to_frame(base.convert("RGB"), seg.get("dim", 0.8), lt)
    d = ImageDraw.Draw(im, "RGBA"); R.hook_text(d, seg, lt)
    return im, False

# ---- globe
DELHI, BRUSSELS = (28.61, 77.21), (50.85, 4.35)
def world(lat, lon):
    la, lo = math.radians(lat), math.radians(lon)
    return np.array([math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo)])
def to_view(P, lat0, lon0):
    P = np.asarray(P, float); la, lo = math.radians(lat0), math.radians(lon0)
    X, Y, Z = P[..., 0], P[..., 1], P[..., 2]
    X1 = X * math.cos(lo) - Z * math.sin(lo); Z1 = Z * math.cos(lo) + X * math.sin(lo)
    Y2 = Y * math.cos(la) - Z1 * math.sin(la); Z2 = Y * math.sin(la) + Z1 * math.cos(la)
    return np.stack([X1, Y2, Z2], -1)

def globe_rgba(Rp, lat0, lon0, G=70):
    if "tex" not in CACHE:
        t = Image.open(WORK / "img" / "earth.jpg").convert("RGB").resize((2400, 1200), Image.LANCZOS)
        CACHE["tex"] = np.asarray(t).astype(np.float32)
    tex = CACHE["tex"]; Th, Tw = tex.shape[:2]
    n = 2 * (Rp + G)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    x = (xx + 0.5 - n / 2) / Rp; y = -(yy + 0.5 - n / 2) / Rp
    r = np.sqrt(x * x + y * y); z = np.sqrt(np.clip(1 - r * r, 0, 1))
    la, lo = math.radians(lat0), math.radians(lon0)
    Y1 = y * math.cos(la) + z * math.sin(la); Z1 = -y * math.sin(la) + z * math.cos(la); X1 = x
    X = X1 * math.cos(lo) + Z1 * math.sin(lo); Z = -X1 * math.sin(lo) + Z1 * math.cos(lo)
    lat = np.arcsin(np.clip(Y1, -1, 1)); lon = np.arctan2(X, Z)
    u = ((lon + np.pi) / (2 * np.pi) * Tw).astype(np.int32) % Tw
    v = np.clip(((np.pi / 2 - lat) / np.pi * Th).astype(np.int32), 0, Th - 1)
    col = tex[v, u]
    Lv = np.array([-0.45, 0.55, 0.70]); Lv /= np.linalg.norm(Lv)
    lam = np.clip(x * Lv[0] + y * Lv[1] + z * Lv[2], 0, 1)[..., None]
    col = col * (0.28 + 0.9 * lam) + 30
    rim = ((1 - z) ** 2.2)[..., None]
    col = col * (1 - 0.45 * rim) + rim * 0.55 * np.array([120, 175, 255], np.float32)
    spec = (np.clip(lam[..., 0], 0, 1) ** 40 * 60)[..., None]
    col = np.clip(col + spec, 0, 255)
    a_in = np.clip((1 - r) * Rp, 0, 1)
    halo = np.where(r >= 1, 0.65 * np.exp(-(r - 1) * Rp / 20), 0)
    out = np.zeros((n, n, 4), np.float32)
    hc = np.array([95, 160, 245], np.float32)
    out[..., :3] = col * a_in[..., None] + hc * (1 - a_in[..., None])
    out[..., 3] = np.clip(a_in + halo * (1 - a_in), 0, 1) * 255
    return Image.fromarray(out.astype(np.uint8), "RGBA")

def rot_poly(cx, cy, pts, ang):
    c, s = math.cos(ang), math.sin(ang)
    return [(cx + x * c - y * s, cy + x * s + y * c) for x, y in pts]

def draw_globe(im, q, lt):
    lat0 = lerp(18, 37, smooth(q * 1.15)); lon0 = lerp(84, 40, smooth(q * 1.15))
    Rp = int(lerp(380, 405, smooth(q))); gx, gy = CX, 1005
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse([gx - Rp * 0.8, gy + Rp + 25, gx + Rp * 0.8, gy + Rp + 75], fill=(0, 0, 0, 70))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    g = globe_rgba(Rp, lat0, lon0); G = (g.width - 2 * Rp) // 2
    im.alpha_composite(g, (int(gx - Rp - G), int(gy - Rp - G)))
    lay, d = layer2x()
    A, B = world(*DELHI), world(*BRUSSELS)
    om = math.acos(float(np.dot(A, B)))
    ts = np.linspace(0, 1, 140)
    pts = np.array([(math.sin((1 - t) * om) * A + math.sin(t * om) * B) / math.sin(om) * (1 + 0.24 * math.sin(math.pi * t)) for t in ts])
    V = to_view(pts, lat0, lon0)
    vis = ~((V[:, 2] < 0) & (V[:, 0] ** 2 + V[:, 1] ** 2 < 1))
    sx = gx + Rp * V[:, 0]; sy = gy - Rp * V[:, 1]
    pr = smooth((q - 0.06) / 0.80)
    m = int(pr * (len(ts) - 1))
    for wdt, al, c in ((34, 60, ACC), (16, 130, ACC), (7, 255, (255, 236, 210))):
        for k in range(m):
            if vis[k] and vis[k + 1]:
                d.line([(sx[k] * SS, sy[k] * SS), (sx[k + 1] * SS, sy[k + 1] * SS)], fill=c + (al,), width=wdt * SS // 2 + 1)
    # markers
    for (lat, lon), lab, col, dx in ((DELHI, "INDIA", ACC, 1), (BRUSSELS, "BRUSSELS", INK, -1)):
        v = to_view(world(lat, lon), lat0, lon0)
        if v[2] <= 0.05: continue
        px, py = gx + Rp * v[0], gy - Rp * v[1]
        pul = 0.5 + 0.5 * math.sin(lt * 7)
        rr = (16 + 10 * pul) * SS
        d.ellipse([px * SS - rr, py * SS - rr, px * SS + rr, py * SS + rr], outline=col + (200,), width=3 * SS)
        d.ellipse([px * SS - 9 * SS, py * SS - 9 * SS, px * SS + 9 * SS, py * SS + 9 * SS], fill=col + (255,), outline=(255, 255, 255, 255), width=2 * SS)
        f = F(36 * SS); tw = f.getlength(lab)
        lx = px * SS + dx * 40 * SS; x0 = lx if dx > 0 else lx - tw - 36 * SS
        ly = py * SS - 46 * SS
        d.rounded_rectangle([x0, ly - 26 * SS, x0 + tw + 36 * SS, ly + 26 * SS], radius=10 * SS, fill=col + (240,))
        d.text((x0 + 18 * SS, ly), lab, font=f, fill=(255, 255, 255, 255), anchor="lm")
    # container ship riding the arc
    if m > 6:
        hk = max(3, m - 2)
        if vis[hk] and vis[hk - 3]:
            ang = math.atan2(sy[hk] - sy[hk - 3], sx[hk] - sx[hk - 3])
            if math.cos(ang) < 0: ang += math.pi          # keep the ship upright
            cx_, cy_ = sx[hk] * SS, sy[hk] * SS
            s = 1.0 * SS
            hull = [(-62 * s, 0), (70 * s, 0), (50 * s, 16 * s), (-52 * s, 16 * s)]
            d.polygon(rot_poly(cx_, cy_, [(x, y - 0) for x, y in hull], ang), fill=(28, 38, 60, 255), outline=(255, 255, 255, 230), width=2)
            cols = [ACC, BLUE, GREEN, AMBER, ACC]
            for j in range(5):
                x0 = -54 * s + j * 22 * s
                blk = [(x0, -18 * s), (x0 + 20 * s, -18 * s), (x0 + 20 * s, 0), (x0, 0)]
                d.polygon(rot_poly(cx_, cy_, blk, ang), fill=cols[j] + (255,), outline=(20, 20, 20, 255), width=2)
                top = [(x0, -18 * s), (x0 + 20 * s, -18 * s), (x0 + 26 * s, -24 * s), (x0 + 6 * s, -24 * s)]
                d.polygon(rot_poly(cx_, cy_, top, ang), fill=tuple(min(255, int(c * 1.25)) for c in cols[j]) + (255,))
    im.alpha_composite(lay.resize((W, H), Image.LANCZOS))

def sc_berl_globe(seg, lt, dur, words, i):
    ts = seg["_split"]
    def A(lt):
        im = to_frame(plane_photo(graded("berlaymont"), clamp(lt / max(ts, 0.1)), yaw=(9, -3), pitch=(-3, 1), zoom=(1.0, 1.1)), 0.6, lt)
        d = ImageDraw.Draw(im, "RGBA"); R.title(d, seg, lt, False, False); return im
    def B(lt):
        im = light_bg(lt + 7).convert("RGBA"); q = clamp((lt - ts) / (dur - ts))
        draw_globe(im, q, lt)
        im = im.convert("RGB"); d = ImageDraw.Draw(im, "RGBA")
        a = ease((lt - ts) / 0.45)
        d.text((CX, 440 + (1 - a) * 30), seg["big2"], font=F(130), fill=INK + (int(255 * a),), anchor="mm")
        spaced(d, (CX, 540), seg["sub2"], F(40, "body"), INK + (int(235 * a),), track=5)
        d.rectangle([CX - 60 * a, 575, CX + 60 * a, 580], fill=ACC + (int(255 * a),))
        return im
    if lt < ts: return A(lt), False
    if lt < ts + 0.25: return Image.blend(A(lt), B(lt), (lt - ts) / 0.25), True
    return B(lt), True

def sc_quote(seg, lt, dur, words, i):
    im = to_frame(plane_photo(graded("vdl"), lt / dur, yaw=(-7, 4), pitch=(3, -1), zoom=(1.0, 1.07)), seg.get("dim", 0.5), lt)
    d = ImageDraw.Draw(im, "RGBA"); R.quote(d, seg, lt); return im, False

def sc_gate(seg, lt, dur, words, i):
    p = lt / dur
    base = to_frame(plane_photo(graded("jnpt"), p, yaw=(4, -4), pitch=(0, 0), zoom=(1.05, 1.12)), 0.42, lt).convert("RGBA")
    cam = Cam(lerp3((5.0, 8.0, -15.5), (-4.0, 7.2, -14.5), smooth(p)), (0, 2.4, 4), fov=46, cy=980)
    lay, d = layer2x()
    fl = np.array([[-16, 0, -6], [16, 0, -6], [16, 0, 30], [-16, 0, 30]], float)
    xy, _ = cam.proj(fl); d.polygon([(x * SS, y * SS) for x, y in xy], fill=(14, 16, 22, 228))
    floor_grid(d, cam, (-14, 14), (-6, 28), 2.0, (255, 255, 255, 34))
    for xl in (-0.85, 0.85):          # lane markings
        (a, b), _ = cam.proj(np.array([[xl * 2, 0.01, -6], [xl * 2, 0.01, 28]]))
        d.line([(a[0] * SS, a[1] * SS), (b[0] * SS, b[1] * SS)], fill=ACC + (90,), width=4)
    ga = math.radians(84 * smooth((lt - 0.3) / 0.9))
    solids = [(box(-2.25, -1.75, 0, 3.4, 2.75, 3.25), (70, 74, 84), 255), (box(1.75, 2.25, 0, 3.4, 2.75, 3.25), (70, 74, 84), 255),
              (box(-2.35, 2.35, 3.4, 3.75, 2.7, 3.3), (70, 74, 84), 255)]
    for sgn in (-1, 1):
        hx = sgn * 1.75
        C = box(0, 1.72, 0.25, 2.9, -0.07, 0.07)
        C[:, 0] *= -sgn                                  # panel extends toward the centre
        c, s = math.cos(ga), math.sin(ga)
        X, Z = C[:, 0].copy(), C[:, 2].copy()
        C[:, 0] = X * c - Z * s * (-sgn) * -1; C[:, 2] = X * s * (-sgn) * -1 * -1 + Z * c
        C[:, 0] = hx + X * c; C[:, 2] = 3.0 + abs(X) * s + Z
        solids.append((C, (150, 155, 165), 255))
    cols = [ACC, BLUE, GREEN, AMBER, (160, 50, 50), BLUE, ACC, GREEN]
    move = 4.3 * max(0.0, lt - 0.85)
    for k in range(8):
        zf = 4.4 + 3.1 * k - move; xl = -0.85 if k % 2 == 0 else 0.85
        if zf < -12: continue
        solids.append((box(xl - 0.62, xl + 0.62, 0.02, 1.3, zf, zf + 2.6), cols[k], 255))
    draw_solids(d, cam, solids)
    im = flatten(base.convert("RGB"), lay)
    # extruded counter above the gate
    v = 60 + (seg["value"] - 60) * ease(lt / 0.9); txt = f"{v:.1f}%"
    front = text_img(txt, 200, (255, 255, 255, 255)); side = text_img(txt, 200, (150, 40, 14, 255))
    wv = 6.2; hv = wv * front.height / front.width; yc = 6.3; zc = 2.4
    for k in range(16, -1, -1):
        Q = quad(wv, hv, cx=0, cy=yc, z=zc + k * 0.035); Q = Q[[0, 1, 2, 3]]
        xy, _ = cam.proj(Q)
        warp_onto(im, front if k == 0 else side, xy)
    d2 = ImageDraw.Draw(im, "RGBA")
    xy, _ = cam.proj(np.array([[0, yc - hv / 2 - 0.35, zc]]))
    a2 = ease((lt - 0.2) / 0.45)
    spaced(d2, (CX, xy[0][1]), seg["sub"], fit_font(seg["sub"], R.MAXW, 34, "body"), (255, 255, 255, int(235 * a2)), track=3)
    tb = R.word_t(words, seg["badge_word"], 1.6) - 0.1
    if lt > tb:
        xy, _ = cam.proj(np.array([[0, 3.58, 2.68]]))
        R.chip(d2, seg["badge"], float(xy[0][1]), GREEN, ease((lt - tb) / 0.22), 50, cx=float(xy[0][0]))
    return im.convert("RGB"), False

def sc_bars(seg, lt, dur, words, i):
    base = light_bg(lt)
    p = lt / dur; yaw = math.radians(lerp(-32, 22, smooth(p)))
    tgt = np.array([0, 1.2, 0]); Dc = 13.5
    cam = Cam(tgt + [math.sin(yaw) * Dc, 3.2, -math.cos(yaw) * Dc], tgt, fov=40, cy=1090)
    lay, d = layer2x()
    floor_grid(d, cam, (-4, 4), (-4, 4), 1.0, (175, 175, 170, 140))
    t2 = R.word_t(words, seg["bar_word"], 1.6) - 0.15
    grow = ease((lt - 0.1) / 0.65); shrink = smooth((lt - t2) / 0.6)
    val = 110 * grow if lt < t2 else lerp(110, 10, shrink)
    hmax = 2.6; hh = max(0.02, hmax * val / 110)
    col = lerp3((150, 150, 152), ACC, shrink)
    sh = np.array([[-1.0, 0.005, -1.0], [1.0, 0.005, -1.0], [1.0, 0.005, 1.0], [-1.0, 0.005, 1.0]]) + [0.25, 0, 0.25]
    xy, _ = cam.proj(sh); d.polygon([(x * SS, y * SS) for x, y in xy], fill=(0, 0, 0, 40))
    solids = [(box(-0.75, 0.75, 0, hh, -0.75, 0.75), tuple(int(c) for c in col), 255)]
    if lt > t2: solids.append((box(-0.77, 0.77, 0, hmax, -0.77, 0.77), (150, 150, 152), int(60 * shrink)))
    draw_solids(d, cam, solids)
    im = flatten(base, lay).convert("RGB"); dd = ImageDraw.Draw(im, "RGBA")
    a = ease(lt / 0.4)
    spaced(dd, (CX, 420), seg["title"], fit_font(seg["title"], R.MAXW, 40, "body"), ACC + (int(255 * a),), track=4)
    if grow > 0:                                   # car rides on top of the bar, value label above it
        xy, _ = cam.proj(np.array([[0, hh, 0]])); bx, by = float(xy[0][0]), float(xy[0][1])
        R.car_icon(dd, bx, by - 52, 0.75, INK + (255,))
        dd.text((bx, by - 160), f"{val:.0f}%", font=F(104), fill=(ACC if shrink > 0.5 else INK) + (255,), anchor="mm")
    if lt > t2 + 0.45:
        xy, _ = cam.proj(np.array([[0, hmax, 0]])); k = ease((lt - t2 - 0.45) / 0.3)
        dd.text((float(xy[0][0]), float(xy[0][1]) - 45), "TODAY 110%", font=F(44), fill=(110, 110, 110, int(255 * k * shrink)), anchor="mm")
    if lt > t2 + 0.55:
        xy, _ = cam.proj(np.array([[0, 0, -0.75]]))
        R.chip(dd, "PHASED IN", float(xy[0][1]) + 70, INK, ease((lt - t2 - 0.55) / 0.25), 38)
    return im, True

def deal_card(c, dt, last):
    k = ("card", c)
    if k not in CACHE:
        im = Image.new("RGBA", (760, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, 759, 149], radius=16, fill=ACC if last else WHITE)
        if not last: d.rectangle([0, 0, 14, 149], fill=ACC)
        d.text((50, 75), c, font=F(84), fill=WHITE if last else INK, anchor="lm")
        d.text((720, 75), dt, font=F(60), fill=WHITE if last else ACC, anchor="rm")
        CACHE[k] = im
    return CACHE[k]

def sc_deals(seg, lt, dur, words, i):
    p = lt / dur
    im = to_frame(plane_photo(graded("goyal_v"), p, yaw=(5, -5), pitch=(-2, 2), zoom=(1.0, 1.08)), seg.get("dim", 0.5), lt).convert("RGBA")
    yaw = math.radians(lerp(20, 4, smooth(p)))
    n = len(seg["deals"])
    for j, (c, dt) in enumerate(seg["deals"]):
        k = clamp((lt - 0.08 - j * 0.32) / 0.42)
        if k <= 0: continue
        ang = math.radians(92 * (1 - ease(k)) - 8 * math.sin(math.pi * k))
        yc = 960 - (600 + j * 190)
        Q = quad(760, 150)
        Q = rotX(Q, ang)
        Q[:, 1] += yc; Q[:, 0] += CX - 540
        Q[:, 2] += -60 * (j == n - 1) * smooth((lt - 1.25) / 0.3)
        Q = rotY(Q - [CX - 540, 0, 0], yaw) + [CX - 540, 0, 0]
        warp_onto(im, deal_card(c, dt, j == n - 1), pproj(Q))
    im = im.convert("RGB"); d = ImageDraw.Draw(im, "RGBA")
    a = ease(lt / 0.4)
    ft = fit_font(seg["title"], R.MAXW, 42, "body"); tw = sum(ft.getlength(ch) for ch in seg["title"]) + 4 * (len(seg["title"]) - 1)
    d.rounded_rectangle([CX - tw / 2 - 24, 430 - 34, CX + tw / 2 + 24, 430 + 34], radius=12, fill=(10, 10, 10, int(200 * a)))
    spaced(d, (CX, 430), seg["title"], ft, ACC + (int(255 * a),), track=4)
    tt = dur - 1.25
    if lt > tt:
        k = ease((lt - tt) / 0.3)
        d.text((CX, 1185), seg["teaser"], font=F(46), fill=(255, 255, 255, int(255 * k)), anchor="mm")
    return im, False

def stamp_img(txt):
    k = ("stamp", txt)
    if k not in CACHE:
        f = F(104); tw = int(f.getlength(txt)) + 90
        im = Image.new("RGBA", (tw, 210), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([5, 5, tw - 6, 204], radius=20, outline=RED, width=12, fill=(10, 10, 10, 170))
        d.text((tw / 2, 105), txt, font=f, fill=RED, anchor="mm")
        CACHE[k] = im
    return CACHE[k]

def cal_page(head, big, final=False):
    k = ("page", head, big)
    if k not in CACHE:
        im = Image.new("RGBA", (600, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, 599, 559], radius=26, fill=WHITE, outline=(200, 200, 196), width=3)
        d.rounded_rectangle([0, 0, 599, 140], radius=26, fill=AMBER if final else ACC); d.rectangle([0, 100, 599, 140], fill=AMBER if final else ACC)
        d.text((300, 82), head, font=fit_font(head, 540, 54), fill=WHITE, anchor="mm")
        d.text((300, 350), big, font=fit_font(big, 540, 170 if not final else 130), fill=INK, anchor="mm")
        if final: d.text((300, 480), "TARIFF CUTS", font=F(40, "body"), fill=(90, 90, 90), anchor="mm")
        CACHE[k] = im
    return CACHE[k]
def page_back():
    if "back" not in CACHE:
        im = Image.new("RGBA", (600, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, 599, 559], radius=26, fill=(228, 228, 224), outline=(200, 200, 196), width=3)
        CACHE["back"] = im
    return CACHE["back"]

def sc_stamp_cal(seg, lt, dur, words, i):
    ts = seg["_split"]
    def A(lt):
        imp = 0.05 + 0.28
        shk = 9 * math.exp(-(lt - imp) * 14) * math.sin(lt * 90) if lt > imp else 0
        base = to_frame(plane_photo(graded("parliament"), lt / max(ts, .1), yaw=(-5, 4), pitch=(4, 1), zoom=(1.0, 1.06), cam=(shk, shk * 0.6)), seg.get("dim", 0.45), lt).convert("RGBA")
        k = ease(clamp((lt - 0.05) / 0.28))
        if lt > 0.05:
            st = stamp_img(seg["stamp"]); sw = min(R.MAXW + 60, st.width); sh = sw * st.height / st.width
            Q = quad(sw, sh); B_ = quad(sw, sh, z=34)
            def tf(P):
                P = rotZ(P, math.radians(-4 * k)); P = rotX(P, math.radians(55 * (1 - k))); P = rotY(P, math.radians(-18 * (1 - k)))
                P[:, 0] += CX - 540; P[:, 1] += 960 - 640; P[:, 2] += -1400 * (1 - k); return P
            Fq, Bq = pproj(tf(Q)), pproj(tf(B_))
            lay, d = layer2x()
            for a_, b_ in ((0, 1), (1, 2), (2, 3), (3, 0)):
                poly = [Fq[a_], Fq[b_], Bq[b_], Bq[a_]]
                d.polygon([(x * SS, y * SS) for x, y in poly], fill=(110, 12, 12, 255))
            base.alpha_composite(lay.resize((W, H), Image.LANCZOS))
            warp_onto(base, st, Fq)
        im = base.convert("RGB"); d = ImageDraw.Draw(im, "RGBA")
        if lt > imp:
            a = ease((lt - imp) / 0.3)
            spaced(d, (CX, 800), "APPROVAL STILL PENDING", F(40, "body"), (255, 255, 255, int(240 * a)), track=5)
        return im
    def B(lt):
        im = light_bg(lt + 3).convert("RGBA")
        q = clamp((lt - ts) / (dur - ts))
        yaw = math.radians(lerp(-18, 10, smooth(q))); pitch = math.radians(-10)
        cyw = 960 - 1010
        def tf(P):
            P = np.array(P, float); P[:, 1] -= cyw
            P = rotX(P, pitch); P = rotY(P, yaw); P[:, 0] += CX - 540; P[:, 1] += cyw; P[:, 2] += 120; return P
        top = cyw + 280
        # board (with thickness)
        bq = quad(660, 640, cy=cyw - 10, z=18); bb = quad(660, 640, cy=cyw - 10, z=60)
        lay, d = layer2x()
        Fq, Bq = pproj(tf(bq)), pproj(tf(bb))
        for a_, b_ in ((0, 1), (1, 2), (2, 3), (3, 0)):
            d.polygon([(x * SS, y * SS) for x, y in [Fq[a_], Fq[b_], Bq[b_], Bq[a_]]], fill=(25, 25, 25, 255))
        d.polygon([(x * SS, y * SS) for x, y in Fq], fill=(45, 45, 48, 255))
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        pages = [("2026", "DEC"), ("2027", "JAN"), ("2027", "MAR"), ("2027", "MAY")]
        warp_onto(im, cal_page("EXPECTED · FORECAST", seg["cal"], True), pproj(tf(quad(600, 560, cy=top - 280))))
        t_end = R.word_t(words, "mid-2027.", dur - 1.0) - 0.15; t_beg = ts + 0.3
        step = (t_end - t_beg) / len(pages)
        for j in range(len(pages) - 1, -1, -1):
            th = math.radians(115 * smooth((lt - t_beg - j * step) / max(0.2, step * 1.1)))
            al = 1 - clamp((math.degrees(th) - 75) / 40)
            if al <= 0: continue
            dd = np.array([0, 0, 560, 560.]); 
            Q = np.array([[-300, top, 0], [300, top, 0], [300, top - 560 * math.cos(th), -560 * math.sin(th)], [-300, top - 560 * math.cos(th), -560 * math.sin(th)]], float)
            Q[:, 2] -= 2 + j * 2
            pg = cal_page(*pages[j]) if math.degrees(th) < 90 else page_back()
            if al < 1:
                pg = pg.copy(); pg.putalpha(pg.split()[-1].point(lambda v: int(v * al)))
            warp_onto(im, pg, pproj(tf(Q)))
        # binder rings
        lay, d = layer2x()
        for rx in (-200, -70, 70, 200):
            P = pproj(tf(np.array([[rx, top + 6, -6]], float)))[0]
            d.rounded_rectangle([(P[0] - 9) * SS, (P[1] - 30) * SS, (P[0] + 9) * SS, (P[1] + 16) * SS], radius=8 * SS, fill=(70, 70, 75, 255), outline=(20, 20, 20, 255), width=SS)
        im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
        im = im.convert("RGB"); d = ImageDraw.Draw(im, "RGBA")
        a = ease((lt - ts) / 0.4)
        spaced(d, (CX, 440), "TARIFF CUTS · TIMELINE", F(42, "body"), ACC + (int(255 * a),), track=5)
        return im
    if lt < ts: return A(lt), False
    if lt < ts + 0.25: return Image.blend(A(lt), B(lt), (lt - ts) / 0.25), True
    return B(lt), True

SCENES = {"hook3d": sc_hook, "berl_globe": sc_berl_globe, "quote3d": sc_quote, "gate3d": sc_gate,
          "bars3d": sc_bars, "deals3d": sc_deals, "stamp_cal": sc_stamp_cal}

def prep(seg, words, dur):
    seg["_dur"] = dur
    if seg.get("split_word"):
        seg["_split"] = R.word_t(words, seg["split_word"], dur / 2) - seg.get("split_lead", 0.3)

def frame(seg, lt, t, dur, words, i):
    im, light = SCENES[seg["fx"]](seg, lt, dur, words, i)
    d = ImageDraw.Draw(im, "RGBA")
    R.src_line(d, seg, light)
    T = L.TOTAL or 1
    if not seg.get("nobug") and not (R.CTA[0] * T - 0.05 <= t <= R.CTA[1] * T + 0.05):
        fb = F(30); d.text((60, 270), "PARAVION", font=fb, fill=INK if light else WHITE, anchor="lm")
        d.text((60 + fb.getlength("PARAVION "), 270), "X", font=fb, fill=ACC, anchor="lm")
    d.rectangle([0, H - 8, W * t / T, H], fill=ACC)
    R.cta(d, t)
    R.caption(d, seg, words, lt, light)
    return im

def render_segment(args):
    global WORK
    work, i, seg, start, dur, words, tl, out = args
    WORK = Path(work)
    if os.path.exists(out) and os.environ.get("RESUME"): return out
    prep(seg, words, dur)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for fi in range(int(round(dur * FPS))):
        lt = fi / FPS
        p.stdin.write(frame(seg, lt, start + lt, dur, words, i).tobytes())
    p.stdin.close(); p.wait()
    return out
L.render_segment = render_segment

# ------------------------------------------------------------------ SFX on 3D reveals
def music_and_sfx(total, marks):
    S = json.loads((WORK / "script.json").read_text()); wa = json.loads((WORK / "words.json").read_text())
    t = 0.0; extra = []
    for s in S["segments"]:
        info = sf.info(str(WORK / "vo" / f"{s['id']}.wav")); dur = info.frames / info.samplerate + L.PAD_AFTER
        ws = [tuple(x) for x in wa[s["id"]]["w"]]
        wt = lambda w, dflt: R.word_t(ws, w, dflt)
        if s.get("split_word"): extra.append(("whoosh", t + wt(s["split_word"], dur / 2) - s.get("split_lead", 0.3) - 0.15))
        fx = s.get("fx")
        if fx == "gate3d": extra += [("whoosh", t + 0.3), ("stamp", t + wt(s["badge_word"], 1.6) - 0.1)]
        if fx == "bars3d": extra += [("stamp", t + 0.1), ("whoosh", t + wt(s["bar_word"], 1.6) - 0.3), ("stamp", t + wt(s["bar_word"], 1.6) + 0.45)]
        if fx == "deals3d": extra += [("stamp", t + 0.08 + k * 0.32 + 0.3) for k in range(3)]
        if fx == "stamp_cal": extra += [("stamp", t + 0.33), ("stamp", t + wt("mid-2027.", dur - 1) - 0.1)]
        t += dur
    mus, sfx = R._ms(total, list(marks) + extra)
    return mus * R.MUSIC_GAIN, sfx
L.music_and_sfx = music_and_sfx

def test_frames(work, spec):
    """spec: list of (seg_id, lt) -> /tmp/v2_<id>_<lt>.png"""
    S = json.loads((work / "script.json").read_text()); wa = json.loads((work / "words.json").read_text())
    starts, t = {}, 0.0
    durs = {}
    for s in S["segments"]:
        info = sf.info(str(work / "vo" / f"{s['id']}.wav")); dur = info.frames / info.samplerate + L.PAD_AFTER
        starts[s["id"]] = t; durs[s["id"]] = dur; t += dur
    L.TOTAL = t
    for sid, lt in spec:
        i, s = next((k, x) for k, x in enumerate(S["segments"]) if x["id"] == sid)
        words = [tuple(x) for x in wa[sid]["w"]]
        prep(s, words, durs[sid])
        frame(s, lt, starts[sid] + lt, durs[sid], words, i).save(f"/tmp/v2_{sid}_{lt}.png")
    print("total", round(t, 2))

if __name__ == "__main__":
    work = Path(sys.argv[1]).resolve(); WORK = work; R.WORK = work; step = sys.argv[2] if len(sys.argv) > 2 else "all"
    if step in ("compose", "all"): compose(work)
    if step == "frames":
        test_frames(work, [(a.split("@")[0], float(a.split("@")[1])) for a in sys.argv[3:]])
    if step in ("render", "all"):
        L.main(str(work))
        # AAC can overshoot the -1.5 dBTP loudnorm target; re-normalise with headroom so true peak stays < -1 dBTP
        tmp = work / "final_tp.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(work / "final_video.mp4"), "-c:v", "copy",
                        "-af", "loudnorm=I=-14:TP=-2.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                        "-movflags", "+faststart", str(tmp)], check=True)
        os.replace(tmp, work / "final_video.mp4"); print("true-peak pass done")
