"""Download Wikimedia Commons photos (CC/PD only) into ./img with credits in img/meta.json."""
import json, re, sys, time, urllib.request, urllib.parse
from pathlib import Path
D = Path(__file__).parent / "img"; UA = {"User-Agent": "ParavionX/1.0 (news explainer; contact via YouTube @PARAVION_X)"}
OK = re.compile(r"^(CC BY(-SA)? [0-9.]+|CC0|Public domain|PD|GODL-India)", re.I)
PICKS = {
 "note2000": "File:₹2000 Indian Rupee Banknote.jpg",
 "note_both": "File:Both sides of ₹2,000 Indian rupee bank note.jpg",
 "notes_mix": "File:Indian 100 and 2000 rupee notes (32190943222).jpg",
 "note_gov": "File:India new 2000 INR, MG series, 2016, obverse.jpg",
 "gpo_rbi": "File:General Post Office and Reserve Bank of India, Kolkata, India.jpg",
 "post_office": "File:India Post office in Ooty.jpg",
 "man_post": "File:A man at an India Post Office.jpg",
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
