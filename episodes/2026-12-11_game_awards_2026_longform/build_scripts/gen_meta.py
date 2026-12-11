import json
T = json.load(open("timings_spliced.json")); segs = {s[0]: s[2] for s in T["segments"]}
fmt = lambda t: f"{int(t//60)}:{int(t%60):02d}"
SUB = "https://www.youtube.com/@PARAVION_X?sub_confirmation=1"
title = "GTA 6 Wins Game of the Year: Did It Sweep? Game Awards 2026 Explained"
chap = [("hook", "Did GTA 6 sweep? Game of the Year at The Game Awards 2026"), ("c1", "The night begins: opening show, how winners are picked"),
        ("c2", "GTA VI makes history: 8 trophies & a new record"), ("c3", "The other winners"),
        ("c4", "The biggest reveals: BioShock, Witcher 4, KOTOR remake & more"), ("c5", "Fake or Fact: 5 claims about the night checked"),
        ("end1", "One night, one record"), ("out", "Your turn")]
src = [("Variety, 10 Dec 2026, GTA VI breaks the Game Awards all-time record", "https://variety.com/2026/gaming/awards/gta-6-game-of-the-year-game-awards-2026-all-time-record-1236972111/"),
 ("Epic Games Store, The Game Awards 2026 full winners list", "https://store.epicgames.com/news/the-game-awards-2026-winners-nominees-list"),
 ("GameSpot, All The Game Awards 2026 winners", "https://www.gamespot.com/articles/the-game-awards-2026-winners-nominees/"),
 ("NPR, The Game Awards: all 2026 winners and nominees", "https://www.npr.org/2026/12/10/g-s1-158848/game-awards-2026-winners-nominees"),
 ("IGN, The Weeknd opens The Game Awards 2026", "https://www.ign.com/articles/the-weeknd-opens-the-game-awards-2026-with-spoilery-gta-6-performance"),
 ("IGN, Manni L. Perez wins Best Performance", "https://www.ign.com/articles/manni-l-perez-wins-best-performance-for-gta-6s-lucia-at-the-game-awards"),
 ("GameSpot, biggest announcements at The Game Awards 2026", "https://www.gamespot.com/articles/the-game-awards-2026-all-the-biggest-announcements-and-games/"),
 ("Radio Times, Game Awards 2026 recap", "https://www.radiotimes.com/technology/gaming/the-game-awards-2026-recap/"),
 ("Xbox Wire / 2K, BioShock Memento Mori and BioShock (2028)", "https://news.xbox.com/en-us/2026/12/10/bioshock-memento-mori-and-bioshock-2028-revealed/"),
 ("CD PROJEKT RED, Witcher 4 cast and trailer at The Game Awards", "https://www.cdprojekt.com/en/media/news/lady-gaga-matthew-lewis-and-travis-fimmel-join-the-witcher-4-cinematic-trailer-revealed-at-the-game-awards/"),
 ("IGN, KOTOR remake officially revealed", "https://www.ign.com/articles/star-wars-knights-of-the-old-republic-remake-officially-revealed-with-new-trailer"),
 ("Xbox Wire, The Simpsons: Hit & Run returns summer 2027", "https://news.xbox.com/en-us/2026/12/10/the-simpsons-hit-run-returns-summer-2027/"),
 ("VGC, Simpsons Hit & Run remake confirmed", "https://www.videogameschronicle.com/news/the-simpsons-hit-run-remake-has-been-confirmed-in-a-trailer-parodying-the-game-awards/"),
 ("IGN, Judas gets 2027 release window", "https://www.ign.com/articles/ken-levines-judas-gets-brand-new-gameplay-trailer-releasing-in-2027"),
 ("Eurogamer, Armored Core: Prisoner's Vigil", "https://www.eurogamer.net/armored-core-prisoners-vigil-fromsoftware-the-game-awards-2026"),
 ("The Game Awards, 2025 show: 171 million livestreams", "https://thegameawards.com/news/the-game-awards-2025-breaks-record-171-million-livestreams"),
 ("Wikipedia, The Game Awards (history, voting)", "https://en.wikipedia.org/wiki/The_Game_Awards")]
