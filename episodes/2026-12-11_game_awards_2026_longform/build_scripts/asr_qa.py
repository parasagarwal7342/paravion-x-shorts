import json, re, difflib, sys, numpy as np, subprocess
from faster_whisper import WhisperModel
src = sys.argv[1]; script = sys.argv[2]; out = sys.argv[3]
a = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
a = np.frombuffer(a, np.float32)
m = WhisperModel("small.en", compute_type="int8")
segs, _ = m.transcribe(a, word_timestamps=False, vad_filter=True, condition_on_previous_text=False)
hyp = " ".join(s.text for s in segs)
ref = " ".join(s["text"] for s in json.load(open(script))["segments"])
n = lambda t: [re.sub(r"[^a-z0-9]", "", w.lower()) for w in t.split() if re.sub(r"[^a-z0-9]", "", w.lower())]
R, Hh = n(ref), n(hyp)
sm = difflib.SequenceMatcher(None, R, Hh, autojunk=False)
mis = [(" ".join(R[i1:i2]), " ".join(Hh[j1:j2])) for t, i1, i2, j1, j2 in sm.get_opcodes() if t != "equal"]
open(out, "w").write(f"match ratio {sm.ratio():.3f}\nref words {len(R)} hyp words {len(Hh)}\n\nMISMATCHES:\n" + "\n".join(f"- {a!r} -> {b!r}" for a, b in mis) + "\n\nTRANSCRIPT:\n" + hyp)
print(f"ratio {sm.ratio():.3f}, {len(mis)} mismatch spans")
