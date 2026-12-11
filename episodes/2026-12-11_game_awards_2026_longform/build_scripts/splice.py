import sys, subprocess, json
sys.path.insert(0, "/workspace/paravion/longform_tga"); import fastconv
import numpy as np, soundfile as sf
sys.path.insert(0, "/workspace/paravion/factcheck"); import longform as L
W = "/workspace/paravion/longform_tga/"
SR = 48000
def load(path, stream_args=[]):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path] + stream_args + ["-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
full = load(W + "mix_ext.wav")   # full mix incl. extended outro music bed
T = 125.366667  # boundary between parts 09 (b01) and 10 (b02)
cut = int(round(T * SR))
nd = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", W + "nudge/nudge.mp4"], capture_output=True, text=True).stdout)
nn = int(round(nd * SR))
# music + sfx bed for the insert
total = 300
mus, sfx = L.music_and_sfx(total, [("whoosh", 0.1)])
bed = (mus + sfx)
off = int(200 * SR)
bedseg = np.stack([bed[off:off + nn]] * 2, 1).astype(np.float32)
# level-match to surrounding music: measure quiet tail before cut
tail = full[cut - int(0.3 * SR):cut]
ref = np.sqrt((tail ** 2).mean()); cur = np.sqrt((bedseg ** 2).mean())
bedseg *= (ref / max(cur, 1e-6)) * 0.9
nv = load(W + "nudge/nudge.wav")
s0 = int(0.35 * SR)
bedseg[s0:s0 + len(nv)] += nv[: nn - s0]
# short crossfades at joins (audio)
xf = int(0.08 * SR)
a = full[:cut].copy(); b = full[cut:].copy()
ramp = np.linspace(0, 1, xf)[:, None]
bedseg[:xf] = bedseg[:xf] * ramp + a[-xf:] * (1 - ramp)
bedseg[-xf:] = bedseg[-xf:] * (1 - ramp) + b[:xf] * ramp
out = np.concatenate([a, bedseg, b])
sf.write(W + "nudge/mix_spliced.wav", out, SR)
print("insert dur", nn / SR, "total", len(out) / SR, "bed rms", cur, "ref rms", ref)
