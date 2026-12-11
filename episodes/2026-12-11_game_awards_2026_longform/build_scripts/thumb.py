import sys; sys.path.insert(0, "/workspace/paravion/factcheck")
import longform as L
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
W, H = 1280, 720
im = Image.open("img/tga_stage.jpg").convert("RGB")
s = max(W / im.width, H / im.height) * 1.05; im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
l, t = (im.width - W) // 2, (im.height - H) // 2 + 30; im = L.grade(im.crop((l, t, l + W, t + H))).filter(ImageFilter.GaussianBlur(7))
dk = Image.new("RGB", (W, H), (0, 0, 0))
mask = Image.fromarray((np.tile(np.clip(np.linspace(235, 70, W), 0, 255), (H, 1))).astype("uint8"))
im = Image.blend(Image.composite(im, dk, mask), dk, 0.42)
d = ImageDraw.Draw(im, "RGBA")
d.text((66, 116), "GTA 6", font=L.F(170), fill=(0, 0, 0, 170), anchor="lm"); d.text((60, 110), "GTA 6", font=L.F(170), fill=(255, 255, 255), anchor="lm")
d.text((66, 276), "WINS GOTY", font=L.F(140), fill=(0, 0, 0, 170), anchor="lm"); d.text((60, 270), "WINS GOTY", font=L.F(140), fill=(255, 196, 0), anchor="lm")
f = L.F(64); t = "DID IT SWEEP?"; tw = f.getlength(t)
d.rounded_rectangle([60, 400, 60 + tw + 60, 500], radius=14, fill=(255, 255, 255))
d.text((90, 450), t, font=f, fill=L.INK, anchor="lm")
f2 = L.F(54); t2 = "GAME AWARDS 2026"; w2 = f2.getlength(t2)
d.rounded_rectangle([60, 530, 60 + w2 + 50, 616], radius=14, fill=L.RED)
d.text((85, 573), t2, font=f2, fill=(255, 255, 255), anchor="lm")
lg = L.logo_img(150); im.paste(lg, (W - 190, H - 190), lg)
im.save("pub/thumbnail.png"); print("ok")
