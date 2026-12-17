"""PARAVION X vertical Short: India-EU FTA (17 Dec 2026). Episode wrapper around the channel's cinematic renderer
(longform.py with the longform_vertical settings, same approach as 2026-11-26_us_india_tariff_short/render_short.py).
Dec 17 playbook additions: full hook text burned in at frame 0 (slam-in, fully opaque), 3-5-word captions with one
highlighted keyword, on-screen source line per fact screen, animated number / bar / deal-card / stamp scenes,
mid-video FOLLOW pop-up, loop ending back to the hook frame.

python3 render_short.py <work_dir> [compose|voice|render|thumb|all]
"""
import sys, os, re, json, math, subprocess
sys.path.insert(0, "/workspace/paravion-x-shorts")
from pathlib import Path
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFilter
import longform as L
L.W, L.H = 1080, 1920
L.BAR = 0; L.PAD_AFTER = 0.3; L.TXT = 1.4; L.TITLE_Y = 760; L.CAP_Y = 1300
W, H, FPS = L.W, L.H, L.FPS
ACC, INK, WHITE, GREEN, RED, BGG = L.ACC, L.INK, L.WHITE, L.GREEN, L.RED, L.BGG
AMBER = (232, 150, 20)
CX = 520; MAXW = 780          # keeps text out of the right 15% (Shorts buttons)
SRC_Y = 1440                  # source line, above the bottom 20%
CTA = (0.44, 0.54)            # mid-video follow pop-up, fraction of runtime
CTA_TXT = "FOLLOW · PART 2 WHEN IT TAKES EFFECT"
F, ease, wrap, spaced, fit_font, norm = L.F, L.ease, L.wrap, L.spaced, L.fit_font, L.norm

# ------------------------------------------------------------------ compose vertical plates
def compose(work):
    img = work / "img"
    # trio: the three leaders full-width on top, blurred extension below (photo taken in India, Jan 2026)
    src = Image.open(img / "trio.jpg").convert("RGB")
    bgp = src.resize((int(src.width * 1920 / src.height), 1920), Image.LANCZOS)
    x0 = (bgp.width - 1080) // 2
    bgp = bgp.crop((x0, 0, x0 + 1080, 1920)).filter(ImageFilter.GaussianBlur(40))
    a = np.asarray(bgp).astype(np.float32) * 0.55
    canvas = Image.fromarray(a.astype(np.uint8))
    cx0, cx1 = int(src.width * 0.215), int(src.width * 0.80)
    fg = src.crop((cx0, 0, cx1, src.height)); fg = fg.resize((1080, int(fg.height * 1080 / fg.width)), Image.LANCZOS)
    top = 90
    mask = Image.new("L", fg.size, 255); md = ImageDraw.Draw(mask)
    for k in range(160):
        md.line([(0, fg.height - 1 - k), (fg.width, fg.height - 1 - k)], fill=int(255 * k / 160))
    canvas.paste(fg, (0, top), mask)
    canvas.save(img / "trio_v.jpg", quality=93)
    # map: Europe + India region of the PD locator map, labelled
    m = Image.open(img / "map.jpg").convert("RGB"); mw, mh = m.size
    reg = m.crop((int(mw * 0.40), int(mh * 0.10), int(mw * 0.77), int(mh * 0.68)))
    reg = reg.resize((1080, int(reg.height * 1080 / reg.width)), Image.LANCZOS)
    cv = Image.new("RGB", (1080, 1920), (255, 255, 255)); y0 = 760
    cv.paste(reg, (0, y0)); d = ImageDraw.Draw(cv)
    def lab(fx, fy, t, col):
        x = (fx - 0.40) / 0.37 * 1080; y = y0 + (fy - 0.10) / 0.58 * reg.height
        f = F(64); tw = f.getlength(t)
        d.rounded_rectangle([x - tw / 2 - 18, y - 46, x + tw / 2 + 18, y + 46], radius=10, fill=col)
        d.text((x, y), t, font=f, fill=WHITE, anchor="mm")
    lab(0.505, 0.20, "EU", (27, 110, 60)); lab(0.685, 0.62, "INDIA", ACC)
    cv.save(img / "map_v.jpg", quality=93)
    # Goyal: vertical crop centred on Piyush Goyal (left of frame in the EC photo)
    g = Image.open(img / "goyal.jpg").convert("RGB"); gw, gh = g.size
    g.crop((int(gw * 0.06), 0, int(gw * 0.06) + int(gh * 9 / 16), gh)).save(img / "goyal_v.jpg", quality=93)
    print("composed trio_v, map_v")

