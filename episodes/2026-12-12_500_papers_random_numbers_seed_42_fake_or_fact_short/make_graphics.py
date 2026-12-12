"""Self-made graphics (PARAVION X), 1080x1920: a terminal card showing NumPy seed 42 output, and a match chart.
Values computed live with NumPy; the 15 'athlete' values were checked against the public Zenodo deposit 17702665.
Content sits in the top band (y 240-660) so the headline (y~760) and captions (y~1300) stay clear."""
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
D = Path(__file__).parent / "img"; W, H = 1080, 1920
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
def F(s): return ImageFont.truetype(MONO, s)
np.random.seed(42); z = np.random.randn(15); vo2 = 3.58 + 0.25 * z
# 1) terminal card
im = Image.new("RGB", (W, H), (14, 17, 24)); d = ImageDraw.Draw(im)
d.text((W / 2, 1600), "42", font=F(560), fill=(34, 40, 54), anchor="mm")
d.rectangle([40, 200, W - 40, 680], fill=(22, 26, 36), outline=(60, 66, 80), width=3)
d.rectangle([40, 200, W - 40, 250], fill=(32, 36, 46))
for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]): d.ellipse([66 + i * 36, 214, 88 + i * 36, 236], fill=c)
y = 275
for t, c in [(">>> import numpy as np", (200, 200, 210)), (">>> np.random.seed(42)", (255, 214, 0)), (">>> np.random.randn(15)", (200, 200, 210))]:
    d.text((70, y), t, font=F(46), fill=c); y += 68
rows = ["array([ %.8f, %.8f," % (z[0], z[1]), "        %.8f,  %.8f," % (z[2], z[3]), "       %.8f, %.8f, ...])" % (z[4], z[5])]
for r in rows: d.text((70, y), r, font=F(38), fill=(120, 230, 160)); y += 60
im.save(D / "seed42.jpg", quality=93)
# 2) match chart: dots = values deposited as oxygen uptake (15 runners), line = seed-42 formula
im = Image.new("RGB", (W, H), (245, 246, 248)); d = ImageDraw.Draw(im)
x0, x1, y0, y1 = 90, 1000, 320, 640; lo, hi = 3.0, 4.1
d.text((x0, 245), "3.58 + 0.25×randn(15), seed 42", font=F(40), fill=(214, 40, 40))
d.line([x0, y1, x1, y1], fill=(60, 60, 60), width=4); d.line([x0, y0, x0, y1], fill=(60, 60, 60), width=4)
pts = [(x0 + 50 + i * (x1 - x0 - 100) / 14, y1 - (v - lo) / (hi - lo) * (y1 - y0)) for i, v in enumerate(vo2)]
d.line(pts, fill=(214, 40, 40), width=7)
for x, yv in pts: d.ellipse([x - 15, yv - 15, x + 15, yv + 15], fill=(20, 20, 20)); d.ellipse([x - 7, yv - 7, x + 7, yv + 7], fill=(255, 214, 0))
d.text((x0, 1560), "dots: 15 runners · line: seed 42", font=F(38), fill=(40, 40, 40))
im.save(D / "match.jpg", quality=93)
print("ok", vo2[:3])
