#!/usr/bin/env python3
"""Add your OWN photo: resizes (max 1600 px wide + 600 px thumbnail), records the credit.
  python3 tools/own.py photo.jpg --dir huaqiangbei --name huaqiangbei-seg-2027 --author "Your Name" [--licence "CC BY-SA 4.0"] [--date 2027-01-05] [--title "SEG Plaza 2F"]
Then set `image: "<name>.jpg"` (hero) or use {% include figure.html file="<name>.jpg" caption="..." %} in a page, and open a pull request.
Needs Python 3 + Pillow (pip install pillow)."""
import argparse,json,os,sys
from PIL import Image,ImageOps
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIC={"CC BY-SA 4.0":"https://creativecommons.org/licenses/by-sa/4.0","CC BY 4.0":"https://creativecommons.org/licenses/by/4.0","CC0":"https://creativecommons.org/publicdomain/zero/1.0/"}
a=argparse.ArgumentParser();a.add_argument("photo");a.add_argument("--dir",required=True);a.add_argument("--name",required=True)
a.add_argument("--author",required=True);a.add_argument("--author-url",default="");a.add_argument("--licence",default="CC BY-SA 4.0",choices=list(LIC))
a.add_argument("--date",default="");a.add_argument("--title",default="")
o=a.parse_args()
fn=o.name.removesuffix(".jpg")+".jpg"
im=ImageOps.exif_transpose(Image.open(o.photo)).convert("RGB")
if im.width>1600: im=im.resize((1600,round(im.height*1600/im.width)),Image.LANCZOS)
d=os.path.join(ROOT,"assets/img",o.dir);os.makedirs(d,exist_ok=True)
im.save(os.path.join(d,fn),"JPEG",quality=80,optimize=True,progressive=True)
t=im.resize((600,round(im.height*600/im.width)),Image.LANCZOS) if im.width>600 else im
t.save(os.path.join(d,fn.replace(".jpg","-t.jpg")),"JPEG",quality=78,optimize=True,progressive=True)
DB=os.path.join(ROOT,"tools/images.json");db=json.load(open(DB))
db[fn]=dict(dir=o.dir,w=im.width,h=im.height,title=o.title or fn,author=o.author,author_url=o.author_url,licence=o.licence,licence_url=LIC[o.licence],
  source_url="https://github.com/hansstam86/shenzhen-wiki",file_url="",date=o.date,source_name="Shenzhen Wiki (own photo)")
json.dump(db,open(DB,"w"),indent=1,ensure_ascii=False)
with open(os.path.join(ROOT,"_data/images.yml"),"w") as f:
    f.write("# Image credits. Generated from tools/images.json by tools/add.py / tools/own.py.\n")
    for k in sorted(db):
        f.write(json.dumps(k)+":\n")
        for kk,v in db[k].items(): f.write("  %s: %s\n"%(kk,json.dumps(v,ensure_ascii=False)))
print("added",fn,im.size)
