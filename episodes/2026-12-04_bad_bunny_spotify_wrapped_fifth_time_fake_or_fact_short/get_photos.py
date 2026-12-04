"""Download Wikimedia Commons photos (CC/PD only) into ./img with credits in img/meta.json."""
import json, re, sys, time, urllib.request, urllib.parse
from pathlib import Path
D = Path(__file__).parent / "img"; UA = {"User-Agent": "ParavionX/1.0 (news explainer; contact via YouTube @PARAVION_X)"}
OK = re.compile(r"^(CC BY(-SA)? [0-9.]+|CC0|Public domain|PD|GODL-India)", re.I)
PICKS = {
 "bb_perf": "File:Bad Bunny Performs.jpg",
 "bb_perf2": "File:Bad Bunny Performs (cropped) 2.jpg",
 "bb_ecuador": "File:Bad Bunny concierto Ecuador.jpg",
 "bb_ecuador2": "File:Bad Bunny concierto Ecuador 2.jpg",
 "bb_2025": "File:Bad Bunny 2025.jpg",
 "halftime": "File:Bad Bunny Halftime Show.jpg",
 "azteca": "File:PIROCTENIA EN EL ESTADIO AZTECA.jpg",
 "keery": "File:Joe Keery by Gage Skidmore.jpg",
 "keery2": "File:JoeKeery-byPhilipRomano3.jpg",
 "spotify_hq": "File:Spotify HQ.jpg",
 "spotify_sthlm": "File:Spotify HK Stockholm.jpg",
 "headphones": "File:Woman listening to music with wireless headphones neon light (50810419882).jpg",
 "crowd": "File:DFC 3794 Thousands gather on a beachfront at night for a large outdoor concert or festival with a brightly lit stage tents and city high-rises glowing in the background.jpg",
}
def api(**p):
    p.update(format="json")
    for i in range(6):
        try: return json.load(urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p), headers=UA), timeout=40))
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(6 * (i + 1))
meta = json.loads((D / "meta.json").read_text()) if (D / "meta.json").exists() else {}
for key, title in PICKS.items():
    if (D / f"{key}.jpg").exists(): continue
    q = api(action="query", titles=title, prop="imageinfo", iiprop="url|extmetadata|size", iiurlwidth=3000)
    pg = next(iter(q["query"]["pages"].values())); ii = pg["imageinfo"][0]; m = ii.get("extmetadata", {})
    g = lambda k: re.sub("<[^>]+>", "", m.get(k, {}).get("value", "")).strip()
    lic = g("LicenseShortName")
    if not OK.match(lic): print("SKIP", key, lic); continue
    url = ii.get("thumburl") or ii["url"]
    for i in range(6):
        try: data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read(); break
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(8 * (i + 1))
    (D / f"{key}.jpg").write_bytes(data) if not url.lower().endswith(".png") else __import__("PIL.Image",fromlist=["x"]).open(__import__("io").BytesIO(data)).convert("RGB").save(D / f"{key}.jpg", quality=93)
    meta[key] = {"title": pg["title"], "artist": g("Artist")[:90], "license": lic, "page": ii.get("descriptionurl")}
    print(key, lic, meta[key]["artist"], flush=True); time.sleep(3)
(D / "meta.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False))

