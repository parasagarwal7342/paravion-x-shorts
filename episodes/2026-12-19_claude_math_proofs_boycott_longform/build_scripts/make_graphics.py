"""Editorial illustration graphics (PARAVION X) used as scene backgrounds. All are illustrations, not screenshots."""
import random, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1920, 1080
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONOB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
HEAD = "/workspace/paravion/factcheck/assets/fonts/sg-700.woff"
def fm(s, b=False): return ImageFont.truetype(MONOB if b else MONO, s)
def fh(s): return ImageFont.truetype(HEAD, s)

def glow_bg(c1=(6, 10, 28), c2=(18, 30, 70), glow=(40, 120, 255), gx=0.7, gy=0.45, seed=1):
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
    a = np.zeros((H, W, 3), np.float32)
    for k in range(3): a[..., k] = c1[k] + (c2[k] - c1[k]) * (0.6 * y + 0.4 * x)
    r = np.sqrt(((x - gx) * 1.6) ** 2 + (y - gy) ** 2)
    g = np.clip(1 - r / 0.7, 0, 1) ** 2
    for k in range(3): a[..., k] += glow[k] * g * 0.55
    rng = np.random.default_rng(seed); a += rng.normal(0, 3, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def primes_field(seed=3):
    im = glow_bg((4, 6, 20), (10, 22, 60), (30, 160, 255), 0.5, 0.5, seed)
    d = ImageDraw.Draw(im, "RGBA")
    # Ulam-like spiral of primes
    N = 60; cx, cy = W * 0.5, H * 0.5; step = 17
    x = y = 0; dx, dy = 1, 0; seg_len = 1; seg_pass = 0; turn = 0
    def isp(n):
        if n < 2: return False
        for i in range(2, int(n ** .5) + 1):
            if n % i == 0: return False
        return True
    for n in range(1, N * N):
        px, py = cx + x * step, cy + y * step
        if 0 <= px < W and 0 <= py < H:
            if isp(n):
                rr = 5
                d.ellipse([px - rr - 6, py - rr - 6, px + rr + 6, py + rr + 6], fill=(80, 200, 255, 40))
                d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=(150, 230, 255, 230))
            else:
                d.ellipse([px - 1.5, py - 1.5, px + 1.5, py + 1.5], fill=(120, 140, 200, 70))
        x += dx; y += dy; seg_pass += 1
        if seg_pass == seg_len:
            seg_pass = 0; dx, dy = -dy, dx; turn += 1
            if turn % 2 == 0: seg_len += 1
    # critical line hint
    d.line([(W * 0.5, 0), (W * 0.5, H)], fill=(255, 190, 60, 60), width=3)
    return im

READABLE = [
 "theorem abc_conjecture_uniform",
 "    (ε : ℝ) (hε : 0 < ε) :",
 "    ∃ K : ℝ, ∀ a b c : ℕ,",
 "    a + b = c → Nat.Coprime a b →",
 "    (c : ℝ) ≤ K * (rad (a*b*c) : ℝ) ^ (1 + ε)",
 "",
 "lemma radical_mul_of_coprime",
 "    {m n : ℕ} (h : Nat.Coprime m n) :",
 "    rad (m * n) = rad m * rad n := by",
 "  ...",
 "def heightBound (C : Curve) : ℝ :=",
 "  ...",
 "theorem effective_mordell",
 "    (C : Curve) (hC : C.genus ≥ 2) :",
 "    ∀ P ∈ C.rationalPoints, height P ≤",
 "    heightBound C",
]
def rid(rng, p): return p + str(rng.randint(100000, 999999))

def code_screen(obf=True, seed=7, title=None, tint=(120, 220, 255)):
    rng = random.Random(seed)
    im = glow_bg((5, 7, 16), (10, 14, 34), (255, 120, 40) if obf else (40, 200, 140), 0.5, 0.5, seed)
    d = ImageDraw.Draw(im, "RGBA")
    # editor window
    x0, y0, x1, y1 = 150, 90, W - 150, H - 60
    d.rounded_rectangle([x0, y0, x1, y1], radius=18, fill=(12, 16, 30, 235), outline=(90, 110, 160, 160), width=2)
    d.rounded_rectangle([x0, y0, x1, y0 + 52], radius=18, fill=(24, 28, 48, 255))
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([x0 + 22 + i * 30, y0 + 18, x0 + 40 + i * 30, y0 + 36], fill=c)
    t = title or ("project-13 / M51713.lean" if obf else "readable_edition / Abc.lean")
    d.text(((x0 + x1) / 2, y0 + 26), t, font=fm(24), fill=(190, 200, 225), anchor="mm")
    fnt = fm(34); y = y0 + 80; ln = 1
    lines = []
    for rep in range(3):
        for s in READABLE: lines.append(s)
    keys = ["theorem", "lemma", "def", "by", "∀", "∃"]
    for s in lines:
        if y > y1 - 40: break
        if obf and s:
            import re
            s2 = re.sub(r"[A-Za-z_][A-Za-z_\.]{3,}", lambda m: (m.group(0) if m.group(0) in ("theorem", "lemma", "def") else rng.choice("wvM") + str(rng.randint(10000, 999999))), s)
        else:
            s2 = s
        d.text((x0 + 20, y), f"{ln:>3}", font=fnt, fill=(90, 100, 130))
        col = (255, 170, 90) if obf else (150, 240, 190)
        # highlight keywords
        xx = x0 + 100
        for tok in s2.split(" "):
            c = (240, 120, 200) if tok in ("theorem", "lemma", "def") else ((255, 200, 120) if obf else (220, 235, 255))
            d.text((xx, y), tok + " ", font=fnt, fill=c)
            xx += fnt.getlength(tok + " ")
        y += 46; ln += 1
    return im

