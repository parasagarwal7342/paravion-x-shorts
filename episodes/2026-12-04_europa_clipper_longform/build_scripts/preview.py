import sys, json
sys.argv = [sys.argv[0]] + sys.argv[1:]
import render_ep as R
L = R.L
from pathlib import Path
from PIL import Image, ImageDraw
work = Path("/workspace/paravion/longform_europa")
S = json.load(open(work / "script.json")); segs = {s["id"]: s for s in S["segments"]}
L.TOTAL = 485
def frame(sid, lt, dur=12):
    seg = segs[sid]; kind = seg["kind"]
    words = [(w, 0.5 + i * 0.35, 0.8 + i * 0.35) for i, w in enumerate(seg["text"].split())]
    if kind == "intro": return L.intro_card(work, seg, lt, dur)
    if kind == "outro": return L.outro_card(work, seg, lt, dur, words)
    name = seg.get("img") or seg.get("bg")
    bg = L.load_photo(work, name, blur=kind in ("quote", "chapter", "verdict", "chart"))
    dim = {"photo": 0.78, "quote": 0.45, "chapter": 0.40, "timeline": 0.42, "verdict": 0.32}.get(kind, 1)
    if kind == "photo" and seg.get("big"): dim = 0.6
    if kind == "verdict": seg["_tv"] = 2.0
    im = L.finish(L.darken(L.kenburns(bg, lt / dur, 3), dim), lt); d = ImageDraw.Draw(im, "RGBA")
    if kind == "photo": L.big_title(d, seg, lt)
    elif kind == "quote": L.quote_card(d, seg, lt)
    elif kind == "chapter": L.chapter_card(d, seg, lt)
    elif kind == "timeline": L.timeline_card(d, seg, lt, S["timeline"])
    elif kind == "verdict": L.verdict_card(d, seg, lt)
    L.letterbox(d); L.bug(d)
    if kind not in ("chapter",): L.caption(d, words, lt)
    return im
shots = [("hook", 0.0), ("i01", 3.5), ("a01", 3), ("n03", 2.0), ("q01", 3), ("c3", 2), ("v2", 4), ("v5", 4), ("t3", 3), ("m01", 3), ("out", 9), ("o05", 3)]
ims = [frame(s, t).resize((640, 360)) for s, t in shots]
G = Image.new("RGB", (640 * 3, 360 * 4))
for i, im in enumerate(ims): G.paste(im, ((i % 3) * 640, (i // 3) * 360))
G.save("/tmp/preview.jpg", quality=88)
frame("hook", 0.0).save("/tmp/hook0.png"); frame("out", 9).save("/tmp/outro.png")
