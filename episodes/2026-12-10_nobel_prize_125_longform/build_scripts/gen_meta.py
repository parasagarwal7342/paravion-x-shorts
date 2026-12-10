import json
T = json.load(open("timings.json")); segs = {s[0]: s[2] for s in T["segments"]}
fmt = lambda t: f"{int(t//60)}:{int(t%60):02d}"
title = "Nobel Prize 2026 Explained: The Winners & 5 Myths Fact-Checked"
chap = [("hook", "The Nobel Prize turns 125: real or fake?"), ("c1", "Nobel Day: Stockholm & Oslo ceremonies"), ("c2", "Alfred Nobel: the man behind the prize"),
        ("c3", "2026 science winners: physics, chemistry, medicine"), ("c4", "Literature, peace & economics"),
        ("c5", "Fake or Fact: 5 Nobel myths checked"), ("end1", "125 years on"), ("out", "Your turn")]
src = [("NobelPrize.org, All Nobel Prizes 2026", "https://www.nobelprize.org/all-nobel-prizes-2026/"),
 ("NobelPrize.org, Nobel Prize award ceremony 2026", "https://www.nobelprize.org/ceremonies/nobel-prize-award-ceremony-2026/"),
 ("Norwegian Nobel Institute, Peace Prize ceremony 2026", "https://www.nobelpeaceprize.org/presse/arrangementer/nobel-peace-prize-award-ceremony"),
 ("Nobel Foundation, 18 Sep 2026 (prize raised to SEK 12m)", "https://www.nobelprize.org/press-release/the-nobel-prize-is-increased-by-sek-1-million/"),
 ("NobelPrize.org, Alfred Nobel biography", "https://www.nobelprize.org/alfred-nobel/biographical-information/"),
 ("History.com, premature obituary", "https://www.history.com/news/did-a-premature-obituary-inspire-the-nobel-prize"),
 ("Britannica, merchant of death", "https://www.britannica.com/question/Why-was-Alfred-Nobel-called-the-merchant-of-death"),
 ("Reuters, 6 Oct 2026 (physics)", "https://www.reuters.com/science/francis-halzen-wins-2026-nobel-prize-physics-2026-10-06/"),
 ("BBC, 6 Oct 2026 (physics)", "https://www.bbc.co.uk/news/articles/cq203mymlvkeo"),
 ("New Scientist, 7 Oct 2026 (chemistry)", "https://www.newscientist.com/article/2592434-nobel-prize-in-chemistry-awarded-for-work-on-mirror-molecules/"),
 ("NobelPrize.org, medicine 2026", "https://www.nobelprize.org/prizes/medicine/2026/popular-information/"),
 ("Reuters, 5 Oct 2026 (medicine)", "https://www.reuters.com/business/healthcare-pharmaceuticals/deisseroth-hegemann-nagelwin-2026-nobel-medicine-prize-2026-10-05/"),
 ("Reuters, 8 Oct 2026 (literature)", "https://www.reuters.com/lifestyle/canadian-writer-anne-carson-wins-2026-nobel-prize-literature-2026-10-08/"),
 ("AP, 8 Oct 2026 (literature)", "https://apnews.com/article/nobel-prize-literature-sweden-swedish-academy-05a268ffc76827d273f9d986c5a5a65e"),
 ("Norwegian Nobel Committee, 9 Oct 2026 (peace)", "https://www.nobelprize.org/uploads/2026/10/press-peaceprize2026.pdf"),
 ("BBC, 9 Oct 2026 (peace)", "https://www.bbc.co.uk/news/articles/cm9wz5kng0x1o"),
 ("Reuters, 9 Oct 2026 (peace)", "https://www.reuters.com/world/navanethem-navi-pillay-wins-2026-nobel-peace-prize-2026-10-09/"),
 ("NobelPrize.org, economics 2026", "https://www.nobelprize.org/prizes/economic-sciences/2026/popular-information/"),
 ("Reuters, 12 Oct 2026 (economics)", "https://www.reuters.com/world/hall-woodford-win-2026-nobel-economics-prize-2026-10-12/"),
 ("NobelPrize.org, facts on the prize in economic sciences", "https://www.nobelprize.org/prizes/facts/facts-on-the-prize-in-economic-sciences/"),
 ("NobelPrize.org, the Nobel medals", "https://www.nobelprize.org/prizes/about/the-nobel-medals-and-the-medal-for-the-prize-in-economic-sciences/"),
 ("Britannica, why the Peace Prize is in Oslo", "https://www.britannica.com/topic/Why-is-the-Nobel-Peace-Prize-presented-in-Oslo-instead-of-Stockholm")]
