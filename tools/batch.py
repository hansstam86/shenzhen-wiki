#!/usr/bin/env python3
"""batch.py queries.json  -> /tmp/szimg/<slug>/sheet.jpg + cands.json (licence-filtered)"""
import sys,json,os,re,urllib.request,io
sys.path.insert(0,os.path.dirname(__file__))
import cq
from PIL import Image,ImageDraw
OKL=re.compile(r"^(CC0|Public domain|PD|CC BY(-SA)? [0-9]|CC-?BY)",re.I)
BAD=re.compile(r"\bND\b|NC|GFDL only|fair use",re.I)
def dl(u):
    import time
    for t in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=cq.UA),timeout=60).read()
        except Exception as e: time.sleep(4*(t+1))
q=json.load(open(sys.argv[1]))
for slug,qs in q.items():
    seen={};
    for s in qs:
        titles = cq.cat(s[4:])[0] if s.startswith("cat:") else cq.search(s,25)
        for r in cq.info(titles[:60]):
            if r["title"] in seen: continue
            if not r["mime"] or not r["mime"].startswith("image/jpeg") and r["mime"]!="image/png": continue
            if not OKL.match(r["lic"] or "") or BAD.search(r["lic"]): continue
            if (r["w"] or 0)<1000: continue
            seen[r["title"]]=r
    c=list(seen.values())[:24]
    d=f"/tmp/szimg/{slug}"; os.makedirs(d,exist_ok=True)
    json.dump(c,open(d+"/cands.json","w"),indent=1)
    tw=300;cols=6;rows=(len(c)+cols-1)//cols or 1
    sh=Image.new("RGB",(cols*tw,rows*(tw+14)),"white");dr=ImageDraw.Draw(sh)
    for i,r in enumerate(c):
        b=dl(r["thumb"] or r["url"])
        if not b: continue
        im=Image.open(io.BytesIO(b)).convert("RGB");im.thumbnail((tw,tw))
        x,y=(i%cols)*tw,(i//cols)*(tw+14);sh.paste(im,(x,y+14));dr.text((x+2,y),f"{i} {r['title'][5:40]}",fill="black")
    sh.save(d+"/sheet.jpg",quality=70)
    print(slug,len(c),"cands")
    for i,r in enumerate(c): print(" ",i,r["title"][5:100],"|",r["lic"],"|",r["date"][:10],"|",r["artist"][:20])
