"""Thumbnail 1280x720 from thumb_base.png: bold stylized headline + slanted callout banners on the left."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import numpy as np
W, H = 1280, 720
base = Image.open("/workspace/paravion/longform_claude_math_2026/thumb_base.png").convert("RGB")
if base.size != (W, H): base = base.resize((W, H), Image.LANCZOS)
# boost colour/contrast slightly and darken left side for text legibility
a = np.asarray(base).astype(np.float32) / 255
a = np.clip((a - 0.5) * 1.12 + 0.5, 0, 1)
x = np.linspace(0, 1, W)[None, :, None]
dark = np.clip(1 - 0.55 * np.clip(1 - x / 0.62, 0, 1) ** 1.3, 0, 1)
a = a * dark
im = Image.fromarray((a * 255).astype(np.uint8)).convert("RGBA")

G = "/usr/share/fonts/truetype/sand-box/google/"
def font(size):
    f = ImageFont.truetype(G + "Montserrat/Montserrat-VariableFont_wght.ttf", size)
    try: f.set_variation_by_axes([900])
    except Exception:
        try: f.set_variation_by_name("Black")
        except Exception: pass
    return f
import os
if not os.path.exists(G + "Montserrat/Montserrat-VariableFont_wght.ttf"):
    print("no montserrat")

def text_layer(txt, f, fill, stroke=10, stroke_fill=(0, 0, 0), glow=None, shadow=True, italic_shear=0.0):
    pad = 60
    w = int(f.getlength(txt)) + pad * 2; h = int(f.size * 1.6) + pad * 2
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.text((pad, pad), txt, font=f, fill=fill + (255,), stroke_width=stroke, stroke_fill=stroke_fill + (255,))
    if italic_shear:
        lay = lay.transform(lay.size, Image.AFFINE, (1, italic_shear, -italic_shear * h / 2, 0, 1, 0), resample=Image.BICUBIC)
    out = Image.new("RGBA", lay.size, (0, 0, 0, 0))
    if shadow:
        sh = Image.new("RGBA", lay.size, (0, 0, 0, 0)); alpha = lay.split()[3]
        sh.putalpha(alpha.point(lambda v: int(v * 0.85)))
        sh = sh.filter(ImageFilter.GaussianBlur(10))
        out.alpha_composite(sh, (8, 12))
    if glow:
        gl = Image.new("RGBA", lay.size, glow + (0,)); gl.putalpha(lay.split()[3])
        gl = gl.filter(ImageFilter.GaussianBlur(18))
        out.alpha_composite(gl); out.alpha_composite(gl)
    out.alpha_composite(lay)
    return out.crop(out.getbbox())

def banner(txt, f, bg, fg, angle=-4, border=(255, 255, 255), bw=6, pad_x=28, pad_y=14):
    tw = f.getlength(txt); asc, desc = f.getmetrics()
    w = int(tw + pad_x * 2); h = int(asc + desc + pad_y * 2)
    lay = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([20, 20, 20 + w, 20 + h], radius=14, fill=bg + (255,), outline=border + (255,), width=bw)
    d.text((20 + w / 2, 20 + h / 2 + 2), txt, font=f, fill=fg + (255,), anchor="mm")
    sh = Image.new("RGBA", lay.size, (0, 0, 0, 0)); sh.putalpha(lay.split()[3].point(lambda v: int(v * 0.7)))
    sh = sh.filter(ImageFilter.GaussianBlur(9))
    out = Image.new("RGBA", lay.size, (0, 0, 0, 0)); out.alpha_composite(sh, (6, 9)); out.alpha_composite(lay)
    out = out.rotate(angle, resample=Image.BICUBIC, expand=True)
    return out.crop(out.getbbox())

# top red slanted banner
b1 = banner("380+ MATHEMATICIANS SIGN", font(50), (214, 20, 32), (255, 255, 255), angle=-4)
im.alpha_composite(b1, (34, 34))

# main headline
f1 = font(112)
t1 = text_layer("41 AI MATH", f1, (255, 255, 255), stroke=12, glow=(60, 150, 255), italic_shear=0.08)
t2 = text_layer("PROOFS?", font(146), (255, 214, 0), stroke=13, glow=(255, 170, 0), italic_shear=0.08)
im.alpha_composite(t1, (40, 142))
im.alpha_composite(t2, (40, 142 + t1.height - 26))

# bottom yellow slanted banner
b2 = banner("WHY THE REVOLT?", font(66), (255, 214, 0), (10, 10, 10), angle=-3, border=(255, 255, 255))
y2 = 142 + t1.height - 26 + t2.height + 2
im.alpha_composite(b2, (36, y2))

# brand badge
bb = banner("PARAVION X", font(34), (8, 20, 48), (255, 255, 255), angle=0, border=(70, 170, 255), bw=4, pad_x=20, pad_y=10)
im.alpha_composite(bb, (W - bb.width - 30, H - bb.height - 26))
print("t1", t1.size, "t2", t2.size, "b2 y", y2, y2 + b2.height)
im.convert("RGB").save("/workspace/paravion/longform_claude_math_2026/thumbnail.png", optimize=True)
