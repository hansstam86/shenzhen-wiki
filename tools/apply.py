#!/usr/bin/env python3
"""apply.py : reads tools/pages.json {"places/slug": {"hero":file,"alt":..,"cap":..,"figs":[[file,caption],..]}} and edits front matter + body (idempotent)."""
import json,re,os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P=json.load(open(os.path.join(ROOT,"tools/pages.json")))
DB=json.load(open(os.path.join(ROOT,"tools/images.json")))
def q(s): return json.dumps(s,ensure_ascii=False)
for key,v in P.items():
    kind,slug=key.split("/")
    path=os.path.join(ROOT,"_"+kind,slug+".md")
    t=open(path).read()
    m=re.match(r"^---\n(.*?)\n---\n(.*)$",t,re.S)
    fm,body=m.group(1),m.group(2)
    # front matter
    fm=re.sub(r'^(image|image_alt|image_caption):.*\n?','',fm+"\n",flags=re.M).rstrip("\n")
    if v.get("hero"):
        assert v["hero"] in DB,(key,v["hero"])
        fm+=f'\nimage: {q(v["hero"])}\nimage_alt: {q(v["alt"])}'
        if v.get("cap"): fm+=f'\nimage_caption: {q(v["cap"])}'
    else:
        fm+='\nimage: ""'
    body=re.sub(r'<!-- img -->.*?<!-- /img -->\n?','',body,flags=re.S)
    body=body.replace("<!-- HANS: photo wanted -->\n","")
    if not v.get("hero"): body=body.rstrip("\n")+"\n\n<!-- HANS: photo wanted -->\n"
    figs=v.get("figs",[])
    if figs:
        parts=re.split(r'(?m)^(?=## )',body)   # parts[0]=intro, rest start with ## 
        out=[parts[0]]; n=len(parts)-1
        tail=[]
        for i,(f,cap) in enumerate(figs):
            assert f in DB,(key,f)
            blk='<!-- img -->{% include figure.html file='+q(f)+' caption='+q(cap)+' %}<!-- /img -->\n\n'
            # place before heading number: spread evenly
            pos=1+i*max(1,n//(len(figs)+0)) if n>0 else None
            if pos is None or pos>n: tail.append(blk)
            else: parts[pos]=blk+parts[pos]
        body="".join([parts[0]]+parts[1:])+"".join(tail)
    out="---\n"+fm+"\n---\n"+body
    open(path,"w").write(out)
print("applied",len(P))
