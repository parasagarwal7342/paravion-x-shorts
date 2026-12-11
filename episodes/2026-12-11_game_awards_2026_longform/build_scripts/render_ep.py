"""Render this episode with the repo's cinematic long-form renderer (longform.py) plus episode patches:
frame-1 hook (no fade), source credit on fact screens, fact counter on verdicts, mid-video subscribe pop-up,
exact welcome-intro card, and 'stay tuned / follow' lines on the outro.  python3 render_ep.py [pad]"""
import sys
sys.path.insert(0, "/workspace/paravion/factcheck")
import multiprocessing as mp
mp.set_start_method("fork", force=True)
import longform as L
sys.path.insert(0, "/workspace/paravion/longform_tga"); import fastconv
np_mod = __import__("numpy"); np_mod.convolve = fastconv.fast_convolve
from PIL import Image, ImageDraw

_big, _ver, _tl, _out = L.big_title, L.verdict_card, L.timeline_card, L.outro_card
W, H, BAR, ACC, INK, WHITE = L.W, L.H, L.BAR, L.ACC, L.INK, L.WHITE

def src(d, seg):
    if seg.get("src"):
        f = L.fit_font(seg["src"], 900, 22, "body")
        d.text((W - 60, BAR + 34), seg["src"], font=f, fill=(225, 225, 225, 235), anchor="rm")

def cta(d, seg, lt):
    if not seg.get("cta"): return
    t0, t1 = 0.8, 5.5
    if not (t0 <= lt <= t1): return
    k = L.ease((lt - t0) / 0.25) * (1 - L.ease((lt - (t1 - 0.3)) / 0.3))
    sc = 0.6 + 0.4 * L.ease((lt - t0) / 0.2)
    f = L.F(int(38 * sc)); f2 = L.F(int(24 * sc), "body")
    a, b = "SUBSCRIBE", "A new real-or-fake explainer every day"
    wv = max(f.getlength(a), f2.getlength(b)) + 70
    x1 = W - 70; x0 = x1 - wv; y0 = BAR + 80
    d.rounded_rectangle([x0, y0, x1, y0 + 118 * sc], radius=16, fill=(204, 0, 0, int(240 * k)))
    d.text(((x0 + x1) / 2, y0 + 42 * sc), a, font=f, fill=(255, 255, 255, int(255 * k)), anchor="mm")
    d.text(((x0 + x1) / 2, y0 + 88 * sc), b, font=f2, fill=(255, 255, 255, int(255 * k)), anchor="mm")

def big_title(d, seg, lt, cy=None):
    if seg.get("hook"):
        # frame 1 fully opaque; slam-in scale on the headline (no fade)
        cy = H / 2
        k = L.ease(lt / 0.35); sc = 1.25 - 0.25 * k
        f = L.fit_font(seg["big"], W - 300, int(170 * sc))
        d.text((W / 2, cy - 30), seg["big"], font=f, fill=(255, 255, 255, 255), anchor="mm")
        L.spaced(d, (W / 2, cy + 85), seg["sub"], L.fit_font(seg["sub"], W - 120, 30, "body"), (255, 255, 255, 255), track=5)
        d.rectangle([W / 2 - 60, cy + 120, W / 2 + 60, cy + 124], fill=ACC)
    else:
        _big(d, seg, lt, cy)
    src(d, seg); cta(d, seg, lt)

def verdict_card(d, seg, lt):
    _ver(d, seg, lt)
    if seg.get("counter"):
        f = L.F(44); t = "CLAIM " + seg["counter"]
        d.rounded_rectangle([W - 60 - f.getlength(t) - 40, BAR + 40, W - 60, BAR + 110], radius=10, fill=ACC)
        d.text((W - 80, BAR + 75), t, font=f, fill=WHITE, anchor="rm")

def timeline_card(d, seg, lt, tl):
    _tl(d, seg, lt, tl); src(d, seg)

