"""PARAVION X thumbnail, GPT-6.3 Astra long-form. Composite of CC photos (servers, Sam Altman cutout, Blender render)."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
S = 2; W, H = 1280 * S, 720 * S
FD = "/usr/share/fonts/truetype/sand-box/google/"
ANTON = FD + "Anton/Anton-Regular.ttf"; ARCH = FD + "Archivo Black/ArchivoBlack-Regular.ttf"
def font(p, px): return ImageFont.truetype(p, int(px * S))
def sc(v): return int(round(v * S))
IMG = "/workspace/paravion/longform_astra/img/"
# ---- background: neon server hall, pushed to blue/magenta, full bleed
bg = Image.open(IMG + "servers.jpg").convert("RGB")
s = max(W / bg.width, H / bg.height); bg = bg.resize((int(bg.width * s) + 1, int(bg.height * s) + 1), Image.LANCZOS)
bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
bg = ImageEnhance.Color(bg).enhance(1.35); bg = ImageEnhance.Contrast(bg).enhance(1.1)
a = np.asarray(bg).astype(np.float32)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
# warm orange glow behind subject (right), magenta on left
def glow(cx, cy, r, col, k):
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
    g = np.clip(1 - d, 0, 1) ** 2 * k
    return g[..., None] * np.array(col, np.float32)[None, None, :]
a = a * 0.62 + glow(W * 0.70, H * 0.45, W * 0.42, (255, 120, 30), 0.85) + glow(W * 0.12, H * 0.2, W * 0.45, (190, 40, 255), 0.55) + glow(W * 0.95, H * 0.95, W * 0.3, (0, 200, 255), 0.5)
canvas = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
# light rays
rays = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(rays)
for i in range(9):
    ang = -0.9 + i * 0.22; L = W
    cx, cy = W * 0.70, H * 0.38
    dr.polygon([(cx, cy), (cx + L * math.cos(ang - 0.03), cy + L * math.sin(ang - 0.03)), (cx + L * math.cos(ang + 0.03), cy + L * math.sin(ang + 0.03))], fill=(255, 200, 120, 26))
canvas.alpha_composite(rays.filter(ImageFilter.GaussianBlur(sc(6))))
# ---- Blender render cube floating (the "AI-made" visual) behind-left of subject
cube = Image.open(IMG + "blender_render.jpg").convert("RGB")
cw = sc(330); cube = cube.resize((cw, int(cube.height * cw / cube.width)), Image.LANCZOS)
cube = ImageEnhance.Brightness(cube).enhance(1.1)
card = Image.new("RGBA", (cube.width + sc(12), cube.height + sc(12)), (255, 255, 255, 255)); card.paste(cube, (sc(6), sc(6)))
card = card.rotate(-7, resample=Image.BICUBIC, expand=True)
gl = Image.new("RGBA", card.size, (0, 230, 255, 0)); gl.putalpha(card.split()[3].filter(ImageFilter.GaussianBlur(sc(18))).point(lambda v: int(v * 0.9)))
cx0, cy0 = sc(560), sc(420)
canvas.alpha_composite(gl, (cx0 - sc(10), cy0 - sc(10))); canvas.alpha_composite(card, (cx0, cy0))
# play button on the card + label
d = ImageDraw.Draw(canvas)
pcx, pcy = cx0 + card.width // 2, cy0 + card.height // 2
d.ellipse([pcx - sc(40), pcy - sc(40), pcx + sc(40), pcy + sc(40)], fill=(204, 0, 0, 235))
d.polygon([(pcx - sc(13), pcy - sc(22)), (pcx - sc(13), pcy + sc(22)), (pcx + sc(24), pcy)], fill=(255, 255, 255, 255))
# ---- subject: Sam Altman cutout with rim glow, center-right
p = Image.open("/workspace/paravion/longform_astra/thumb_altman_cut.png").convert("RGBA")
ph = sc(760); p = p.resize((int(p.width * ph / p.height), ph), Image.LANCZOS)
p = ImageEnhance.Contrast(p).enhance(1.08); p = ImageEnhance.Color(p).enhance(1.1)
alpha = p.split()[3]
rim = Image.new("RGBA", p.size, (255, 150, 40, 0)); rim.putalpha(alpha.filter(ImageFilter.GaussianBlur(sc(16))).point(lambda v: min(255, int(v * 1.4))))
rim2 = Image.new("RGBA", p.size, (0, 210, 255, 0)); rim2.putalpha(alpha.filter(ImageFilter.GaussianBlur(sc(5))).point(lambda v: min(255, int(v * 1.2))))
px, py = W - p.width + sc(40), H - p.height + sc(70)
canvas.alpha_composite(rim, (px - sc(8), py)); canvas.alpha_composite(rim2, (px + sc(4), py)); canvas.alpha_composite(p, (px, py))
# ---- left legibility gradient (coloured, not black)
grad = np.zeros((H, W, 4), np.uint8); xs = np.linspace(0, 1, W)
al = np.clip(1 - xs / 0.55, 0, 1) ** 1.2 * 0.6
grad[..., 0] = 40; grad[..., 1] = 6; grad[..., 2] = 80; grad[..., 3] = (al[None, :] * 255).astype(np.uint8)
base = Image.alpha_composite(Image.new("RGBA", (W, H)), Image.fromarray(grad, "RGBA"))
canvas = Image.alpha_composite(canvas, base)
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
hf = font(ARCH, 24); hdr = text_img("OPENAI  ·  NEW MODEL", hf, (255, 255, 255, 255))
pill = Image.new("RGBA", (hdr.width + sc(36), hdr.height + sc(14))); ImageDraw.Draw(pill).rounded_rectangle([0, 0, pill.width - 1, pill.height - 1], radius=sc(16), fill=(10, 10, 20, 210), outline=(0, 220, 255, 255), width=sc(2))
pill.alpha_composite(hdr, (sc(18), sc(7))); canvas.alpha_composite(pill, (sc(34), sc(28)))
# main text: GPT-6.3 / ASTRA
f1 = font(ANTON, 150)
t1 = text_img("GPT-6.3", f1, None, stroke=sc(9), stroke_fill=(8, 4, 14, 255), gradient=((255, 255, 255), (255, 220, 150)))
paste_sh(canvas, t1, (sc(26), sc(70)), blur=10)
f2 = font(ANTON, 96)
t2 = text_img("ASTRA", f2, None, stroke=sc(8), stroke_fill=(8, 4, 14, 255), gradient=((0, 235, 255), (190, 80, 255)))
paste_sh(canvas, t2, (sc(36), sc(70) + t1.height - sc(18)), blur=10)
# slanted callouts
fb = font(ANTON, 60)
b1 = banner("WORKS A DAY ALONE", fb, (255, 214, 20), (10, 6, 14, 255), seed=3)
y1 = sc(70) + t1.height + t2.height - sc(30)
l1 = paste_sh(canvas, b1, (sc(14), y1), rot=4, blur=10)
b2 = banner("DIDN'T ASK FIRST?", fb, (222, 22, 38), (255, 255, 255, 255), seed=7)
paste_sh(canvas, b2, (sc(20), y1 + l1.height - sc(26)), rot=4, blur=10)
# label on the video card
lf = font(ARCH, 26); lab = text_img("AI-MADE?", lf, (255, 255, 255, 255), stroke=sc(3), stroke_fill=(0, 0, 0, 255))
paste_sh(canvas, lab, (cx0 + sc(20), cy0 - sc(26)), rot=-7, blur=4)
out = canvas.convert("RGB").resize((1280, 720), Image.LANCZOS)
out = out.filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=2))
out.save("thumbnail.png"); out.save("preview.jpg", quality=88); print("ok", out.size)
