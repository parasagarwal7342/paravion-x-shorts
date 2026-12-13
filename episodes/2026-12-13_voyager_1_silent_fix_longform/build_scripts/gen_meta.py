import json
T = json.load(open("timings.json")); segs = {s[0]: s[2] for s in T["segments"]}
fmt = lambda t: f"{int(t//60)}:{int(t%60):02d}"
SUB = "https://www.youtube.com/@PARAVION_X?sub_confirmation=1"
title = "Voyager 1 Went Silent. How Do You Fix It 16 Billion Miles Away?"
chap = [("hook", "How do you fix a computer 16 billion miles away?"), ("c1", "The silence: 24 days of an empty signal"),
        ("c2", "One light-day away: why every message takes 2 days"), ("c3", "A 49-year-old survivor: Jupiter, Saturn, the Pale Blue Dot"),
        ("c4", "The fight to stay alive: plutonium power and the \"Big Bang\""), ("c5", "The clue from 1981: how NASA fixed it"),
        ("c6", "Real or fake? 4 claims checked"), ("end1", "The journey that won't end"), ("out", "Your turn")]
src = [("NASA Science, Voyager 1 Sending Data to Earth Again (10 Dec 2026)", "https://science.nasa.gov/blogs/voyager/2026/12/10/nasas-voyager-1-sending-data-to-earth-again/"),
 ("Ars Technica, Voyager 1 stopped communicating, so NASA tried turning it off and on again (11 Dec 2026)", "https://arstechnica.com/space/2026/12/voyager-1-stopped-communicating-so-nasa-tried-turning-it-off-and-on-again/"),
 ("New Space Economy (12 Dec 2026)", "https://newspaceeconomy.ca/2026/12/12/voyager-1-engineering-telemetry-restored-december-2026/"),
 ("SpaceNews, Voyager 1 resumes sending data (11 Dec 2026)", "https://spacenews.com/voyager-1-resumes-sending-data/"),
 ("NASA JPL, Voyager 1 Makes History Reaching One Light-Day from Earth (19 Nov 2026)", "https://www.jpl.nasa.gov/news/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/"),
 ("Reuters, NASA probe achieves light-day milestone (19 Nov 2026)", "https://www.reuters.com/science/nasa-confirms-voyager-1-probes-light-day-distance-milestone-2026-11-19/"),
 ("Reuters (18 Nov 2026)", "https://www.reuters.com/science/nasa-voyager-1-probe-believed-have-reached-light-day-milestone-2026-11-18/"),
 ("Spaceflight Now (18 Nov 2026)", "https://spaceflightnow.com/2026/11/18/nasas-voyager-1-is-one-light-day-from-earth/"),
 ("PBS NewsHour / AP (19 Nov 2026)", "https://www.pbs.org/newshour/science/nasas-voyager-1-calls-earth-from-more-than-16-billion-miles-or-one-light-day-away"),
 ("NASA Science, Voyager 1 Conserves Power, Resolves Brief Communications Pause (29 Oct 2026)", "https://science.nasa.gov/blogs/voyager/2026/10/29/nasas-voyager-1-conserves-power-resolves-brief-communications-pause/"),
 ("Cult of Mac (30 Oct 2026)", "https://tech.cultofmac.com/news/voyager-1-signal-loss-power-swap"),
 ("ShiftDelete.Net (30 Oct 2026)", "https://shiftdelete.net/en/voyager-1-contact-restored"),
 ("NASA Science, NASA Shuts Off Instrument on Voyager 1 (17 Apr 2026)", "https://science.nasa.gov/blogs/voyager/2026/04/17/nasa-shuts-off-instrument-on-voyager-1-to-keep-spacecraft-operating/"),
 ("NASA Science, Engineers Pinpoint Cause of Voyager 1 Issue (4 Apr 2024)", "https://science.nasa.gov/blogs/voyager/2024/04/04/engineers-pinpoint-cause-of-voyager-1-issue-are-working-on-solution/"),
 ("CNN, Voyager 1 sends back science data after NASA fix (18 Jun 2024)", "https://www.cnn.com/2024/06/18/science/voyager-1-science-data-resumes-scn"),
 ("NASA Science, Voyager 1 Revives Backup Thrusters (14 May 2025)", "https://science.nasa.gov/blogs/voyager/2025/05/14/nasas-voyager-1-revives-backup-thrusters-before-command-pause/"),
 ("CNN, Voyager 1 thruster fix (14 May 2025)", "https://amp.cnn.com/cnn/2025/05/14/science/voyager-1-thruster-fix"),
 ("NASA, Voyager 1's Pale Blue Dot", "https://science.nasa.gov/mission/voyager/voyager-1s-pale-blue-dot/"),
 ("National Geographic, the Golden Records", "https://www.nationalgeographic.com/science/article/NASA-golden-records"),
 ("IFLScience, Voyager 1 and Gliese 445 (10 Sep 2025)", "https://www.iflscience.com/in-40000-years-voyager-1-will-have-a-close-encounter-with-gliese-445-80755")]
