"""Download Wikimedia Commons photos (CC/PD only) into ./img with credits in img/meta.json."""
import json, re, sys, time, urllib.request, urllib.parse
from pathlib import Path
D = Path(__file__).parent / "img"; UA = {"User-Agent": "ParavionX/1.0 (news explainer; contact via YouTube @PARAVION_X)"}
OK = re.compile(r"^(CC BY(-SA)? [0-9.]+|CC0|Public domain|PD|GODL-India)", re.I)
PICKS = {
 "gw_mutianyu": "File:Great Wall of China July 2006.JPG",
 "gw_wide": "File:The Mutianyu section of the Great Wall of China.jpg",
 "gw_jin": "File:The Great Wall of China at Jinshanling-edit.jpg",
 "earth_china": "File:ISS010-E-18338 - View of China.jpg",
 "yang": "File:Shenzhou 5 walkout Yang Liwei.png",
 "sz5_orbit": "File:Shenzhou 5 view from orbit.png",
 "airport": "File:ISS-65 Dubai International Airport and Dubai Creek.jpg",
 "citylights": "File:City lights from Tokyo to Osaka and Hiroshima (iss073e0842595).jpg",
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
    lic = g("LicenseShortName"); assert OK.match(lic), (key, lic)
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

# direct public-domain downloads (NASA)
DIRECT = {"nasa_gw": ["https://www.nasa.gov/wp-content/uploads/2023/03/324461main_29_full.jpg", "NASA, Great Wall photographed from the ISS by Expedition 10 Commander Leroy Chiao", "NASA (Public domain)", "https://www.nasa.gov/image-article/great-wall/"]}
for key, (url, title, lic, page) in DIRECT.items():
    if not (D / f"{key}.jpg").exists():
        (D / f"{key}.jpg").write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read())
    meta[key] = {"title": "File:" + title, "artist": "NASA", "license": lic, "page": page}
(D / "meta.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False))
