import json,sys,re,statistics as st
sys.path.insert(0,'/tmp/req037-traces')
from measure import *
tot=Counter(); lat=defaultdict(list); ctxs=[]
for p in json.load(open('long.json')):
    calls,final,res=load(p,True)
    M,cx,bi,seg,seg_end=session_metrics(calls,final,res,True)
    for k,c in enumerate(calls):
        if c["prev"] and c["end"] and 0<=c["end"]-c["prev"]<900: lat[c["cls"]=="explore"].append(c["end"]-c["prev"])
        if c["cls"]=="explore":
            ctxs.append(cx[k])
            blob=" ".join(json.dumps(t["input"]) for t in c["tools"])
            if not re.search(r"\.(py|tsx?|jsx?|mjs|sql|sh|css)\b|\bsrc\b|skill/scripts|scripts/",blob): c["cls"]="explore-noncode"
    outch=sum(c["outchars"] for c in calls) or 1
    for c in calls: c["out_est"]=M["output"]*c["outchars"]/outch
    o=oracle(calls,cx,bi,seg,seg_end,M,2.2); bo=sum(5*c["out_est"] for c in calls)
    tot["base_t"]+=M["cum_input"]+M["output"]; tot["base_b"]+=o["base_model"]["bill"]+bo
    for n in ("piggyback","one_per_run","pack_all_keep1"):
        tot[n+"_t"]+=o[n]["cum"]+M["output"]-o[n]["saved_out"]; tot[n+"_b"]+=o[n]["bill"]+bo-5*o[n]["saved_out"]; tot[n+"_calls"]+=M["calls"]-o[n]["calls"]
    tot["calls"]+=M["calls"]
print("CODE-ONLY exploration, long sessions")
for n in ("piggyback","one_per_run","pack_all_keep1"):
    print(n, f"calls removed {tot[n+'_calls']/tot['calls']:.1%} tokens -{1-tot[n+'_t']/tot['base_t']:.1%} billed -{1-tot[n+'_b']/tot['base_b']:.1%}")
print("median model latency s: explore",st.median(lat[True]),"other",st.median(lat[False]))
print("median context at explore calls",st.median(ctxs),"mean",st.mean(ctxs))
# bench per-call latency/context for variant L and A
import glob
for pat in ["edit-REQ-035-*/streams/*__L__*","explore-REQ-033/streams/*__A-builtin__*","lean-REQ-034-combined/streams/*__H-lean__*"]:
    l=[];x=[]
    for p in glob.glob("/home/david/dev/metodologia/evals/results/"+pat):
        calls,_,_=load(p)
        for c in calls:
            if call_class(c)=="explore":
                x.append(ctx(c["u"]))
                if c["prev"] and c["end"]: l.append(c["end"]-c["prev"])
    print(pat,"explore call latency med",round(st.median(l),1),"ctx med",st.median(x))
