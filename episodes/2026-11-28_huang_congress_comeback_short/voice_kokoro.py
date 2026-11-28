"""Free Kokoro narration per segment (ElevenLabs free-tier credits too low for this Short).
Writes vo/<id>.wav for render_short.py. python3 voice_kokoro.py [voice] [speed]"""
import json, re, sys
from pathlib import Path
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
EP = Path(__file__).parent; K = "/workspace/tts/kokoro/"
voice = sys.argv[1] if len(sys.argv) > 1 else "bm_george"; speed = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
k = Kokoro(K + "kokoro-v1.0.onnx", K + "voices-v1.0.bin")
SAY = {"Paravion X": "Para-veeon Ex", "CEO": "C-E-O", "Nvidia's": "En-vidia's", "Nvidia": "En-vidia", "US": "U.S."}
S = json.loads((EP / "script.json").read_text())["segments"]; (EP / "vo").mkdir(exist_ok=True); SR = 44100; tot = 0
ONLY = set(sys.argv[3].split(",")) if len(sys.argv) > 3 else None  # e.g. intro,outro to re-voice just those
for s in S:
    if ONLY and s["id"] not in ONLY: continue
    t = s["text"]
    for a, b in SAY.items(): t = re.sub(r"(?<![\w-])%s(?![\w])" % re.escape(a), b, t)
    a, sr = k.create(t, voice=voice, speed=speed, lang="en-gb" if voice.startswith("b") else "en-us")
    a = np.interp(np.linspace(0, len(a) - 1, int(len(a) * SR / sr)), np.arange(len(a)), a).astype(np.float32)
    a = a / max(1e-6, np.abs(a).max()) * 0.9
    sf.write(EP / "vo" / f"{s['id']}.wav", a, SR); tot += len(a) / SR; print(s["id"], round(len(a) / SR, 2))
print("total", round(tot, 2), "voice", voice)
