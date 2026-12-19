"""Trim internal pauses longer than 0.4 s down to 0.35 s, trim leading/trailing silence to 0.08 s. Originals kept in vo_raw/."""
import shutil
from pathlib import Path
import numpy as np, soundfile as sf
EP = Path("."); MAXP, KEEP, EDGE = 0.40, 0.35, 0.08
raw = EP / "vo_raw"
if not raw.exists(): shutil.copytree(EP / "vo", raw)
tot = 0; worst = 0
for f in sorted(raw.glob("*.wav")):
    a, sr = sf.read(f, dtype="float32")
    win = int(0.02 * sr); e = np.sqrt(np.convolve(a ** 2, np.ones(win) / win, "same"))
    quiet = e < 0.012
    idx = np.where(~quiet)[0]; s_ = max(0, idx[0] - int(EDGE * sr)); e_ = min(len(a), idx[-1] + int(EDGE * sr))
    a = a[s_:e_]; quiet = quiet[s_:e_]
    out = []; i = 0; n = len(a)
    while i < n:
        j = i
        while j < n and quiet[j] == quiet[i]: j += 1
        if quiet[i] and (j - i) > MAXP * sr:
            kk = int(KEEP * sr); out.append(a[i:i + kk // 2]); out.append(a[j - kk // 2:j])
        else: out.append(a[i:j])
        i = j
    b = np.concatenate(out); sf.write(EP / "vo" / f.name, b, sr); tot += len(b) / sr
    print(f.stem, round(len(sf.read(f)[0]) / sr, 2), "->", round(len(b) / sr, 2))
print("total", round(tot, 2))