# ------------------------------------------------------------------ voice: local Kokoro af_heart @ 1.1
def voice(work, speed=1.1, v="af_heart"):
    from kokoro_onnx import Kokoro
    K = os.environ.get("KOKORO_DIR", "/workspace/tts/kokoro") + "/"
    k = Kokoro(K + "kokoro-v1.0.onnx", K + "voices-v1.0.bin")
    S = json.loads((work / "script.json").read_text()); (work / "vo").mkdir(exist_ok=True)
    for s in S["segments"]:
        a, sr = k.create(s.get("say", s["text"]), voice=v, speed=speed, lang="en-us")
        thr = 0.012; idx = np.where(np.abs(a) > thr)[0]
        lead = 0 if s["id"].startswith("hook") else int(0.03 * sr)
        a = a[max(0, idx[0] - lead): idx[-1] + int(0.06 * sr)]
        sf.write(work / "vo" / f"{s['id']}.wav", a, sr); print(s["id"], round(len(a) / sr, 2))

# ------------------------------------------------------------------ painters
def tcol(light, a=255): return (INK + (a,)) if light else (255, 255, 255, a)

def src_line(d, seg, light):
    if not seg.get("src"): return
    f = fit_font(seg["src"], MAXW + 40, 27, "body")
    spaced(d, (CX, seg.get("src_y", SRC_Y)), seg["src"], f, (40, 40, 40, 235) if light else (235, 235, 235, 230), track=2)

def hook_text(d, seg, lt):
    txt = seg["big"]; base = 118
    sc = 1 + 0.10 * (1 - ease(lt / 0.22))          # slam-in, but fully opaque from frame 0
    f0 = F(base); first, rest = txt.split(" ", 1)
    lines = [first] + wrap(rest, f0, MAXW + 40)
    f = F(int(base * sc)); lh = int(132 * sc)
    y0 = 1105 - (len(lines) - 1) * lh / 2
    bw = max(f.getlength(l) for l in lines)
    d.rounded_rectangle([CX - bw / 2 - 36, y0 - lh / 2 - 26, CX + bw / 2 + 36, y0 + (len(lines) - 0.5) * lh + 26], radius=18, fill=(0, 0, 0, 165))
    d.rectangle([CX - bw / 2 - 36, y0 - lh / 2 - 26, CX - bw / 2 - 24, y0 + (len(lines) - 0.5) * lh + 26], fill=ACC)
    for i, ln in enumerate(lines):
        y = y0 + i * lh; x = CX - f.getlength(ln) / 2
        for wd in ln.split(" "):
            col = ACC if norm(wd) in ("yet", "signed") else WHITE
            d.text((x, y), wd, font=f, fill=col + (255,), anchor="lm"); x += f.getlength(wd + " ")

def title(d, seg, lt, second, light):
    big = seg.get("big2") if second else seg.get("big"); sub = seg.get("sub2") if second else seg.get("sub")
    cy = seg.get("ty2", L.TITLE_Y) if second else seg.get("ty", L.TITLE_Y)
    lt0 = lt - (seg["_half"] if second else 0); a = ease(lt0 / 0.45)
    if big:
        f = fit_font(big, MAXW, 170)
        d.text((CX, cy - 30 + (1 - a) * 40), big, font=f, fill=tcol(light, int(250 * a)), anchor="mm")
    if sub:
        a2 = ease((lt0 - 0.2) / 0.45)
        spaced(d, (CX, cy + 85 * L.TXT), sub, fit_font(sub, MAXW, 42, "body"), tcol(light, int(235 * a2)), track=5)
        d.rectangle([CX - 60 * a2, cy + 120 * L.TXT, CX + 60 * a2, cy + 120 * L.TXT + 5], fill=ACC + (int(255 * a2),))

