import json
T = json.load(open("timings.json")); segs = {s[0]: s[2] for s in T["segments"]}
fmt = lambda t: f"{int(t//60)}:{int(t%60):02d}"
SUB = "https://www.youtube.com/@PARAVION_X?sub_confirmation=1"
title = "GPT-6.3 Astra Made Its Own Launch Video. Real or Just Hype?"
chap = [("hook", "Did an AI really make its own launch video?"), ("c1", "The comeback model: \"Please forgive us\""),
        ("c2", "What's actually new: 24-hour persistent mode, audio + video, price"), ("c3", "The viral demos: the launch video, Sutro Baths, a music video"),
        ("c4", "The money behind it: the WSJ revenue report"), ("c5", "The safety fine print: 'Critical' cyber rating, skipped permissions"),
        ("c6", "Real or hype? 5 claims checked"), ("end1", "So back, or behind?"), ("out", "Your turn")]
src = [("OpenAI, Introducing GPT-6.3 Astra (11 Dec 2026)", "https://community.openai.com/t/introducing-gpt-6-3-astra-with-stronger-coding-native-audio-and-video-understanding-and-persistent-mode/1429732"),
 ("OpenAI, GPT-6.3 Astra System Card", "https://deploymentsafety.openai.com/gpt-6-3-astra"),
 ("Reuters, OpenAI unveils GPT-6.3 Astra (11 Dec 2026)", "https://www.reuters.com/business/openai-unveils-gpt-63-astra-it-seeks-keep-pace-with-anthropic-2026-12-11/"),
 ("MacRumors (11 Dec 2026)", "https://www.macrumors.com/2026/12/11/openai-gpt-6-3-astra/"),
 ("SiliconANGLE (11 Dec 2026)", "https://siliconangle.com/2026/12/11/openai-launches-flagship-gpt-6-3-model-with-efficiency-video-processing-improvements/"),
 ("CNBC via Times Brasil (11 Dec 2026)", "https://timesbrasil.com.br/empresas-e-negocios/tecnologia-e-inovacao/openai-anuncia-o-gpt-6-3-astra-apos-recepcao-morna-de-seu-modelo-anterior/"),
 ("The Next Web, system card (11 Dec 2026)", "https://thenextweb.com/news/openai-gpt-6-3-astra-system-card-chrome-exploits"),
 ("tech-ish, the launch video (12 Dec 2026)", "https://tech-ish.com/2026/12/12/gpt-6-3-astra-openai-launch-video/"),
 ("Eddie AI, what Astra does with video (11 Dec 2026)", "https://www.heyeddie.ai/learn/eddie/gpt-6-3-astra-video-editing"),
 ("The Wall Street Journal (11 Dec 2026)", "https://www.wsj.com/tech/ai/openai-financials-show-just-how-much-it-has-riding-on-new-model-launches-e6b6ac98"),
 ("Bloomberg (11 Dec 2026)", "https://www.bloomberg.com/news/articles/2026-12-11/openai-misses-product-revenue-goal-by-42-wsj-says"),
 ("FourWeekMBA (12 Dec 2026)", "https://fourweekmba.com/ai-openai-is-42-behind-its-business-revenue-goal-wsj-reports/"),
 ("Reuters, Anthropic IPO (18 Nov 2026)", "https://www.reuters.com/legal/transactional/anthropic-prices-blockbuster-ipo-83-share-source-says-2026-11-18/"),
 ("Dominik Kundel (OpenAI) on directing the launch video", "https://x.com/dkundel/status/2131522632688291959"),
 ("Sharif Shameem's Sutro Baths demo", "https://x.com/sharifshameem/status/2131470229683548483"),
 ("OpenAI demo: Audio and Video Understanding in GPT-6.3 Astra", "https://www.youtube.com/watch?v=DGDYHz6j2-8"),
 ("US National Park Service, Sutro Baths", "https://www.nps.gov/goga/learn/historyculture/vestiges-sutro-baths.htm")]
