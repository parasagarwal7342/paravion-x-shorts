"""Self-made graphics (PARAVION X), 1080x1920 light cards.
specs.jpg: Infinity Vision certification minimums (The Verge 16 Dec 2026, quoting Disney; Kotaku 15 Dec 2026 citing Deadline).

Content sits in y 400-640 and 1450-1760 so the mid-CTA pill (~300), headline (~760) and captions (~1300) stay clear."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
D = Path(__file__).parent / "img"; W, H = 1080, 1920
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(s, b=True): return ImageFont.truetype(B if b else R, s)
RED = (214, 40, 40); INK = (30, 30, 30); GREY = (90, 90, 90)
# specs card
im = Image.new("RGB", (W, H), (246, 246, 244)); d = ImageDraw.Draw(im)
d.text((W / 2, 1600), "45 FT", font=F(330), fill=(226, 226, 222), anchor="mm")
rows = [("SCREEN", "45 ft+ wide"), ("SOUND", "Dolby Atmos or 7.1"), ("BRIGHTNESS", "14 fL in 2D")]
y = 410
for lab, val in rows:
    d.rounded_rectangle([130, y, 950, y + 64], radius=14, fill=(255, 255, 255), outline=(220, 220, 220), width=2)
    d.text((160, y + 32), lab, font=F(30), fill=RED, anchor="lm")
    d.text((920, y + 32), val, font=F(34), fill=INK, anchor="rm")
    y += 78
d.text((W / 2, 1760), "Infinity Vision minimums · Disney via The Verge", font=F(28, False), fill=GREY, anchor="mm")
im.save(D / "specs.jpg", quality=93)
print("ok")