def signature_page(seed=5):
    rng = random.Random(seed)
    im = glow_bg((20, 16, 12), (60, 44, 30), (255, 200, 120), 0.5, 0.4, seed)
    d = ImageDraw.Draw(im, "RGBA")
    # paper sheet
    px0, py0, px1, py1 = 420, 60, 1500, 1040
    d.rounded_rectangle([px0 + 14, py0 + 18, px1 + 14, py1 + 18], radius=8, fill=(0, 0, 0, 110))
    d.rectangle([px0, py0, px1, py1], fill=(246, 242, 232))
    d.text(((px0 + px1) / 2, py0 + 70), "OPEN LETTER", font=fh(64), fill=(25, 25, 25), anchor="mm")
    d.text(((px0 + px1) / 2, py0 + 130), "Co-signers", font=fh(36), fill=(120, 40, 30), anchor="mm")
    d.line([(px0 + 80, py0 + 165), (px1 - 80, py0 + 165)], fill=(160, 150, 130), width=2)
    cols = 3; rows = 14
    for r in range(rows):
        for c in range(cols):
            x = px0 + 90 + c * 320; y = py0 + 200 + r * 56
            # scribble signature
            pts = []; xx = x
            for k in range(14):
                xx += rng.uniform(8, 18); pts.append((xx, y + rng.uniform(-14, 14)))
            d.line(pts, fill=(30, 40, 110), width=3)
            d.line([(x, y + 20), (x + 250, y + 20)], fill=(200, 195, 180), width=1)
    return im

def split_code():
    a = code_screen(True, 7); b = code_screen(False, 9)
    im = Image.new("RGB", (W, H)); im.paste(a.crop((0, 0, W // 2, H)), (0, 0)); im.paste(b.crop((W // 2, 0, W, H)), (W // 2, 0))
    d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([W // 2 - 4, 0, W // 2 + 4, H], fill=(255, 255, 255, 200))
    return im

def lock_crypto(seed=11):
    im = glow_bg((4, 10, 14), (8, 30, 40), (0, 230, 180), 0.5, 0.5, seed)
    d = ImageDraw.Draw(im, "RGBA")
    rng = random.Random(seed)
    f = fm(30)
    for r in range(26):
        s = " ".join("".join(rng.choice("0123456789ABCDEF") for _ in range(4)) for _ in range(40))
        d.text((20, 10 + r * 42), s, font=f, fill=(60, 200, 170, 70))
    cx, cy = W / 2, H / 2 + 40
    d.arc([cx - 150, cy - 330, cx + 150, cy - 60], 180, 360, fill=(230, 240, 240, 240), width=34)
    d.rounded_rectangle([cx - 230, cy - 200, cx + 230, cy + 170], radius=30, fill=(20, 40, 46, 245), outline=(120, 255, 220, 255), width=6)
    d.ellipse([cx - 40, cy - 90, cx + 40, cy - 10], fill=(120, 255, 220, 255))
    d.polygon([(cx - 22, cy - 30), (cx + 22, cy - 30), (cx + 36, cy + 90), (cx - 36, cy + 90)], fill=(120, 255, 220, 255))
    return im

primes_field().save("img/primes.jpg", quality=92)
code_screen(True, 7).save("img/code_obf.jpg", quality=92)
code_screen(True, 17, title="project-02 / M12492.lean").save("img/code_obf2.jpg", quality=92)
code_screen(False, 9).save("img/code_readable.jpg", quality=92)
split_code().save("img/code_split.jpg", quality=92)
signature_page().save("img/signatures.jpg", quality=92)
lock_crypto().save("img/crypto_lock.jpg", quality=92)
print("ok")
