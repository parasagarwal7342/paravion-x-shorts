import json, sys, time, urllib.request, urllib.parse, re, io
from pathlib import Path
from PIL import Image
UA = {"User-Agent": "ShortsRenderer/1.0 (educational explainer videos)"}
API = "https://commons.wikimedia.org/w/api.php"
def api(**p):
    p["format"] = "json"
    for i in range(6):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(API + "?" + urllib.parse.urlencode(p), headers=UA), timeout=40))
        except Exception as e:
            print("retry", e); time.sleep(5 * (i + 1))
want = {
 "trio": "File:António Costa, Narendra Modi, and Ursula von der Leyen in India - 2026.jpg",
 "berlaymont": "File:Berlaymont building Brussels.jpg",
 "vdl": "File:Official Portrait of Ursula von der Leyen (cropped).jpg",
 "map": "File:European Union India Locator.svg",
 "jnpt": "File:JNPT Port container handling.jpg",
 "cars": "File:Cars waiting for export by the grain terminal - geograph.org.uk - 4501799.jpg",
 "goyal": "File:Visit of Piyush Goyal, Indian Minister for Commerce and Industry, to the European Commission (P-070196-00-02).jpg",
 "modi_trump2": "File:President Donald J. Trump and Indian Prime Minister Narendra Modi (02).jpg",
 "parliament": "File:European Parliament Strasbourg Hemicycle - Diliff.jpg",
}
Path("img").mkdir(exist_ok=True)
meta = json.loads(Path("img/meta.json").read_text()) if Path("img/meta.json").exists() else {}
for k, t in want.items():
    if Path(f"img/{k}.jpg").exists() and k in meta: continue
    q = api(action="query", titles=t, prop="imageinfo", iiprop="url|extmetadata|size", iiurlwidth=1920)
    pg = next(iter(q["query"]["pages"].values())); ii = pg["imageinfo"][0]; m = ii["extmetadata"]
    g = lambda x: re.sub("<[^>]+>", "", m.get(x, {}).get("value", "")).strip()
    for i in range(5):
        try:
            data = urllib.request.urlopen(urllib.request.Request(ii["thumburl"], headers=UA), timeout=60).read(); break
        except Exception as e:
            print("retry img", e); time.sleep(6 * (i + 1))
    im = Image.open(io.BytesIO(data))
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA"); bg = Image.new("RGB", im.size, (255, 255, 255)); bg.paste(im, mask=im.split()[-1]); im = bg
    im.convert("RGB").save(f"img/{k}.jpg", quality=93)
    meta[k] = {"title": pg["title"], "artist": g("Artist")[:160], "license": g("LicenseShortName"), "page": ii["descriptionurl"]}
    print(k, im.size, meta[k]["license"], meta[k]["artist"][:60])
    Path("img/meta.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False))
    time.sleep(3)
