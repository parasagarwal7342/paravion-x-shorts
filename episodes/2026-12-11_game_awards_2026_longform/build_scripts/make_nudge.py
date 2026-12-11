"""Insert clip (~5 s) around 2:08: on-screen + spoken subscribe nudge. Rendered separately, spliced after parts/09."""
import sys, subprocess
sys.path.insert(0, "/workspace/paravion/longform_tga"); sys.path.insert(0, "/workspace/paravion/factcheck")
import render_ep as R   # applies episode patches
L = R.L
from PIL import Image, ImageDraw
import soundfile as sf
from pathlib import Path
work = Path("/workspace/paravion/longform_tga")
a, sr = sf.read(work / "nudge/nudge.wav")
DUR = round((0.35 + len(a) / sr + 0.55) * 30) / 30
bg = L.load_photo(work, "tga_audience", blur=True)
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", "30",
                      "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", str(work / "nudge/nudge.mp4")], stdin=subprocess.PIPE)
W, H = 1920, 1080
for fi in range(int(round(DUR * 30))):
    lt = fi / 30
    im = L.finish(L.darken(L.kenburns(bg, fi / max(1, DUR * 30 - 1), 77), 0.45), 128 + lt)
    d = ImageDraw.Draw(im, "RGBA")
    k = L.ease(lt / 0.3)
    L.spaced(d, (W / 2, 300), "ENJOYING THIS?", L.F(46, "body"), L.ACC + (int(255 * k),), track=10)
    k2 = L.ease((lt - 0.15) / 0.3); sc = 1.15 - 0.15 * k2
    f = L.F(int(120 * sc)); t1, t2 = "SUBSCRIBE TO ", "PARAVION X"
    x = W / 2 - f.getlength(t1 + t2) / 2
    d.text((x, 450), t1, font=f, fill=(255, 255, 255, int(255 * k2)), anchor="lm")
    d.text((x + f.getlength(t1), 450), t2, font=f, fill=L.ACC + (int(255 * k2),), anchor="lm")
    k3 = L.ease((lt - 0.6) / 0.3)
    f3 = L.F(64); t = "IT'S FREE"
    tw = f3.getlength(t)
    d.rounded_rectangle([W / 2 - tw / 2 - 50, 600 - 55, W / 2 + tw / 2 + 50, 600 + 55], radius=16, fill=(204, 0, 0, int(245 * k3)))
    d.text((W / 2, 600), t, font=f3, fill=(255, 255, 255, int(255 * k3)), anchor="mm")
    L.letterbox(d); L.bug(d)
    d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([0, H - 6, W * (125.37 + lt) / 492.6, H], fill=L.ACC)
    if lt < 0.2: im = Image.blend(Image.new("RGB", (W, H)), im, lt / 0.2)
    elif DUR - lt < 0.2: im = Image.blend(Image.new("RGB", (W, H)), im, (DUR - lt) / 0.2)
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait()
print("dur", DUR)