q = "Should there be a Nobel Prize for maths? Yes or no? Comment below 👇"
desc = f"""Subscribe for the world, explained: https://www.youtube.com/@PARAVION_X?sub_confirmation=1

Nobel Prize 2026 explained: on 10 December, 125 years after the first prizes, the 2026 Nobel Prizes are presented in Stockholm and Oslo. Who won, and which Nobel stories are fake?

Winners: Francis Halzen (physics), Henri B. Kagan & Kenso Soai (chemistry), Karl Deisseroth, Peter Hegemann & Georg Nagel (medicine), Anne Carson (literature), Navi Pillay (peace), Robert E. Hall & Michael Woodford (economics). Each prize: SEK 12 million (about $1.2M).

⏱ Chapters
""" + "\n".join(f"{fmt(segs[k])} {lab}" for k, lab in chap) + """

✅ Fake or Fact verdicts
1. No Nobel for maths because Nobel's wife cheated with a mathematician: FAKE (he never married)
2. The economics prize is one of Nobel's original prizes: FAKE (created in 1968 by Sveriges Riksbank)
3. Nobel Prize medals are solid gold: MISLEADING (23-carat until 1980, 18-carat recycled gold since)
4. A "merchant of death" obituary inspired the prizes: UNCONFIRMED (no original copy has been found)
5. The Peace Prize is awarded in Norway, not Sweden: FACT (Nobel's will; his reason is unknown)

📚 Sources
""" + "\n".join(f"• {a}: {u}" for a, u in src) + """

Ceremonies 10 Dec 2026: Oslo 1 PM, Stockholm 4 PM (CET). Info as of 10 Dec 2026.

📷 Images: Wikimedia Commons (public domain, CC BY and CC BY-SA; photographers and licences listed in the pinned comment), incl. NASA, Christopher Michel, Karen Zhou, Arild Vågen, Ryan Hodnett, Jay Dixit, Wayamo Foundation. Independent explainer, not affiliated with the Nobel Foundation.

Nobel Prize 2026 explained, Nobel Prize winners 2026, Nobel Prize ceremony 2026, Nobel Prize 125 years, Nobel Prize myths, Alfred Nobel, Nobel Prize fake or fact, world news explained, science news today

#NobelPrize #Nobel2026 #AlfredNobel #Science #FakeOrFact #ParavionX

💬 """ + q + """
Stay tuned for further updates.
🔔 Subscribe to PARAVION X for more: https://www.youtube.com/@PARAVION_X?sub_confirmation=1
Follow @PARAVION_X on X for daily updates."""
tags = ["nobel prize 2026", "nobel prize 2026 explained", "nobel prize winners 2026", "nobel prize ceremony 2026", "nobel prize 125 years", "nobel prize myths", "alfred nobel", "nobel prize fake or fact", "science news today", "world news explained"]
x = ("MISLEADING ⚠️ Nobel medals aren't solid gold: they've been 18-carat recycled gold since 1980. The prizes turn 125 today, presented in Stockholm & Oslo.\n\n"
     "Should there be a Nobel for maths? Yes or no? Comment below 👇\nFollow @PARAVION_X for more")
open("pub/yt_title.txt", "w").write(title + "\n"); open("pub/yt_desc.txt", "w").write(desc + "\n")
open("pub/tags.txt", "w").write(", ".join(tags) + "\n"); open("pub/x.txt", "w").write(x + "\n")
C = json.load(open("img/credits.json")); used = set()
for fn in ("script.json", "teaser/script.json"):
    for s in json.load(open(fn))["segments"]:
        for k in ("img", "img2", "bg", "photo"):
            if s.get(k): used.add(s[k] + ".jpg")
lines = [f"• {' '.join(C[f]['artist'].split()) or 'Unknown'} ({C[f]['license']}): {C[f]['page']}" for f in sorted(used)]
open("pub/credits.txt", "w").write("Photo credits (Wikimedia Commons; licences as listed):\n" + "\n".join(lines) + "\n")
open("pub/pinned_comment.txt", "w").write("🔔 Subscribe to PARAVION X, it's free: https://www.youtube.com/@PARAVION_X?sub_confirmation=1\n\n" + q + "\n\nPhoto credits:\n" + "\n".join(lines) + "\n")
def xlen(s): return sum(2 if ord(ch) > 0x10FF else 1 for ch in s)
print("title", len(title)); print("desc chars", len(desc)); print("x weighted", xlen(x)); print("tags", len(tags), len(", ".join(tags))); print("images used", len(used))