def quote(d, seg, lt):
    a = ease(lt / 0.4)
    d.text((CX, 990 - (1 - a) * 30), "“", font=F(240), fill=ACC + (int(255 * a),), anchor="mm")
    f = F(132); lines = wrap(seg["quote"], f, MAXW + 20); y = 1130
    for i, ln in enumerate(lines):
        ai = ease((lt - 0.1 - i * 0.18) / 0.45)
        d.text((CX, y + i * 140 + (1 - ai) * 25), ln, font=f, fill=(255, 255, 255, int(255 * ai)), anchor="mm")
    a3 = ease((lt - 0.5) / 0.5)
    fw = fit_font(seg["who"], MAXW, 32, "body"); yw = y + len(lines) * 140 - 20
    ww = sum(fw.getlength(c) for c in seg["who"]) + 3 * (len(seg["who"]) - 1)
    d.rounded_rectangle([CX - ww / 2 - 20, yw - 30, CX + ww / 2 + 20, yw + 30], radius=8, fill=ACC + (int(235 * a3),))
    spaced(d, (CX, yw), seg["who"], fw, (255, 255, 255, int(255 * a3)), track=3)

def word_t(words, w, default):
    for x in words:
        if norm(x[0]) == norm(w): return x[1]
    return default

def chip(d, txt, cy, col, k, size=58, tcolor=WHITE, cx=None):
    cx = CX if cx is None else cx
    f = F(int(size * (1.5 - 0.5 * k))); tw = f.getlength(txt)
    h = size * 0.85 * (1.5 - 0.5 * k)
    d.rounded_rectangle([cx - tw / 2 - 34, cy - h, cx + tw / 2 + 34, cy + h], radius=14, fill=col + (int(255 * k),))
    d.text((cx, cy), txt, font=f, fill=tcolor + (int(255 * k),), anchor="mm")

def count(d, seg, lt, words):
    k = ease(lt / 0.9); v = 60 + (seg["value"] - 60) * k
    d.text((CX, 720), f"{v:.1f}%", font=F(250), fill=(255, 255, 255, 255), anchor="mm")
    a2 = ease((lt - 0.2) / 0.45)
    spaced(d, (CX, 880), seg["sub"], fit_font(seg["sub"], MAXW, 34, "body"), (255, 255, 255, int(235 * a2)), track=3)
    tb = word_t(words, seg["badge_word"], 1.6) - 0.1
    if lt > tb: chip(d, seg["badge"], 1040, GREEN, ease((lt - tb) / 0.22), 62)

def car_icon(d, cx, cy, s, col):
    d.rounded_rectangle([cx - 110 * s, cy - 20 * s, cx + 110 * s, cy + 40 * s], radius=int(22 * s), fill=col)
    d.polygon([(cx - 70 * s, cy - 20 * s), (cx - 40 * s, cy - 70 * s), (cx + 45 * s, cy - 70 * s), (cx + 80 * s, cy - 20 * s)], fill=col)
    for ox in (-62, 62):
        d.ellipse([cx + ox * s - 28 * s, cy + 18 * s, cx + ox * s + 28 * s, cy + 74 * s], fill=col)
        d.ellipse([cx + ox * s - 12 * s, cy + 34 * s, cx + ox * s + 12 * s, cy + 58 * s], fill=BGG)

