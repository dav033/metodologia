import json,sys,re,statistics as st
sys.path.insert(0,'/tmp/req037-traces')
exec(open('/tmp/req037-traces/run_bench.py').read().split('rows=[]')[0])
exec("def pool"+open('/tmp/req037-traces/run_bench.py').read().split('def pool')[1].split('groups=defaultdict(list)')[0])
rows=[]
for p in json.load(open('/tmp/req037-traces/long.json')):
    a=analyze(p,True); a["path"]=p; a["total"]=a["M"]["cum_input"]+a["M"]["output"]
    a["proj"]="metodologia" if "metodolog" in p.split("/projects/")[1].split("/")[0] else "pictures"
    rows.append(a)
report("LONG interactive sessions (22)", rows)
for m in ("opus","sonnet"):
    rs=[r for r in rows if Counter(c["model"] for c in r["calls"]).most_common(1)[0][0].find(m)>=0]
    M,K,*_=pool(rs); print(m,len(rs),"calls",M["calls"],"explore calls",pct(M["n_explore"],M["calls"]),"tool-out cum",pct(K["cum_all"],M["cum_input"]))
def med(f):
    v=sorted(f(r) for r in rows); return f"{st.median(v):.3g} [IQR {v[len(v)//4]:.3g}..{v[3*len(v)//4]:.3g}; min {v[0]:.3g} max {v[-1]:.3g}]"
print("per-session calls",med(lambda r:r["M"]["calls"])); print("segments",med(lambda r:r["M"]["segments"]))
print("fixed first ctx",med(lambda r:r["M"]["fixed"])); print("mean ctx",med(lambda r:r["M"]["cum_input"]/r["M"]["calls"]))
print("explore call share",med(lambda r:100*r["M"]["n_explore"]/r["M"]["calls"]))
print("explore cum share",med(lambda r:100*r["M"]["cum_explore"]/r["M"]["cum_input"]))
print("explore billed share",med(lambda r:100*r["M"]["bill_explore"]/r["M"]["billtot"]))
print("tool-out cum share",med(lambda r:100*r["K"]["cum_all"]/r["M"]["cum_input"]))
print("cache read share",med(lambda r:100*r["M"]["cache_read_input_tokens"]/r["M"]["cum_input"]))
for name in ["piggyback","one_per_run","pack_all_keep1"]:
    for key in ("cum","bill"):
        def f(r,name=name,key=key):
            o=r["oracle"][name]; bo=r["M"]["billtot"]-r["M"]["billed_in"]
            if key=="cum": return 100*(1-(o["cum"]+r["M"]["output"]-o["saved_out"])/r["total"])
            return 100*(1-(o["bill"]+bo-5*o["saved_out"])/(r["oracle"]["base_model"]["bill"]+bo))
        print("per-session oracle",name,key,med(f))
# context growth composition
tot=Counter()
for r in rows:
    cx,seg,calls=r["cx"],r["seg"],r["calls"]
    for k in range(len(calls)-1):
        if seg[k]!=seg[k+1]: continue
        d=max(0,cx[k+1]-cx[k]); o=min(d,calls[k]["u"].get("output_tokens",0)); t=min(d-o,sum(len(x["out"]) for x in calls[k]["tools"])/2.2)
        tot["growth"]+=d; tot["model_output"]+=o; tot["tool_text"]+=t; tot["other(user,reminders,images)"]+=d-o-t
        tot["tool_"+calls[k]["cls"]]+=t
print({k:f"{v/tot['growth']:.0%}" for k,v in tot.items()}, tot["growth"])
# explore sub-targets
sub=Counter()
for r in rows:
    for c in r["calls"]:
        if c["cls"]!="explore": continue
        blob=" ".join(json.dumps(t["input"]) for t in c["tools"])
        code=bool(re.search(r"\.(py|tsx?|jsx?|mjs|sql|sh|css)\b|\bsrc\b|skill/scripts|scripts/",blob))
        docs=bool(re.search(r"\.md\b|bitacora|cerebro",blob))
        img=bool(re.search(r"\.(png|jpe?g|webp)\b",blob))
        k="image" if img else "code+docs" if code and docs else "code" if code else "docs/bitacora" if docs else "other"
        sub[k]+=1; sub["chars_"+k]+=sum(len(t["out"]) for t in c["tools"])
print("explore calls by target:",{k:v for k,v in sub.items()})
# explore run-length distribution
rl=Counter()
for r in rows:
    n=0
    for c in r["calls"]+[{"cls":"end"}]:
        if c["cls"]=="explore": n+=1
        elif n: rl[min(n,6)]+=1; n=0
print("explore run lengths (6 = 6+):",dict(sorted(rl.items())))
# parallel tool calls per explore API call
pc=Counter(min(len(c["tools"]),4) for r in rows for c in r["calls"] if c["cls"]=="explore"); print("tools per explore call:",dict(sorted(pc.items())))
# files read but never edited, never named in any assistant text, never in a later non-read command
tot=Counter()
for r in rows:
    calls=r["calls"]; first={}; 
    for k,c in enumerate(calls):
        for t in c["tools"]:
            for f,a,b in ranges(t): 
                n=f.split("/")[-1]; first.setdefault(n,[k,0]); first[n][1]+=len(t["out"])
    for n,(k,ch) in first.items():
        used=any(n in c["text"] for c in calls[k:]) or any(n in json.dumps(t["input"]) and not ranges(t) for c in calls[k:] for t in c["tools"])
        edited=any(n in json.dumps(t["input"]) and any(x[0]=="edit" for x in t.get("ops",[])) for c in calls for t in c["tools"])
        tot["files"]+=1; tot["edited"]+=edited; tot["unref"]+=not (used or edited)
print("long: distinct files read",dict(tot))
# re-reads and duplicate calls: separated by an edit of that file / any edit?
d=Counter()
for r in rows:
    seen={}; 
    for k,c in enumerate(r["calls"]):
        for t in c["tools"]:
            key=(t["name"],json.dumps(t["input"],sort_keys=True))
            if key in seen and t.get("ops") and {x[0] for x in t["ops"]}<={"search","read"}:
                j,out=seen[key]
                between=any(cc["cls"]=="edit" for cc in r["calls"][j+1:k])
                d["same_output" if out==t["out"] else "output_changed"]+=1
                if out==t["out"]: d["same_output_no_edit_between"]+= not between
            seen[key]=(k,t["out"])
print("long: repeated identical explore commands",dict(d))
# billed share of cache writes vs reads vs output
M=Counter()
for r in rows: M+=Counter(r["M"])
b=0.1*M["cache_read_input_tokens"]; w=M["billed_in"]-b; o=M["billtot"]-M["billed_in"]
print(f"long billed composition: read {b/M['billtot']:.0%} write+uncached {w/M['billtot']:.0%} output {o/M['billtot']:.0%}")
