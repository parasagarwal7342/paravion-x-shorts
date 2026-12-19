import json, sys, urllib.request, urllib.parse
def q(term, n=15):
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action":"query","generator":"search","gsrsearch":term,"gsrnamespace":6,"gsrlimit":n,"prop":"imageinfo","iiprop":"url|size|extmetadata","iiurlwidth":1920,"format":"json"})
    req = urllib.request.Request(u, headers={"User-Agent":"ParavionXResearch/1.0 (contact via github parasagarwal7342)"})
    d = json.load(urllib.request.urlopen(req, timeout=30))
    out = []
    for p in d.get("query", {}).get("pages", {}).values():
        ii = p["imageinfo"][0]; m = ii.get("extmetadata", {})
        out.append((p["title"], ii["width"], ii["height"], m.get("LicenseShortName",{}).get("value"), ii.get("thumburl") or ii["url"], ii["descriptionurl"], (m.get("Artist",{}).get("value") or "")[:80]))
    return out
for term in sys.argv[1:]:
    print("###", term)
    try:
        for t in q(term): print(" |", t[0][:80], "|", t[1], "x", t[2], "|", t[3], "|", t[4].split("?")[0], "|", t[6])
    except Exception as e: print("ERR", e)
