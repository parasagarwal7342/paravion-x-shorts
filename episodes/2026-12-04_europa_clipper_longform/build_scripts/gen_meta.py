import json, urllib.parse
T = json.load(open("timings.json")); segs = {s[0]: s[2] for s in T["segments"]}
fmt = lambda t: f"{int(t//60)}:{int(t%60):02d}"
title = "Europa Clipper Explained: Is NASA Hunting Alien Life? Fake or Fact"
chap = [("hook", "Is NASA's Europa Clipper hunting alien life?"), ("c1", "The Earth flyby (3 Dec 2026)"), ("c2", "Why fly past Earth? Gravity assists"),
        ("c3", "Europa: the ocean moon"), ("c4", "The machine: NASA's biggest planetary spacecraft"), ("c5", "Your name is on board"),
        ("c6", "Fake or Fact: 5 claims checked"), ("c7", "What happens next (2030-2032)"), ("out", "Your turn")]
src = [("NASA, 3 Dec 2026 (flyby complete)", "https://science.nasa.gov/blogs/europa-clipper/2026/12/03/nasas-europa-clipper-successfully-completes-earth-gravity-assist/"),
 ("NASA JPL, 25 Nov 2026", "https://www.jpl.nasa.gov/news/nasas-europa-clipper-zooming-by-earth-on-way-to-jupiters-icy-moon/"),
 ("AP, 3 Dec 2026", "https://apnews.com/article/nasa-europa-clipper-flyby-jupiter-33476f10ab30449e6bba85449be33cf1"),
 ("BBC Sky at Night Magazine, 3 Dec 2026", "https://www.skyatnightmagazine.com/news/europa-clipper-earth-flyby-december-2026"),
 ("NASA Europa Clipper FAQ", "https://science.nasa.gov/mission/europa-clipper/mission-faq/"),
 ("NASA, 14 Oct 2024 (launch)", "https://www.nasa.gov/news-release/liftoff-nasas-europa-clipper-sails-toward-ocean-moon-of-jupiter/"),
 ("Reuters, 14 Oct 2024", "https://www.reuters.com/science/nasa-launches-spacecraft-gauge-if-jupiters-moon-europa-can-host-life-2024-10-14/"),
 ("BBC News, 14 Oct 2024", "https://www.bbc.com/news/articles/c1482xzrge1o"),
 ("SpaceX mission page", "https://www.spacex.com/launches/europa-clipper"),
 ("NASA Europa Clipper press kit, Sep 2024", "https://science.nasa.gov/wp-content/uploads/2024/09/europa-clipper-press-kit.pdf"),
 ("Kivelson et al., Science, 2000", "https://www.science.org/doi/10.1126/science.289.5483.1340"),
 ("NASA (Webb), Sep 2023", "https://science.nasa.gov/missions/webb/nasas-webb-finds-carbon-source-on-surface-of-jupiters-moon-europa/"),
 ("Villanueva et al., Science, 2023", "https://www.science.org/doi/full/10.1126/science.adg4270"),
 ("NASA Message in a Bottle", "https://science.nasa.gov/mission/europa-clipper/message-in-a-bottle/"),
 ("Library of Congress, A Poem for Europa", "https://www.loc.gov/programs/poetry-and-literature/poet-laureate/poet-laureate-projects/a-poem-for-europa/"),
 ("ESA Juice mission calendar", "https://www.cosmos.esa.int/web/juice/mission-calendar")]