q = "Will Voyager 1 still be talking to us in 2030? Yes or no? Comment below 👇"
CR = json.load(open("img/credits.json"))
_S = json.load(open("script.json"))["segments"]
used = sorted(({s.get("img") or s.get("bg") or s.get("photo") for s in _S} | {s.get("img2") for s in _S} | {"milkyway", "earth"}) - {None})
nm = lambda a: a or "NASA"
credits = [f"• {CR[k+'.jpg']['title'].replace('File:','')} by {nm(CR[k+'.jpg']['artist'])} ({CR[k+'.jpg']['license']}): {CR[k+'.jpg']['page']}" for k in used if k + ".jpg" in CR]
desc = f"""Subscribe for the world, explained: {SUB}

Voyager 1 explained: NASA's Voyager 1 went silent for 24 days, 16 billion miles from Earth, then started sending data again on 8 December 2026. How do you fix a 49-year-old computer one light-day away? We break down what went wrong, why every message now takes two days, the long fight to keep Voyager alive, and the clue from 1981 that helped bring it back. Then: 4 claims checked, real or fake.

⏱ Chapters
""" + "\n".join(f"{fmt(segs[k])} {lab}" for k, lab in chap) + """

✅ Real or fake? Verdicts
1. Voyager 1 died in November: FAKE (its carrier signal never stopped)
2. NASA fixed it by turning it off and on again: PARTLY (a computer reset plus corrected "state vector" settings, found with help from 1981 records)
3. A message to Voyager 1 takes a whole day to arrive: FACT (one light-day away since 18 Nov 2026)
4. Voyager 1 will keep talking to us for decades: UNLIKELY (JPL told Reuters power savings could keep both Voyagers in contact for about 3 to 4 more years)

📚 Sources
""" + "\n".join(f"• {a}: {u}" for a, u in src) + """

Info as of 13 Dec 2026 (IST). Science data from Voyager 1 is still paused while NASA checks the spacecraft's health; the cause of the misconfigured settings is still under investigation.

📷 Images: NASA/JPL (public domain) and Wikimedia Commons (CC BY / CC BY-SA; full credits in the pinned comment). Spacecraft images are NASA artist's concepts. Narration: AI text-to-speech (Kokoro). Independent explainer, not affiliated with NASA or JPL.

Voyager 1, Voyager 1 explained, NASA Voyager news, Voyager 1 signal, one light-day, interstellar space, NASA news today, space news, science explained, real or fake

#Voyager1 #NASA #Space #SpaceNews #Science #ParavionX

💬 """ + q + f"""
Stay tuned for further updates.
🔔 Subscribe to PARAVION X for more: {SUB}
Follow @PARAVION_X on X for daily updates."""
tags = ["voyager 1", "voyager 1 explained", "nasa voyager", "voyager 1 signal", "voyager 1 news", "one light day", "interstellar space", "nasa news today", "space news", "real or fake"]
pinned = f"""🔔 Subscribe to PARAVION X, it's free: {SUB}

{q}

Image credits (NASA images are public domain; others via Wikimedia Commons):
""" + "\n".join(credits) + """
Graphics, music and sound effects: PARAVION X. Narration: Kokoro (free open-source TTS, voice bm_george)."""
x = ("Voyager 1 went silent for 24 days, 16 billion miles away 🛰️ Now it's talking again, and NASA's fix leaned on records from 1981. Every command takes a full day to arrive.\n\n"
     "Will it still be talking to us in 2030? Yes or no? Comment below 👇\nFollow @PARAVION_X for more")
import os; os.makedirs("pub", exist_ok=True)
open("pub/yt_title.txt", "w").write(title + "\n"); open("pub/yt_desc.txt", "w").write(desc + "\n")
open("pub/tags.txt", "w").write(", ".join(tags) + "\n"); open("pub/pinned_comment.txt", "w").write(pinned + "\n"); open("pub/x.txt", "w").write(x + "\n")
open("pub/credits.txt", "w").write("Image credits (used under the licence shown):\n" + "\n".join(credits) + "\nSpacecraft images are NASA/JPL artist's concepts; other photos are archive/illustrative.\nGraphics, music and sound effects made by PARAVION X. Narration: Kokoro (free open-source TTS, voice bm_george); ElevenLabs not used.\nIndependent news explainer, not affiliated with NASA or JPL.\n")
def xlen(s):
    n = 0
    for ch in s: n += 2 if ord(ch) > 0x2FFF else 1
    return n
print("title", len(title), "| x weighted", xlen(x), "| desc", len(desc), "| tags", len(", ".join(tags)))
print("\n".join(f"{fmt(segs[k])} {lab}" for k, lab in chap))
