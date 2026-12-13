import json, soundfile as sf
S = json.load(open("script.json"))["segments"]; t = 0; out = []
for s in S:
    a = sf.info(f"vo/{s['id']}.wav").duration
    lead = {"chapter": 0.6, "intro": 0.5, "outro": 0.3}.get(s["kind"], 0.0)
    tail = {"chapter": 0.5, "intro": 0.6, "outro": 12.5, "verdict": 0.9, "chart": 0.6}.get(s["kind"], 0.45)
    out.append((s["id"], s["kind"], t, s.get("label", "")))
    t += lead + a + tail
json.dump({"segments": out, "total": t}, open("timings.json", "w"), indent=1)
for i, k, st, lab in out:
    if k == "chapter" or i in ("hook", "cta") or S[[x[0] for x in out].index(i)].get("cta"): print(f"{int(st//60)}:{int(st%60):02d}", i, lab)
print("total", round(t, 1), f"{int(t//60)}:{int(t%60):02d}")
