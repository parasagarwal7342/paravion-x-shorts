"""PARAVION X thumbnail, Voyager 1 long-form. Composite of public-domain NASA images (Voyager artist concept, Apollo 17 Blue Marble)."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
S = 2; W, H = 1280 * S, 720 * S
FD = "/usr/share/fonts/truetype/sand-box/google/"
ANTON = FD + "Anton/Anton-Regular.ttf"; ARCH = FD + "Archivo Black/ArchivoBlack-Regular.ttf"
def font(p, px): return ImageFont.truetype(p, int(px * S))
def sc(v): return int(round(v * S))
IMG = "/workspace/paravion/longform_voyager/img/"
# ---- background: NASA Voyager artist concept (public domain), full bleed, pushed vibrant
bg = Image.open(IMG + "v_speeds.jpg").convert("RGB")
s = max(W / bg.width, H / bg.height) * 1.25; bg = bg.resize((int(bg.width * s) + 1, int(bg.height * s) + 1), Image.LANCZOS)
ox = 0; oy = (bg.height - H) // 2 - sc(30)
bg = bg.crop((ox, oy, ox + W, oy + H))
bg = ImageEnhance.Color(bg).enhance(1.45); bg = ImageEnhance.Contrast(bg).enhance(1.12); bg = ImageEnhance.Brightness(bg).enhance(1.12)
a = np.asarray(bg).astype(np.float32)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def glow(cx, cy, r, col, k):
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
    g = np.clip(1 - d, 0, 1) ** 2 * k
    return g[..., None] * np.array(col, np.float32)[None, None, :]
a = a * 0.85 + glow(W * 0.72, H * 0.40, W * 0.40, (255, 150, 60), 0.55) + glow(W * 0.08, H * 0.15, W * 0.45, (200, 40, 255), 0.45) + glow(W * 0.98, H * 0.98, W * 0.3, (0, 200, 255), 0.45)
canvas = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
rays = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(rays)
for i in range(9):
    ang = 1.9 + i * 0.22; L = W
    cx, cy = W * 0.70, H * 0.36
    dr.polygon([(cx, cy), (cx + L * math.cos(ang - 0.03), cy + L * math.sin(ang - 0.03)), (cx + L * math.cos(ang + 0.03), cy + L * math.sin(ang + 0.03))], fill=(255, 210, 140, 22))
canvas.alpha_composite(rays.filter(ImageFilter.GaussianBlur(sc(6))))
# radio-signal arcs leaving the dish (toward Earth, lower-left), with a broken segment = signal lost
arcs = Image.new("RGBA", (W, H), (0, 0, 0, 0)); da = ImageDraw.Draw(arcs)
dcx, dcy = sc(800), sc(330)
for i, r in enumerate([150, 190, 230, 270]):
    col = (0, 235, 255, 230) if i < 2 else (0, 235, 255, 120)
    st = 140 if i < 3 else 160
    da.arc([dcx - sc(r), dcy - sc(r), dcx + sc(r), dcy + sc(r)], start=st, end=195, fill=col, width=sc(7))
glowl = arcs.filter(ImageFilter.GaussianBlur(sc(10)))
canvas.alpha_composite(glowl); canvas.alpha_composite(arcs)
# small Earth (Apollo 17 Blue Marble, public domain) bottom-centre, glowing: the far-away home
e = Image.open(IMG + "earth.jpg").convert("RGB"); es = sc(120)
e = e.resize((es, es), Image.LANCZOS); m = Image.new("L", (es, es), 0); ImageDraw.Draw(m).ellipse([sc(6), sc(6), es - sc(6), es - sc(6)], fill=255)
eg = Image.new("RGBA", (es + sc(60), es + sc(60)), (0, 0, 0, 0)); ImageDraw.Draw(eg).ellipse([sc(10), sc(10), es + sc(50), es + sc(50)], fill=(80, 170, 255, 170))
eg = eg.filter(ImageFilter.GaussianBlur(sc(14)))
ex, ey = sc(600), sc(570)
canvas.alpha_composite(eg, (ex - sc(30), ey - sc(30))); er = e.convert("RGBA"); er.putalpha(m); canvas.alpha_composite(er, (ex, ey))
cx0, cy0 = ex, ey
# ---- left legibility gradient (coloured, not black)
grad = np.zeros((H, W, 4), np.uint8); xs = np.linspace(0, 1, W)
al = np.clip(1 - xs / 0.55, 0, 1) ** 1.2 * 0.55
grad[..., 0] = 40; grad[..., 1] = 6; grad[..., 2] = 80; grad[..., 3] = (al[None, :] * 255).astype(np.uint8)
canvas = Image.alpha_composite(canvas, Image.fromarray(grad, "RGBA"))
# ---- text helpers
def text_img(txt, fnt, fill, stroke=0, stroke_fill=(0, 0, 0), gradient=None):
    pad = stroke + 6; d0 = ImageDraw.Draw(Image.new("L", (4, 4)))
    l, t, r, b = d0.textbbox((0, 0), txt, font=fnt, stroke_width=stroke)
    w, h = r - l + 2 * pad, b - t + 2 * pad; im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im); ox, oy = pad - l, pad - t
    if stroke: d.text((ox, oy), txt, font=fnt, fill=stroke_fill, stroke_width=stroke, stroke_fill=stroke_fill)
    if gradient is None: d.text((ox, oy), txt, font=fnt, fill=fill)
    else:
        m = Image.new("L", (w, h)); ImageDraw.Draw(m).text((ox, oy), txt, font=fnt, fill=255)
        g = np.zeros((h, w, 4), np.uint8); tt = np.linspace(0, 1, h)[:, None]
        for c in range(3): g[..., c] = (gradient[0][c] * (1 - tt) + gradient[1][c] * tt).astype(np.uint8)
        g[..., 3] = 255; im.paste(Image.fromarray(g, "RGBA"), (0, 0), m)
    return im
def paste_sh(base, layer, xy, rot=0, blur=8, alpha=180, off=(6, 8)):
    if rot: layer = layer.rotate(rot, resample=Image.BICUBIC, expand=True)
    sh = Image.new("RGBA", layer.size); sh.putalpha(layer.split()[3].point(lambda v: int(v * alpha / 255)))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(sc(blur))), (xy[0] + sc(off[0]), xy[1] + sc(off[1]))); base.alpha_composite(layer, xy); return layer
def banner(txt, fnt, fill_rgb, text_fill, seed=1, pad_x=30, pad_y=12):
    rnd = random.Random(seed); t = text_img(txt, fnt, text_fill)
    w, h = t.width + sc(pad_x) * 2, t.height + sc(pad_y) * 2; m = sc(24)
    im = Image.new("RGBA", (w + 2 * m, h + 2 * m)); d = ImageDraw.Draw(im); x0, y0, x1, y1 = m, m, m + w, m + h
    pts = [(x0 + sc(18), y0), (x1 + sc(6), y0 + rnd.uniform(-2, 2) * S), (x1 - sc(18), y1), (x0 - sc(6), y1)]
    d.polygon([(x, y + sc(6)) for x, y in pts], fill=tuple(int(c * 0.5) for c in fill_rgb) + (255,)); d.polygon(pts, fill=fill_rgb + (255,))
    im.alpha_composite(t, (m + sc(pad_x), m + sc(pad_y))); return im
# header pill
hf = font(ARCH, 24); hdr = text_img("NASA  ·  16 BILLION MILES AWAY", hf, (255, 255, 255, 255))
pill = Image.new("RGBA", (hdr.width + sc(36), hdr.height + sc(14))); ImageDraw.Draw(pill).rounded_rectangle([0, 0, pill.width - 1, pill.height - 1], radius=sc(16), fill=(10, 10, 20, 210), outline=(0, 220, 255, 255), width=sc(2))
pill.alpha_composite(hdr, (sc(18), sc(7))); canvas.alpha_composite(pill, (sc(34), sc(28)))
f1 = font(ANTON, 150)
t1 = text_img("VOYAGER 1", f1, None, stroke=sc(9), stroke_fill=(8, 4, 14, 255), gradient=((255, 255, 255), (255, 220, 150)))
paste_sh(canvas, t1, (sc(26), sc(70)), blur=10)
f2 = font(ANTON, 96)
t2 = text_img("WENT SILENT", f2, None, stroke=sc(8), stroke_fill=(8, 4, 14, 255), gradient=((0, 235, 255), (190, 80, 255)))
paste_sh(canvas, t2, (sc(36), sc(70) + t1.height - sc(18)), blur=10)
fb = font(ANTON, 58)
b1 = banner("24 DAYS. NO DATA.", fb, (255, 214, 20), (10, 6, 14, 255), seed=3)
y1 = sc(70) + t1.height + t2.height - sc(30)
l1 = paste_sh(canvas, b1, (sc(14), y1), rot=4, blur=10)
b2 = banner("A CLUE FROM 1981?", fb, (222, 22, 38), (255, 255, 255, 255), seed=7)
paste_sh(canvas, b2, (sc(20), y1 + l1.height - sc(26)), rot=4, blur=10)
lf = font(ARCH, 22); lab = text_img("HOME", lf, (255, 255, 255, 255), stroke=sc(3), stroke_fill=(0, 0, 0, 255))
paste_sh(canvas, lab, (cx0 + sc(30), cy0 + sc(118)), blur=4)
out = canvas.convert("RGB").resize((1280, 720), Image.LANCZOS)
out = out.filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=2))
out.save("thumbnail.png"); out.save("preview.jpg", quality=88); print("ok", out.size)
