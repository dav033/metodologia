import sys,json,re,statistics as st
sys.path.insert(0,'/tmp/req037-traces'); sys.path.insert(0,'/home/david/dev/metodologia/evals'); sys.path.insert(0,'/home/david/dev/metodologia/evals/explore')
sys.dont_write_bytecode=True
from measure import *; import context_pack, bench_explore as base
from pathlib import Path
ev=Path('/home/david/dev/metodologia/evals')
cases={json.loads(p.read_text())["id"]:json.loads(p.read_text()) for d in ("cases","holdout") for p in (ev/"explore"/d).glob("*.json")}
packs={}; res=[]
for d in ["lean-REQ-034-pilot","lean-REQ-034-combined"]:
    for line in (ev/"results"/d/"results.jsonl").read_text().splitlines():
        r=json.loads(line)
        if not r["variant"].startswith(("E","HE")): continue
        if d=="lean-REQ-034-pilot" and r["variant"]=="HE1000": continue
        c=cases[r["case"]]; b=int(re.search(r"\d+$",r["variant"]).group())
        key=(r["case"],b)
        if key not in packs: packs[key]=context_pack.build(base.SNAP/c["repo"],b,c["question"])
        pk=packs[key]
        plines={m.group(1).strip() for m in re.finditer(r"^\s+\d+\s+\[[^\]]*\] (.*)$",pk,re.M)}
        pfiles={f.split('/')[-1] for f in re.findall(r"^(\./\S+)$",pk,re.M)}
        calls,final,_=load(ev/"results"/d/"streams"/(r["cell"]+".jsonl"))
        tot=ov=0; first=None
        got=set(); fetched=set()
        for cc in calls:
            call_class(cc)
            for t in cc["tools"]:
                fetched|={f.split("/")[-1] for f,a,b_ in ranges(t)}
                for s,ln in norm_lines(t["out"]):
                    if len(s)>=25:
                        tot+=ln
                        if s in plines or any(len(p)>=25 and p in s for p in plines): ov+=ln
        used={f for f in pfiles if f in final}
        res.append((r["variant"],len(pk),abs(len(pk)-r.get("pack_chars",0)),ov/tot if tot else 0,len(pfiles),len(used),len(fetched&pfiles)/len(fetched) if fetched else 0,len(fetched-pfiles),len(fetched)))
for v in sorted({x[0] for x in res}):
    s=[x for x in res if x[0]==v]
    print(v,len(s),"pack chars med",st.median(x[1] for x in s),"max |regen-recorded|",max(x[2] for x in s),"share of tool-output chars already in pack: med %.0f%%"%(100*st.median(x[3] for x in s)),"pack files",st.median(x[4] for x in s),"named in final answer",st.median(x[5] for x in s))
    print("   of files the agent then opened, share that were in the pack: mean %.0f%%; opened files not in pack (mean per run) %.1f of %.1f"%(100*st.mean(x[6] for x in s),st.mean(x[7] for x in s),st.mean(x[8] for x in s)))