def bars(d, seg, lt, words):
    a = ease(lt / 0.4)
    spaced(d, (CX, 420), seg["title"], fit_font(seg["title"], MAXW, 40, "body"), ACC + (int(255 * a),), track=4)
    car_icon(d, CX, 545 - (1 - a) * 20, 0.9, INK + (int(255 * a),))
    base, top = 1180, 720; vmax = 115; xs = [CX - 190, CX + 190]; bw = 250
    d.line([(CX - 390, base), (CX + 390, base)], fill=INK + (150,), width=4)
    t2 = word_t(words, seg["bar_word"], 1.6) - 0.15
    for i, (lab, v, col, ts) in enumerate([("TODAY", 110, (95, 95, 95), 0.15), ("UNDER THE DEAL", 10, ACC, t2)]):
        k = ease((lt - ts) / 0.6)
        if k <= 0: continue
        h = (base - top) * v / vmax * k
        d.rectangle([xs[i] - bw / 2, base - h, xs[i] + bw / 2, base], fill=col + (255,))
        d.text((xs[i], base - h - 60), f"{v * k:.0f}%", font=F(96), fill=INK + (255,), anchor="mm")
        d.text((xs[i], base + 48), lab, font=fit_font(lab, 330, 36), fill=INK + (255,), anchor="mm")
    if lt > t2 + 0.5:
        chip(d, "PHASED IN", 900, INK, ease((lt - t2 - 0.5) / 0.25), 38, cx=xs[1])

def deals(d, seg, lt):
    a = ease(lt / 0.4)
    spaced(d, (CX, 430), seg["title"], fit_font(seg["title"], MAXW, 42, "body"), ACC + (int(255 * a),), track=4)
    for i, (c, dt) in enumerate(seg["deals"]):
        k = ease((lt - 0.1 - i * 0.32) / 0.4)
        if k <= 0: continue
        y = 600 + i * 190; x0 = CX - 380 - (1 - k) * 500; x1 = x0 + 760
        last = i == len(seg["deals"]) - 1
        d.rounded_rectangle([x0, y - 75, x1, y + 75], radius=16, fill=(ACC if last else WHITE) + (int(250 * k),))
        if not last: d.rectangle([x0, y - 75, x0 + 14, y + 75], fill=ACC + (int(255 * k),))
        tc = WHITE if last else INK
        d.text((x0 + 50, y), c, font=F(84), fill=tc + (int(255 * k),), anchor="lm")
        d.text((x1 - 40, y), dt, font=F(60), fill=((255, 255, 255) if last else ACC) + (int(255 * k),), anchor="rm")
    tt = seg["_dur"] - 1.25
    if lt > tt:
        k = ease((lt - tt) / 0.3)
        f = F(46); tw = f.getlength(seg["teaser"])
        d.text((CX, 1185), seg["teaser"], font=f, fill=(255, 255, 255, int(255 * k)), anchor="mm")

def stamp(d, seg, lt, words):
    k = ease((lt - 0.05) / 0.22)
    if k > 0:
        sc = 1.5 - 0.5 * k; f = F(int(104 * sc)); txt = seg["stamp"]; tw = f.getlength(txt)
        if tw > MAXW + 40: f = F(int(104 * sc * (MAXW + 40) / tw)); tw = f.getlength(txt)
        cy = 640
        d.rounded_rectangle([CX - tw / 2 - 36, cy - 90 * sc, CX + tw / 2 + 36, cy + 90 * sc], radius=18,
                            outline=RED + (int(255 * k),), width=int(10 * sc), fill=(0, 0, 0, int(140 * k)))
        d.text((CX, cy), txt, font=f, fill=RED + (int(255 * k),), anchor="mm")
        spaced(d, (CX, cy + 140), "APPROVAL STILL PENDING", F(38, "body"), (255, 255, 255, int(235 * k)), track=5)
    tc = word_t(words, seg["cal_word"], 1.6) - 0.15
    if lt > tc:
        k = ease((lt - tc) / 0.3); y = 1000 + (1 - k) * 40
        d.rounded_rectangle([CX - 300, y - 150, CX + 300, y + 150], radius=22, fill=(255, 255, 255, int(250 * k)))
        d.rounded_rectangle([CX - 300, y - 150, CX + 300, y - 70], radius=22, fill=AMBER + (int(255 * k),))
        d.rectangle([CX - 300, y - 100, CX + 300, y - 70], fill=AMBER + (int(255 * k),))
        d.text((CX, y - 110), "EXPECTED · FORECAST", font=F(38), fill=(255, 255, 255, int(255 * k)), anchor="mm")
        d.text((CX, y + 40), seg["cal"], font=F(120), fill=INK + (int(255 * k),), anchor="mm")