def intro_card(work, seg, lt, dur):
    im = Image.new("RGB", (W, H), L.BGG)
    a = L.ease(lt / 0.5)
    im = L.faint_x(im, (W - 260, H / 2 + 60), 28); d = ImageDraw.Draw(im, "RGBA")
    lg = L.logo_img(220); im.paste(lg, (int(W / 2 - 110), int(230 - (1 - a) * 30)), lg)
    f = L.F(84)
    d.text((W / 2, 560), "Welcome to", font=L.F(44, "body"), fill=INK + (int(255 * a),), anchor="mm")
    tw = f.getlength("PARAVION X"); x = W / 2 - tw / 2
    d.text((x, 650), "PARAVION ", font=f, fill=INK + (int(255 * a),), anchor="lm")
    d.text((x + f.getlength("PARAVION "), 650), "X", font=f, fill=ACC + (int(255 * a),), anchor="lm")
    a2 = L.ease((lt - 1.4) / 0.4)
    k = 0.5 + 0.5 * L.ease((lt - 1.4) / 0.25)
    fp = L.F(int(46 * k)); t = "Daily world updates"
    pw = fp.getlength(t) / 2 + 40
    d.rounded_rectangle([W / 2 - pw, 745 - 38 * k, W / 2 + pw, 745 + 38 * k], radius=12, fill=INK + (int(255 * a2),))
    d.text((W / 2, 745), t, font=fp, fill=(255, 255, 255, int(255 * a2)), anchor="mm")
    a3 = L.ease((lt - 2.4) / 0.4)
    fr = L.F(64); t1, t2 = "Real ", "or fake?"
    x = W / 2 - fr.getlength(t1 + t2) / 2
    d.text((x, 870), t1, font=fr, fill=L.GREEN + (int(255 * a3),), anchor="lm")
    d.text((x + fr.getlength(t1), 870), t2, font=fr, fill=L.RED + (int(255 * a3),), anchor="lm")
    d.rectangle([0, 0, W * L.clamp(lt / dur), 10], fill=ACC)
    return im

def outro_card(work, seg, lt, dur, words):
    im = _out(work, seg, lt, dur, words); d = ImageDraw.Draw(im, "RGBA")
    ts = next((w[1] for w in words if L.norm(w[0]) == "stay"), dur - 3.5)
    k = L.ease((lt - ts) / 0.35)
    if k > 0:
        d.text((1200, 1000), "Stay tuned for further updates  ·  Follow @PARAVION_X", font=L.F(30, "body"), fill=INK + (int(255 * k),), anchor="mm")
    return im

# subscribe end card: extra red subscribe panel above the photo (top-left); outro held ~20 s for YouTube end-screen elements
_outro_prev = outro_card
def outro_card(work, seg, lt, dur, words):
    im = _outro_prev(work, seg, lt, dur, words); d = ImageDraw.Draw(im, "RGBA")
    k = L.ease((lt - 1.0) / 0.4)
    if k > 0:
        cx = 220 + 215
        x0, y0, x1, y1 = cx - 250, 112, cx + 250, 192
        d.rounded_rectangle([x0, y0, x1, y1], radius=40, fill=(204, 0, 0, int(250 * k)))
        d.text((cx, y0 + 28), "SUBSCRIBE  ·  IT'S FREE", font=L.F(34), fill=(255, 255, 255, int(255 * k)), anchor="mm")
        d.text((cx, y0 + 60), "youtube.com/@PARAVION_X", font=L.F(22, "body"), fill=(255, 255, 255, int(255 * k)), anchor="mm")
    return im

L.big_title, L.verdict_card, L.timeline_card, L.intro_card, L.outro_card = big_title, verdict_card, timeline_card, intro_card, outro_card
if __name__ == "__main__":
    _rs = L.render_segment
    def render_segment(args):
        # outro: hold the end card ~8 s longer (subscribe end screen, ~20 s total)
        if args[2]["kind"] == "outro":
            args = list(args); args[4] = args[4] + 8.0
        return _rs(args)
    L.render_segment = render_segment
    L.PAD_AFTER = float(sys.argv[1]) if len(sys.argv) > 1 else 0.45
    L.main("/workspace/paravion/longform_tga")