q = "Did GTA 6 deserve Game of the Year? Yes or no? Comment below 👇"
desc = f"""Subscribe for the world, explained: {SUB}

The Game Awards 2026 explained: Grand Theft Auto VI won Game of the Year and became the most decorated game in the show's history, but did it really sweep the night? All the winners, the biggest reveals (BioShock, The Witcher 4, the KOTOR remake, The Simpsons: Hit & Run) and 5 claims checked, Fake or Fact.

⏱ Chapters
""" + "\n".join(f"{fmt(segs[k])} {lab}" for k, lab in chap) + """

✅ Fake or Fact verdicts
1. GTA 6 swept every award it was nominated for: FAKE (lost Best Art Direction to Zelda: Ocarina of Time)
2. GTA 6 set the record for most wins in a single night: FAKE (8 wins, second-highest; Clair Obscur: Expedition 33 holds 9)
3. GTA 6 is now the most decorated game in Game Awards history: FACT (10 career awards, passing Clair Obscur's 9)
4. The Game Awards winners are chosen only by fans: FAKE (most awards: ~90% jury + 10% fan vote; only Players' Voice is all fans)
5. The Simpsons: Hit & Run remake was cancelled: FAKE (officially announced for summer 2027)

📚 Sources
""" + "\n".join(f"• {a}: {u}" for a, u in src) + """

Info as of 11 Dec 2026 (IST).

📷 Images: Wikimedia Commons (public domain, CC0, CC BY and CC BY-SA; photographers and licences listed in the pinned comment). Photos are illustrative (e.g. The Game Awards 2022 stage/audience, cosplay, hardware); no game footage or trailers are used. Independent explainer, not affiliated with The Game Awards, Rockstar Games or any publisher.

The Game Awards 2026, GTA 6 Game of the Year, GTA 6 awards, Game Awards 2026 winners, Game Awards 2026 reveals, Witcher 4, KOTOR remake, BioShock, gaming news today

#TheGameAwards #GTA6 #GameAwards2026 #Gaming #FakeOrFact #ParavionX

💬 """ + q + f"""
Stay tuned for further updates.
🔔 Subscribe to PARAVION X for more: {SUB}
Follow @PARAVION_X on X for daily updates."""
tags = ["the game awards 2026", "game awards 2026 winners", "gta 6 game of the year", "gta 6 awards", "game awards 2026 explained", "witcher 4", "kotor remake", "bioshock memento mori", "gaming news today", "fake or fact"]
x = ("GTA 6 won Game of the Year at The Game Awards, with 8 trophies in one night 🏆 But not a clean sweep: it lost Best Art Direction to Zelda: Ocarina of Time.\n\n"
     "Did GTA 6 deserve Game of the Year? Yes or no? Comment below 👇\nFollow @PARAVION_X for more")
open("pub/yt_title.txt", "w").write(title + "\n"); open("pub/yt_desc.txt", "w").write(desc + "\n")
open("pub/tags.txt", "w").write(", ".join(tags) + "\n"); open("pub/x.txt", "w").write(x + "\n")
C = json.load(open("img/credits.json")); used = set()
for fn in ("script.json", "teaser/script.json"):
    for s in json.load(open(fn))["segments"]:
        for k in ("img", "img2", "bg", "photo"):
            if s.get(k): used.add(s[k] + ".jpg")
used.add("tga_audience.jpg")  # nudge background
lines = [f"• {' '.join(C[f]['artist'].split()) or 'Unknown'} ({C[f]['license']}): {C[f]['page']}" for f in sorted(used)]
open("pub/credits.txt", "w").write("Photo credits (Wikimedia Commons; licences as listed):\n" + "\n".join(lines) + "\n")
open("pub/pinned_comment.txt", "w").write(f"🔔 Subscribe to PARAVION X, it's free: {SUB}\n\n" + q + "\n\nPhoto credits:\n" + "\n".join(lines) + "\n")
def xlen(s): return sum(2 if ord(ch) > 0x10FF else 1 for ch in s)
print("title", len(title)); print("desc chars", len(desc)); print("x weighted", xlen(x)); print("tags", len(tags), len(", ".join(tags))); print("images used", len(used))
for k, lab in chap: print(fmt(segs[k]), lab)