def caption(d, seg, words, lt, light):
    if seg.get("nocap") or not seg.get("caps"): return
    i = 0; cur = None
    for txt, key in seg["caps"]:
        n = len(txt.split()); ws = words[i:i + n]; i += n
        if ws and ws[0][1] - 0.05 <= lt <= ws[-1][2] + 0.25: cur = (ws, key)
    if not cur: return
    ws, key = cur
    f = F(54, "body"); s = " ".join(w[0] for w in ws)
    if f.getlength(s) > MAXW + 60: f = fit_font(s, MAXW + 60, 54, "body")
    tw = f.getlength(s); x0 = CX - tw / 2; y = L.CAP_Y
    d.rounded_rectangle([x0 - 24, y - 44, x0 + tw + 24, y + 42], radius=8, fill=(255, 255, 255, 240),
                        outline=(INK + (255,)) if light else None, width=3 if light else 0)
    x = x0; done = False
    for w, s0, e0 in ws:
        hit = (not done) and w == key
        if hit: done = True
        d.text((x, y), w, font=f, fill=ACC if hit else INK, anchor="lm"); x += f.getlength(w + " ")

def cta(d, t):
    T = L.TOTAL or 1; s, e = CTA[0] * T, CTA[1] * T
    if not (s <= t <= e): return
    k = ease((t - s) / 0.25) * ease((e - t) / 0.25)
    y = 300; f = fit_font(CTA_TXT, MAXW, 38, "head"); tw = f.getlength(CTA_TXT); dy = (1 - k) * -40
    d.rounded_rectangle([CX - tw / 2 - 34, y - 44 + dy, CX + tw / 2 + 34, y + 44 + dy], radius=44, fill=ACC + (int(245 * k),))
    d.text((CX, y + dy), CTA_TXT, font=f, fill=(255, 255, 255, int(255 * k)), anchor="mm")

# ------------------------------------------------------------------ segment renderer (replaces L.render_segment)
def render_segment(args):
    work, i, seg, start, dur, words, tl, out = args
    work = Path(work)
    if os.path.exists(out) and os.environ.get("RESUME"):   # audio-only re-mix: keep finished parts
        return out
    n = int(round(dur * FPS)); half = n // 2
    seg["_dur"] = dur; seg["_half"] = half / FPS
    bg = L.load_photo(work, seg["img"]) if seg.get("img") else None
    bg2 = L.load_photo(work, seg["img2"]) if seg.get("img2") else None
    dim = seg.get("dim", 0.6)
    flat = np.full((H, W, 3), BGG, np.float32) if seg.get("flat") == "light" else None
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for fi in range(n):
        lt = fi / FPS; t = start + lt
        second = bg2 is not None and fi >= half
        light = (second and seg.get("light2")) or flat is not None
        if flat is not None:
            a = flat.copy()
        else:
            if second:
                fr = L.kenburns(bg2, (fi - half) / max(1, n - half - 1), i * 7 + 5)
                xf = int(0.3 * FPS)
                if fi - half < xf:
                    fr = Image.blend(L.kenburns(bg, fi / max(1, n - 1), i * 7 + 3), fr, (fi - half) / xf)
                a = np.asarray(fr).astype(np.float32) * (1.0 if seg.get("light2") else L.vignette() * dim)
            else:
                fr = L.kenburns(bg, fi / max(1, n - 1), i * 7 + 3)
                a = L.darken(fr, dim)
        im = L.finish(a, t); d = ImageDraw.Draw(im, "RGBA")
        fx = seg.get("fx", "title")
        if fx == "hook": hook_text(d, seg, lt)
        elif fx == "title": title(d, seg, lt, second, light)
        elif fx == "quote": quote(d, seg, lt)
        elif fx == "count": count(d, seg, lt, words)
        elif fx == "bars": bars(d, seg, lt, words)
        elif fx == "deals": deals(d, seg, lt)
        elif fx == "stamp": stamp(d, seg, lt, words)
        src_line(d, seg, light)
        T = L.TOTAL or 1
        if not seg.get("nobug") and not (CTA[0] * T - 0.05 <= t <= CTA[1] * T + 0.05):
            fb = F(30); d.text((60, 270), "PARAVION", font=fb, fill=INK if light else WHITE, anchor="lm")
            d.text((60 + fb.getlength("PARAVION "), 270), "X", font=fb, fill=ACC, anchor="lm")
        d.rectangle([0, H - 8, W * t / L.TOTAL, H], fill=ACC)
        cta(d, t)
        caption(d, seg, words, lt, light)
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()
    return out
