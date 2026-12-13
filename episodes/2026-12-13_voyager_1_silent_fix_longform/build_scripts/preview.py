import sys, json
sys.argv = [sys.argv[0]] + sys.argv[1:]
import render_ep as R
L = R.L
from pathlib import Path
from PIL import Image, ImageDraw
work = Path("/workspace/paravion/longform_voyager")
S = json.load(open("script.json"))["segments"]
L.TOTAL = 456
def frame(seg, lt, dur=8.0):
    k = seg["kind"]
    if k == "intro": return R.intro_card(work, seg, lt, dur)
    if k == "outro": return R.outro_card(work, seg, lt, dur, [("stay", 5, 5.3), ("subscribe", 7, 7.4)])
    name = seg.get("img") or seg.get("bg")
    bg = L.load_photo(work, name, blur=k in ("quote", "chapter", "verdict"))
    dim = {"photo": 0.78, "quote": 0.45, "chapter": 0.40, "verdict": 0.32}[k]
    if k == "photo" and seg.get("big"): dim = 0.6
    im = L.finish(L.darken(L.kenburns(bg, 0.5, 3), dim), lt); d = ImageDraw.Draw(im, "RGBA")
    seg["_tv"] = 1.0
    if k == "photo": L.big_title(d, seg, lt)
    elif k == "quote": L.quote_card(d, seg, lt)
    elif k == "chapter": L.chapter_card(d, seg, lt)
    elif k == "verdict": L.verdict_card(d, seg, lt)
    L.letterbox(d); L.bug(d); return im
for sid, lt in [("hook", 0.0), ("hook", 1.0), ("n01", 3.5), ("a03", 3), ("q01", 3), ("b02", 3), ("c03", 3), ("d03", 2.0), ("d01", 3), ("v2", 4), ("v4", 4), ("out", 8), ("c5", 2), ("e02", 3), ("end1", 3)]:
    seg = next(s for s in S if s["id"] == sid)
    frame(dict(seg), lt).save(f"qa/frames/p_{sid}_{lt}.jpg", quality=85)
print("ok")