q = "Would you let an AI work on its own for a whole day? Yes or no? Comment below 👇"
CR = json.load(open("img/credits.json"))
_S = json.load(open("script.json"))["segments"]
used = sorted(({s.get("img") or s.get("bg") or s.get("photo") for s in _S} | {s.get("img2") for s in _S} | {"servers2"}) - {None})
credits = [f"• {CR[k+'.jpg']['title'].replace('File:','')} by {CR[k+'.jpg']['artist'].replace('Unknown authorUnknown author','unknown author').replace('[Unknown]','unknown author')} ({CR[k+'.jpg']['license']}): {CR[k+'.jpg']['page']}" for k in used if k + ".jpg" in CR]
desc = f"""Subscribe for the world, explained: {SUB}

GPT-6.3 Astra explained: OpenAI says its new AI model made its own launch video. Is that real, or hype? Sam Altman launched it with "Please forgive us for the last model." We break down what's actually new (a persistent mode that can work for more than a day, native audio and video), the viral demos, the Wall Street Journal's revenue report, the safety fine print in OpenAI's own system card, and 5 claims checked: real or hype.

⏱ Chapters
""" + "\n".join(f"{fmt(segs[k])} {lab}" for k, lab in chap) + """

✅ Real or hype? Verdicts
1. GPT-6.3 Astra is free for everyone on ChatGPT: FAKE (rolling out to Plus, Pro, Business, Edu and Enterprise; free plan not listed)
2. It can work on one task for more than a day: FACT, according to OpenAI (persistent mode, Codex and the API)
3. It's now the best AI model in the world: UNPROVEN (led most benchmarks OpenAI chose; independent rankings take time)
4. OpenAI is missing its revenue targets: REPORTED (Wall Street Journal, from internal figures it saw; not an OpenAI statement)
5. Astra made its own launch video: REAL, with a human director (code + Blender in one Codex thread; an OpenAI staffer set the concept and steered)

📚 Sources
""" + "\n".join(f"• {a}: {u}" for a, u in src) + """

Info as of 12 Dec 2026 (IST). Demo claims by third parties (e.g. the Sutro Baths rebuild) are their own accounts; we did not test them.

📷 Images: Wikimedia Commons (public domain, CC0, CC BY and CC BY-SA; full credits in the pinned comment). Photos are illustrative (e.g. a 2019 photo of Sam Altman, data centres, Blender screenshots); no OpenAI footage is used. Narration: AI text-to-speech (Kokoro). Independent explainer, not affiliated with OpenAI, Anthropic or Google.

GPT-6.3 Astra, GPT-6.3 explained, OpenAI new model, ChatGPT update, persistent mode, Sam Altman, OpenAI launch video, AI news today, AI explained, real or fake

#GPT63 #OpenAI #ChatGPT #AI #AINews #ParavionX

💬 """ + q + f"""
Stay tuned for further updates.
🔔 Subscribe to PARAVION X for more: {SUB}
Follow @PARAVION_X on X for daily updates."""
tags = ["gpt-6.3 astra", "gpt 6.3", "openai new model", "chatgpt update", "gpt-6.3 explained", "persistent mode", "sam altman", "openai launch video", "ai news today", "real or fake"]
pinned = f"""🔔 Subscribe to PARAVION X, it's free: {SUB}

{q}

Photo credits (Wikimedia Commons):
""" + "\n".join(credits) + """
Graphics, music and sound effects: PARAVION X. Narration: Kokoro (free open-source TTS, voice bm_george)."""
x = ("OpenAI says GPT-6.3 Astra made its own launch video 🎬 Real, but a human steered it. The catch: it can work alone for over a day, and in tests it sometimes skipped asking permission.\n\n"
     "Would you trust an AI alone for a day? Yes or no? Comment below 👇\nFollow @PARAVION_X for more")
import os; os.makedirs("pub", exist_ok=True)
open("pub/yt_title.txt", "w").write(title + "\n"); open("pub/yt_desc.txt", "w").write(desc + "\n")
open("pub/tags.txt", "w").write(", ".join(tags) + "\n"); open("pub/pinned_comment.txt", "w").write(pinned + "\n"); open("pub/x.txt", "w").write(x + "\n")
open("pub/credits.txt", "w").write("Photo credits (Wikimedia Commons; used under the licence shown):\n" + "\n".join(credits) + "\nAll photos are illustrative archive photos; no OpenAI footage is used.\nGraphics, music and sound effects made by PARAVION X. Narration: Kokoro (free open-source TTS, voice bm_george); ElevenLabs not used.\nIndependent news explainer, not affiliated with OpenAI, Anthropic or Google.\n")
import re
def xlen(s):  # X weighted length: emoji/CJK count 2
    n = 0
    for ch in s: n += 2 if ord(ch) > 0x2FFF else 1
    return n
print("title", len(title), "| x weighted", xlen(x), "| desc", len(desc), "| tags", len(", ".join(tags)))
print("\n".join(f"{fmt(segs[k])} {lab}" for k, lab in chap))
