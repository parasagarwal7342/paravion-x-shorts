import json, sys, urllib.request, urllib.parse, re
UA={"User-Agent":"ParavionX/1.0 (news explainer)"}
for q in sys.argv[1:]:
    p=dict(action="query",format="json",generator="search",gsrsearch=q,gsrnamespace=6,gsrlimit=12,prop="imageinfo",iiprop="url|extmetadata|size",iiurlwidth=400)
    d=json.load(urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(p),headers=UA),timeout=40))
    print("=== ",q)
    for pg in d.get("query",{}).get("pages",{}).values():
        ii=pg["imageinfo"][0]; m=ii.get("extmetadata",{})
        lic=m.get("LicenseShortName",{}).get("value",""); art=re.sub("<[^>]+>","",m.get("Artist",{}).get("value",""))[:40]
        print(f'  {pg["title"]} | {lic} | {art} | {ii.get("width")}x{ii.get("height")}')