q = "Do you think there's life in Europa's hidden ocean? Yes or no? Comment below 👇"
desc = f"""Europa Clipper explained: NASA's biggest planetary spacecraft just flew past Earth on its way to Jupiter's ocean moon. Is it really hunting for alien life? We fact-check 5 claims.

On 3 Dec 2026, NASA's Europa Clipper passed 3,228 km (2,006 miles) above Earth, west of Africa, for a gravity assist toward Jupiter. NASA says it is healthy and on track to arrive in April 2030. Its target, Europa, may hide a salty ocean with about twice the water of Earth's oceans (an estimate). But NASA is clear: Europa Clipper is not a life-detection mission. It will check whether Europa could support life.

⏱ Chapters
""" + "\n".join(f"{fmt(segs[k])} {lab}" for k, lab in chap) + """

✅ Fake or Fact verdicts
1. A NASA spacecraft just skimmed past Earth: FACT
2. You could see it with the naked eye: FAKE (large hobby telescopes only)
3. Europa holds more water than all of Earth's oceans: LIKELY (strong evidence, still an estimate)
4. Giant water plumes are erupting from Europa: UNCONFIRMED
5. Europa Clipper is hunting for alien life: MISLEADING (it checks habitability)

📚 Sources
""" + "\n".join(f"• {a}: {u}" for a, u in src) + """

Estimates (ocean volume and depth, ice thickness) are labelled as estimates. Information as of 4 Dec 2026.

📷 Images: NASA / JPL-Caltech, NASA KSC, SpaceX (CC0), Library of Congress (CC0), Justus Sustermans (public domain), and Wikimedia Commons CC BY: Kevin M. Gill (Juno Europa, CC BY 3.0), NASA/ESA/W. Sparks/USGS (Hubble plume composite, CC BY 4.0), NASA/ESA/A. Simon/M. H. Wong (Hubble Jupiter, CC BY 4.0), Kwon O Chul/NOIRLab (Gemini South sky, CC BY 4.0), Benoît Seignovert (Juice launch, CC0). Artist's concepts are labelled. Full credits in the pinned comment. Independent explainer, not affiliated with NASA, ESA or SpaceX.

Europa Clipper explained, Europa Clipper Earth flyby, NASA Europa Clipper news today, Jupiter moon Europa ocean, alien life on Europa, Europa Clipper fake or fact, gravity assist explained, space news today, world news explained

#EuropaClipper #NASA #Europa #Space #FakeOrFact #ParavionX

💬 """ + q + """
🔔 Subscribe to PARAVION X for more: the world's biggest trending story, explained and fact-checked. Follow @PARAVION_X on X for daily updates."""
tags = ["europa clipper", "europa clipper explained", "europa clipper earth flyby", "nasa europa clipper", "jupiter moon europa", "europa ocean", "alien life europa", "gravity assist explained", "space news today", "world news explained"]
x = ("MISLEADING ⚠️ NASA's Europa Clipper isn't hunting aliens. It just flew 3,228 km past Earth en route to Jupiter's moon Europa, whose hidden ocean may hold 2x Earth's water.\n\n"
     "Life down there? Yes or no? Comment below 👇\nFollow @PARAVION_X for more")
open("pub/yt_title.txt", "w").write(title + "\n"); open("pub/yt_desc.txt", "w").write(desc + "\n")
open("pub/tags.txt", "w").write(", ".join(tags) + "\n"); open("pub/x.txt", "w").write(x + "\n")
# credits
C = json.load(open("img/credits.json"))
used = set()
for s in json.load(open("script.json"))["segments"]:
    for k in ("img", "img2", "bg", "photo"):
        if s.get(k): used.add(s[k] + ".jpg")
for s in json.load(open("teaser/script.json"))["segments"]:
    for k in ("img", "img2", "bg", "photo"):
        if s.get(k): used.add(s[k] + ".jpg")
lines = []
for f in sorted(used):
    c = C[f]; lines.append(f"• {' '.join(c['artist'].split())} ({c['license']}): {c['page']}")
open("pub/credits.txt", "w").write("Photo credits (Wikimedia Commons / NASA; licences as listed):\n" + "\n".join(lines) + "\n")
open("pub/pinned_comment.txt", "w").write(q + "\n\nPhoto credits:\n" + "\n".join(lines) + "\n")
def xlen(s):
    import re
    n = 0
    for ch in s: n += 2 if ord(ch) > 0x10FF else 1
    return n
print("title", len(title)); print("desc chars", len(desc)); print("x weighted", xlen(x)); print("tags", len(tags)); print("images used", len(used))
