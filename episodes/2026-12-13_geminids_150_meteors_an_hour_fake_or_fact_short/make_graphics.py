"""Self-made graphic (PARAVION X), 1080x1920 light card: 'how many Geminids will you see?'
150 = zenithal hourly rate (perfect sky, radiant overhead; BBC Sky at Night / IMO); ~50 = NASA's expected peak rate under clear dark skies (NASA, 8 Dec 2026);
(city lights are covered by the on-screen sub line). Content sits in y 425-595 (below the mid-video CTA pill at y~300) so headline (~760) and captions (~1300) stay clear."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
D = Path(__file__).parent / "img"; W, H = 1080, 1920
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def F(s): return ImageFont.truetype(B, s)
im = Image.new("RGB", (W, H), (246, 246, 244)); d = ImageDraw.Draw(im)
d.text((W / 2, 1620), "150?", font=F(380), fill=(226, 226, 222), anchor="mm")
rows = [("Perfect sky (ZHR)", 150, (214, 40, 40), "150"), ("NASA: dark sky", 50, (232, 72, 28), "~50")]
x0, x1 = 150, 900; y = 425
for lab, v, c, txt in rows:
    d.text((x0, y), lab, font=F(34), fill=(40, 40, 40))
    w = (x1 - x0 - 150) * v / 150
    d.rounded_rectangle([x0, y + 42, x0 + max(24, w), y + 80], radius=12, fill=c)
    d.text((x0 + max(24, w) + 16, y + 61), txt, font=F(36), fill=c, anchor="lm")
    y += 85
d.text((x0, 1740), "Meteors per hour at the peak · NASA, BBC Sky at Night", font=F(30), fill=(90, 90, 90))
im.save(D / "rates.jpg", quality=93); print("ok")
