#!/usr/bin/env python3
"""add.py spec.json : [{"dir":"huaqiangbei","name":"huaqiangbei-1.jpg","file":"Huaqiangbei street.jpg"}]
Downloads, resizes, records in tools/images.json and regenerates _data/images.yml"""
import sys,os,json,re,io,urllib.request,html
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import cq,time
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB=os.path.join(ROOT,"tools/images.json")
db=json.load(open(DB)) if os.path.exists(DB) else {}
def dl(u):
    for t in range(6):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=cq.UA),timeout=90).read()
        except Exception as e: time.sleep(5*(t+1))
    raise SystemExit("download failed "+u)
def raw_artist(title):
    d=cq.api(action="query",titles=title,prop="imageinfo",iiprop="extmetadata")
    for pg in d["query"]["pages"].values():
        return pg["imageinfo"][0]["extmetadata"].get("Artist",{}).get("value","")
for s in json.load(open(sys.argv[1])):
    if "cand" in s:
        sl,i=s["cand"].split(":"); s["file"]=json.load(open(f"/tmp/szimg/{sl}/cands.json"))[int(i)]["title"][5:]
    t="File:"+s["file"]
    if s["name"] in db: continue
    r=cq.info([t])[0]
    assert re.match(r"^(CC0|Public domain|PD|CC BY(-SA)? [0-9])",r["lic"]),(t,r["lic"])
    ra=raw_artist(t); m=re.search(r'href="([^"]+)"',ra)
    au=r["artist"] or "Unknown"; au=re.sub(r"\s+"," ",html.unescape(au))[:80]
    if "machine-readable" in au: au="Unknown author (public domain)"
    aurl=m.group(1) if m else ""
    if aurl.startswith("//"): aurl="https:"+aurl
    if aurl.startswith("/"): aurl="https://commons.wikimedia.org"+aurl
    if "commons.wikimedia.org" not in aurl and "flickr.com" not in aurl and "wikipedia.org" not in aurl: aurl=""
    im=Image.open(io.BytesIO(dl(r["thumb"] or r["url"]))).convert("RGB")
    d=os.path.join(ROOT,"assets/img",s["dir"]); os.makedirs(d,exist_ok=True)
    if im.width>1600: im=im.resize((1600,round(im.height*1600/im.width)),Image.LANCZOS)
    im.save(os.path.join(d,s["name"]),"JPEG",quality=80,optimize=True,progressive=True)
    tb=im.copy(); tb.thumbnail((600,600*3)); tb=tb.resize((600,round(im.height*600/im.width)),Image.LANCZOS) if im.width>600 else tb
    tb.save(os.path.join(d,s["name"].replace(".jpg","-t.jpg")),"JPEG",quality=78,optimize=True,progressive=True)
    lic=r["lic"]; licurl=r["licurl"] or ("https://creativecommons.org/publicdomain/zero/1.0/" if lic=="CC0" else "")
    if lic=="Public domain" and not licurl: licurl=r["page"]
    db[s["name"]]=dict(dir=s["dir"],w=im.width,h=im.height,title=r["title"][5:],author=au,author_url=aurl,licence=lic,licence_url=licurl,source_url=r["page"],file_url=r["url"].split("?")[0],date=r["date"][:30],source_name="Wikimedia Commons")
    print("added",s["name"],lic,au)
json.dump(db,open(DB,"w"),indent=1,ensure_ascii=False)
with open(os.path.join(ROOT,"_data/images.yml"),"w") as f:
    f.write("# Image credits. Generated from tools/images.json by tools/add.py; edit via that file or by hand (keep keys = filenames).\n")
    for k in sorted(db):
        f.write(json.dumps(k)+":\n")
        for kk,v in db[k].items(): f.write("  %s: %s\n"%(kk,json.dumps(v,ensure_ascii=False)))
