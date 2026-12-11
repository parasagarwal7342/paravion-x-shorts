"""Kokoro voice (free local TTS), bm_george. python3 voice_kokoro.py <voice> <speed> [ids...]"""
import json, sys, os, re, soundfile as sf
from kokoro_onnx import Kokoro
K = "/workspace/tts/kokoro/"
k = Kokoro(K + "kokoro-v1.0.onnx", K + "voices-v1.0.bin")
voice, speed, only = sys.argv[1], float(sys.argv[2]), sys.argv[3:]
S = json.load(open("script.json"))
SAY = {"PARAVION X": "Para-veeon Ex", "Beenox": "Bee-nocks", "Beenoo": "Bee-noo", "Beenox": "Bee-nocks", "Saber": "Say-ber",
       "Nilfgaardian": "Nilf-gardian", "iShowSpeed": "Eye-show-speed", "Keighley": "Kee-lee", "Manni": "Manny", "Pokopia": "Po-koh-pia",
       "CD Projekt": "See Dee Projekt", "Beenox": "Bee-nocks", "mech": "meck"}
os.makedirs("vo", exist_ok=True)
for s in S["segments"]:
    if only and s["id"] not in only: continue
    t = s["text"]
    for a, b in SAY.items(): t = re.sub(r"(?<![\w'])%s(?![\w'])" % re.escape(a), b, t)
    a, sr = k.create(t, voice=voice, speed=speed, lang="en-gb" if voice.startswith("b") else "en-us")
    sf.write(f"vo/{s['id']}.wav", a, sr); print(s["id"], round(len(a) / sr, 1), round(len(s["text"].split()) / (len(a) / sr) * 60), "wpm", flush=True)
