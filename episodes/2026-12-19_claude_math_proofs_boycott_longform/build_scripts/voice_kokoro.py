"""Kokoro bm_george narration per segment -> vo/<id>.wav. Brand spoken as 'Para-veeon Ex'. python3 voice_kokoro.py [ids...]"""
import json, sys, os, re, soundfile as sf
from kokoro_onnx import Kokoro
K = "/workspace/tts/kokoro/"
k = Kokoro(K + "kokoro-v1.0.onnx", K + "voices-v1.0.bin")
voice, speed, only = "bm_george", 1.0, sys.argv[1:]
S = json.load(open("script.json"))
SAY = {"PARAVION X": "Para-veeon Ex", "A.I.": "A.I.", "Lozano-Robledo": "Lozano Robledo",
       "Álvaro": "Alvaro", "Vojta's": "Voyta's", "Lean": "Lean", "Sernau": "Sernow", "Klagsbrun": "Klags-broon",
       "Pérez-Marco": "Perez Marco", "Elkies": "El-kees", "X.": "X.", "Matchett": "Matchet"}
os.makedirs("vo", exist_ok=True)
log = {}
for s in S["segments"]:
    if only and s["id"] not in only: continue
    t = s["text"]
    for a, b in SAY.items(): t = re.sub(r"(?<![\w'])%s(?![\w'])" % re.escape(a), b, t)
    log[s["id"]] = t
    a, sr = k.create(t, voice=voice, speed=speed, lang="en-gb")
    sf.write(f"vo/{s['id']}.wav", a, sr); print(s["id"], round(len(a) / sr, 1), flush=True)
json.dump(log, open("vo_text.json", "w"), ensure_ascii=False, indent=1)
