"""Kokoro voice (free local TTS), bm_george. python3 voice_kokoro.py <voice> <speed> [ids...]"""
import json, sys, os, re, soundfile as sf
from kokoro_onnx import Kokoro
K = "/workspace/tts/kokoro/"
k = Kokoro(K + "kokoro-v1.0.onnx", K + "voices-v1.0.bin")
voice, speed, only = sys.argv[1], float(sys.argv[2]), sys.argv[3:]
S = json.load(open("script.json"))
SAY = {"PARAVION X": "Para-veeon Ex", "Soai": "So-eye", "Deisseroth": "Dice-er-roth", "Hegemann": "Hay-geh-mahn", "Halzen": "Hahl-zen",
       "Sanremo": "San Remo", "Pillay": "Pill-eye", "Ludvig": "Lood-vig", "Gustaf": "Gustav", "kilometre": "kilometer", "realised": "realized",
       "channelrhodopsin": "channel-rho-dopsin", "Kagan": "Kah-gahn", "Keynesian": "Kaynzian", "Kenso": "Ken-so", "apartheid": "apart-ate"}
os.makedirs("vo", exist_ok=True)
for s in S["segments"]:
    if only and s["id"] not in only: continue
    t = s["text"]
    for a, b in SAY.items(): t = re.sub(r"(?<![\w'])%s(?![\w'])" % re.escape(a), b, t)
    a, sr = k.create(t, voice=voice, speed=speed, lang="en-gb" if voice.startswith("b") else "en-us")
    sf.write(f"vo/{s['id']}.wav", a, sr); print(s["id"], round(len(a) / sr, 1), round(len(s["text"].split()) / (len(a) / sr) * 60), "wpm", flush=True)
