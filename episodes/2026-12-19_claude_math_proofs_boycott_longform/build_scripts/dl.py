import json, urllib.request, urllib.parse, sys, re
from PIL import Image
import io
UA = {"User-Agent":"ParavionXResearch/1.0 (github parasagarwal7342)"}
def info(title):
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action":"query","titles":title,"prop":"imageinfo","iiprop":"url|size|extmetadata","iiurlwidth":2200,"format":"json"})
    d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60))
    p = list(d["query"]["pages"].values())[0]; return p["imageinfo"][0]
names = json.loads(sys.argv[1])
try: creds = json.load(open("image_credits.json"))
except Exception: creds = {}
for name, title in names.items():
    try:
        ii = info(title); m = ii["extmetadata"]
        url = (ii.get("thumburl") or ii["url"]).split("?")[0]
        b = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read()
        im = Image.open(io.BytesIO(b)).convert("RGB"); im.save(f"img/{name}.jpg", quality=92)
        strip = lambda s: re.sub("<[^>]+>", "", s or "").strip()
        creds[name] = {"file": title, "author": strip(m.get("Artist", {}).get("value")), "license": m.get("LicenseShortName", {}).get("value"),
                       "page": ii["descriptionurl"], "download": url, "size": list(im.size)}
        print(name, im.size, creds[name]["license"], creds[name]["author"][:50])
    except Exception as e: print("ERR", name, e)
json.dump(creds, open("image_credits.json", "w"), indent=1, ensure_ascii=False)
