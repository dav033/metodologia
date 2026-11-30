import glob, os, json, re, sys
from collections import Counter
sys.path.insert(0,'.')
from lib import *
cands=[]
for root in ["~/.claude-work/projects","~/.claude-luis/projects","~/.claude/projects"]:
    for p in glob.glob(os.path.expanduser(root)+"/*/*.jsonl"):
        d=os.path.basename(os.path.dirname(p))
        if not re.search(r"pictures|metodolog|bitacora",d,re.I) or re.search(r"req03[3-7]|bench|tmp",d,re.I): continue
        if os.path.getsize(p)<400_000: continue
        cands.append(p)
print(len(cands),"candidates")
res=[]; seen=set()
for p in cands:
    sid=os.path.basename(p)
    if sid in seen: continue
    calls,_,_=load(p,True)
    if len(calls)<100: continue
    edits=0; expl=0
    for c in calls:
        cl=call_class(c); edits+= cl=="edit"; expl+= cl=="explore"
    if edits<10 or expl<10: continue
    # skip resumed/forked copies sharing the same first API message
    res.append((os.path.getmtime(p),p,len(calls),edits,expl,Counter(c["model"] for c in calls).most_common(2)))
res.sort(reverse=True)
sel=[];ids=[]
def take(flt,k):
    n=0
    for r in res:
        if not flt(r[1]) or n>=k: continue
        calls,_,_=load(r[1],True)
        s=set((c["ts"],ctx(c["u"])) for c in calls)
        if any(len(s&o)>0.3*len(s) for o in ids): continue
        ids.append(s); sel.append(r); n+=1
isM=lambda p: bool(re.search(r"metodolog|bitacora",p.split("/projects/")[1].split("/")[0]))
print("qualifying metodologia", sum(isM(r[1]) for r in res), "pictures", sum(not isM(r[1]) for r in res))
take(isM,8); take(lambda p: not isM(p), 22-len(sel))
json.dump([r[1] for r in sel],open('long.json','w'))
for r in sel: print(r[2],r[3],r[4],r[5],re.sub(r".*/projects/","",r[1])[:90])
