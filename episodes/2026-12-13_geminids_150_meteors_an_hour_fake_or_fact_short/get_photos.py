"""Download Wikimedia Commons photos (CC/PD only) into ./img with credits in img/meta.json."""
import json, re, sys, time, urllib.request, urllib.parse
from pathlib import Path
D = Path(__file__).parent / "img"; UA = {"User-Agent": "ParavionX/1.0 (news explainer; contact via YouTube @PARAVION_X)"}
OK = re.compile(r"^(CC BY(-SA)? [0-9.]+|CC0|Public domain|PD|GODL-India)", re.I)
PICKS = {
 "fireball": "File:The Geminid Fireball (ann23043v).jpg",
 "gemvert": "File:Geminid meteor shower.jpg",
 "kittpeak": "File:Geminids Over Kitt Peak National Observatory (iotw2352a).jpg",
 "maunakea": "File:Geminids-over-maunakea-cc December 2020.jpg",
 "trona1": "File:Geminids over the Trona Pinnacles (55075760152).jpg",
 "trona2": "File:Geminids over the Trona Pinnacles (55079112546).jpg",
 "flagstaff": "File:Night sky near Flagstaff with meteor.jpg",
 "nasashower": "File:Meteor Shower (NHQ202508030001).jpg",
 "church": "File:Geminid meteor over old church.jpg",
 "radar": "File:PIA22185.tif",
 "trail": "File:Phaeton-trail-copy.jpg",
 "gemnorth": "File:Geminids over Gemini North 2020 20201213 sworl-cc.jpg",
 "chile": "File:Meteor shower in the Chilean Desert (potw2227a).jpg",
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

