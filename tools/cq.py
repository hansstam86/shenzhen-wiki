#!/usr/bin/env python3
"""Commons query helper. usage: cq.py cat "Category:X" | search "terms" | info "File:X.jpg" """
import sys, json, urllib.request, urllib.parse, re
UA={"User-Agent":"ShenzhenWikiBot/1.0 (https://github.com/hansstam86/shenzhen-wiki; hans.stam@gmail.com)"}
API="https://commons.wikimedia.org/w/api.php"
def api(**p):
    p["format"]="json"
    import time
    for t in range(5):
        try:
            r=urllib.request.Request(API+"?"+urllib.parse.urlencode(p),headers=UA)
            d=json.load(urllib.request.urlopen(r,timeout=40))
            if "error" in d: raise Exception(d["error"])
            return d
        except Exception as e:
            err=e; time.sleep(3*(t+1))
    print("API FAIL",err); return {"query":{"search":[],"pages":{},"categorymembers":[]}}
OK=re.compile(r"^(cc0|public domain|pd|cc[- ]by(-sa)?[- ]\d|cc-zero|attribution)",re.I)
def info(titles):
    out=[]
    for i in range(0,len(titles),40):
        d=api(action="query",titles="|".join(titles[i:i+40]),prop="imageinfo|coordinates",iiprop="url|size|extmetadata|mime",iiurlwidth=1600)
        for pg in d.get("query",{}).get("pages",{}).values():
            ii=(pg.get("imageinfo") or [{}])[0]
            m=ii.get("extmetadata",{})
            g=lambda k:re.sub(r"<[^>]+>","",m.get(k,{}).get("value","")).strip()
            c=(pg.get("coordinates") or [{}])[0]
            out.append(dict(title=pg["title"],w=ii.get("width"),h=ii.get("height"),mime=ii.get("mime"),lic=g("LicenseShortName"),licurl=g("LicenseUrl"),artist=g("Artist"),date=g("DateTimeOriginal") or g("DateTime"),desc=g("ImageDescription")[:140],url=ii.get("url"),thumb=ii.get("thumburl"),page=ii.get("descriptionurl"),lat=c.get("lat"),lon=c.get("lon"),nonfree=g("NonFree")))
    return out
def cat(c,depth=0):
    files=[];subs=[]
    cont={}
    while True:
        d=api(action="query",list="categorymembers",cmtitle=c,cmlimit=500,cmtype="file|subcat",**cont)
        for m in d["query"]["categorymembers"]:
            (files if m["ns"]==6 else subs).append(m["title"])
        if "continue" in d: cont=d["continue"]
        else: break
    return files,subs
def search(q,n=30):
    d=api(action="query",list="search",srsearch=q,srnamespace=6,srlimit=n)
    return [x["title"] for x in d["query"]["search"]]
def show(rs):
    for r in rs:
        if r["mime"] and "image" not in r["mime"]: continue
        print(f'{r["title"][5:95]:90} {r["w"]}x{r["h"]} {r["lic"][:14]:14} {r["date"][:10]:10} {("%.4f,%.4f"%(r["lat"],r["lon"])) if r["lat"] else "-":18} {r["artist"][:25]}')
if __name__=="__main__":
    a=sys.argv
    if a[1]=="cat":
        f,s=cat(a[2]); print("SUBCATS:",s); show(info(f[:200]))
    elif a[1]=="search": show(info(search(a[2])))
    elif a[1]=="info": print(json.dumps(info(a[2:]),indent=1))