L.render_segment = render_segment

# ------------------------------------------------------------------ extra SFX: whoosh on mid-scene cuts, stamps on reveals
WORK = None
MUSIC_GAIN = 0.35
_ms = L.music_and_sfx
def music_and_sfx(total, marks):
    S = json.loads((WORK / "script.json").read_text()); wa = json.loads((WORK / "words.json").read_text())
    t = 0.0; extra = []
    for s in S["segments"]:
        info = sf.info(str(WORK / "vo" / f"{s['id']}.wav")); dur = info.frames / info.samplerate + L.PAD_AFTER
        ws = wa[s["id"]]["w"]
        def wt(w, dflt):
            for x in ws:
                if norm(x[0]) == norm(w): return x[1]
            return dflt
        if s.get("img2"): extra.append(("whoosh", t + int(round(dur * FPS)) // 2 / FPS - 0.15))
        if s.get("fx") == "count": extra += [("stamp", t + wt(s["badge_word"], 1.6) - 0.1)]
        if s.get("fx") == "bars": extra += [("stamp", t + 0.15), ("stamp", t + wt(s["bar_word"], 1.6) - 0.15)]
        if s.get("fx") == "deals": extra += [("stamp", t + 0.1 + k * 0.32) for k in range(3)]
        if s.get("fx") == "stamp": extra += [("stamp", t + 0.05), ("whoosh", t + wt(s["cal_word"], 1.6) - 0.3)]
        t += dur
    mus, sfx = _ms(total, list(marks) + extra)
    return mus * MUSIC_GAIN, sfx      # music ~19-20 dB under the voice once ducked (checklist: 18-24 dB)
L.music_and_sfx = music_and_sfx

# ------------------------------------------------------------------ thumbnail
def thumb(work):
    S = json.loads((work / "script.json").read_text()); seg = S["segments"][0]
    bg = L.load_photo(work, seg["img"]); fr = L.kenburns(bg, 0.0, 3)
    im = L.finish(L.darken(fr, seg.get("dim", 0.6)), 5.0, grain=False); d = ImageDraw.Draw(im, "RGBA")
    hook_text(d, seg, 5.0)
    fb = F(34); d.text((60, 270), "PARAVION", font=fb, fill=WHITE, anchor="lm"); d.text((60 + fb.getlength("PARAVION "), 270), "X", font=fb, fill=ACC, anchor="lm")
    im.save(work / "thumbnail.png"); print("thumbnail.png")

if __name__ == "__main__":
    work = Path(sys.argv[1]); WORK = work; step = sys.argv[2] if len(sys.argv) > 2 else "all"
    if step in ("compose", "all"): compose(work)
    if step in ("voice", "all"): voice(work)
    if step in ("render", "all"): L.main(str(work))
    if step in ("thumb", "all"): thumb(work)
