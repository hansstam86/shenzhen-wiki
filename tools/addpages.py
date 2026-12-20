#!/usr/bin/env python3
"""addpages.py spec.json : spec = {"places/slug": {"hero":[cand,name],"alt","cap","figs":[[cand,name,caption],..]}}
downloads missing images, merges into pages.json"""
import json,sys,subprocess,os
spec=json.load(open(sys.argv[1]))
here=os.path.dirname(os.path.abspath(__file__))
P=json.load(open(here+"/pages.json"))
DB=json.load(open(here+"/images.json"))
dl=[]
def reg(c,name,key):
    if name in DB or any(d["name"]==name for d in dl): return
    if c is None: return
    dl.append({"dir":key.split("/")[1],"name":name,"cand":c})
for key,v in spec.items():
    e={"figs":[]}
    h=v.get("hero")
    if h:
        reg(h[0],h[1],key); e.update(hero=h[1],alt=v["alt"],cap=v.get("cap",""))
    for f in v.get("figs",[]):
        reg(f[0],f[1],key); e["figs"].append([f[1],f[2]])
    P[key]=e
json.dump(dl,open("/tmp/_dl.json","w"))
subprocess.check_call([sys.executable,here+"/add.py","/tmp/_dl.json"])
json.dump(P,open(here+"/pages.json","w"),indent=1,ensure_ascii=False)
subprocess.check_call([sys.executable,here+"/apply.py"])
