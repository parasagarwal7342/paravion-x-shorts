"""Download Wikimedia Commons photos (CC/PD only) into ./img with credits in img/meta.json."""
import json, re, sys, time, urllib.request, urllib.parse
from pathlib import Path
D = Path(__file__).parent / "img"; UA = {"User-Agent": "ParavionX/1.0 (news explainer; contact via YouTube @PARAVION_X)"}
OK = re.compile(r"^(CC BY(-SA)? [0-9.]+|CC0|Public domain|PD|GODL-India)", re.I)
PICKS = {
 "peacock": "File:Peacock Theater Exterior February 2026.jpg",
 "theater_int": "File:Nokia Theatre Los Angeles interior.jpg",
 "lh_hatteras": "File:Cape Hatteras Lighthouse in snow.jpg",
 "lh_night": "File:Milnerton Lighthouse at night.jpg",
 "lh_ice": "File:Cleveland West Pierhead Light in Ice.jpg",
 "lh_winter": "File:Covehead Harbour Lighthouse in winter, February 2011 (5419109343).jpg",
 "deco": "File:Lobby, Carbide and Carbon Building, Michigan Avenue, Chicago, IL - 52891389856.jpg",
 "deco2": "File:Art Deco elevator entrances in lobby of 70 Pine Street, New York, New York - 20221123.jpg",
 "controller": "File:Hands holding video game controller (50811892858).jpg",
 "gamer": "File:Gamer playing on a videogame console with friends 2020.jpg",
 "crowd": "File:RTX 2015 - Gaming (19824807853).jpg",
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

