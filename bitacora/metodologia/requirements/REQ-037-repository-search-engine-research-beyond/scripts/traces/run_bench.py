import json, sys, glob, statistics as st
from collections import Counter, defaultdict
from pathlib import Path
sys.path.insert(0,"/tmp/req037-traces"); sys.path.insert(0,"/home/david/dev/metodologia/evals/explore")
from measure import *
from analyze import run_metrics
R=Path("/home/david/dev/metodologia/evals/results")
rows=[]
for d in ["explore-REQ-033","lean-REQ-034-combined","lean-REQ-034-pilot","edit-REQ-035-p1-haiku","edit-REQ-035-p1-sonnet-medium","edit-REQ-035-p1-sonnet-high","edit-REQ-035-p1-holdout","edit-REQ-035-p2-long"]:
    for line in (R/d/"results.jsonl").read_text().splitlines():
        r=json.loads(line); p=R/d/"streams"/(r["cell"]+".jsonl")
        a=analyze(p)
        if not a: continue
        rm=run_metrics(p); assert rm["cum_input"]>0
        a.update(dir=d,variant=r["variant"],model=r["model"],case=r.get("case") or r.get("task"),run=str(r["run"]),seconds=r["seconds"]+r.get("prep_s",0),cost=r["cost"])
        a["total"]=a["M"]["cum_input"]+a["M"]["output"]
        rows.append(a)
# dedupe: combined already contains pilot haiku A/H/HE cells
def group_name(r):
    fam="edit" if r["dir"].startswith("edit") else "explore"
    v={"A-builtin":"A","H-lean":"H"}.get(r["variant"],r["variant"])
    return fam,v
def pool(rs):
    M=Counter();K=Counter();cmds=Counter();flags=Counter();sizes=defaultdict(list);orc=defaultdict(Counter)
    for r in rs:
        M+=Counter(r["M"]) ; K+=r["K"]; cmds+=r["cmds"]; flags+=r["flags"]
        for k,v in r["sizes"].items(): sizes[k]+=v
        for k,v in r["oracle"].items():
            for kk,vv in v.items(): orc[k][kk]+=vv
        orc["tot"]["out"]+=r["M"]["output"]
    return M,K,cmds,flags,sizes,orc
def pct(a,b): return f"{100*a/b:.1f}%" if b else "-"
def q(v,p): v=sorted(v); return v[min(len(v)-1,int(p*len(v)))] if v else 0
CLS=["explore","edit","validate","inspect-state","script","vcs-write","other","answer/text"]
def report(label, rs):
    M,K,cmds,flags,sizes,orc=pool(rs)
    n=len(rs)
    print(f"\n=== {label}: runs={n} calls={M['calls']} (per run {M['calls']/n:.1f}) cum_input={M['cum_input']:,} fixed×calls={pct(sum(r['M']['fixed']*r['M']['calls'] for r in rs),M['cum_input'])} cache_read={pct(M['cache_read_input_tokens'],M['cum_input'])}")
    billout=M['billtot']-M['billed_in']
    print(f"billed-equiv: input {M['billed_in']:,.0f} output(5x) {billout:,.0f} ({pct(billout,M['billtot'])} of total)")
    print("class | calls% | cum_in% | billed% | model_s% | tool_s%")
    for c in CLS:
        if M['n_'+c]: print(f"  {c:14}| {pct(M['n_'+c],M['calls'])} | {pct(M['cum_'+c],M['cum_input'])} | {pct(M['bill_'+c],M['billtot'])} | {pct(M['mt_'+c],M['model_s'])} | {pct(M['tt_'+c],M['tool_s'])}")
    print(f"  model_s={M['model_s']:.0f} tool_s={M['tool_s']:.0f} wall={sum(r.get('seconds',0) for r in rs):.0f}")
    print("output sizes by tool-call kind (chars): kind n median p90 p99 max share_of_chars")
    for k,v in sorted(sizes.items(),key=lambda x:-sum(x[1])):
        print(f"  {k:14} {len(v)} {q(v,.5):,} {q(v,.9):,} {q(v,.99):,} {max(v):,} {pct(sum(v),K['ch_all'])}")
    print(f"tool-output share of cum_input={pct(K['cum_all'],M['cum_input'])}, of billed={pct(K['bill_all'],M['billtot'])}")
    for k in ["search-only","read-only","search+read","explore+other"]:
        print(f"   {k}: cum {pct(K['cum_'+k],M['cum_input'])} billed {pct(K['bill_'+k],M['billtot'])}")
    print({k:K[k] for k in ["tool_calls","search_calls","search_empty","explore_errors","search_steps","search_then_search","explore_runs","explore_run_calls","out_gt10k","out_gt25k","persisted","noise_calls","noise_chars","dup_calls","dup_explore_calls","file_reads","reread_same_file","reread_contained","reread_overlap","reread_disjoint","files_read","files_unused"]})
    print(f"(2) caps: >8k n={K['cap8000_n']} save cum {pct(K['cap8000_cum'],M['cum_input'])} billed {pct(K['cap8000_bill'],M['billtot'])}; >2k n={K['cap2000_n']} cum {pct(K['cap2000_cum'],M['cum_input'])} billed {pct(K['cap2000_bill'],M['billtot'])}; halve search-only cum {pct(K['half_cum'],M['cum_input'])} billed {pct(K['half_bill'],M['billtot'])}")
    print(f"    ALL explore outputs → 0: cum {pct(sum(K['cum_'+x] for x in ['search-only','read-only','search+read']),M['cum_input'])} billed {pct(sum(K['bill_'+x] for x in ['search-only','read-only','search+read']),M['billtot'])}")
    print(f"(3) repeated lines: {pct(K['red_chars'],K['expl_chars'])} of explore chars; save cum {pct(K['red_cum'],M['cum_input'])} billed {pct(K['red_bill'],M['billtot'])}")
    base_t=M['cum_input']+M['output']; base_b=orc['base_model']['bill']+billout
    print(f"(1) billing-model check: modelled input bill {orc['base_model']['bill']:,.0f} vs observed {M['billed_in']:,.0f}")
    for name in ["pack_all_keep1","pack_all","pack_half","piggyback","one_per_run"]:
        o=orc[name]; so=o['saved_out']
        nt=o['cum']+M['output']-so; nb=o['bill']+billout-5*so
        print(f"    {name}: calls {o['calls']}/{M['calls']} ({pct(M['calls']-o['calls'],M['calls'])} removed) tokens −{pct(base_t-nt,base_t)} billed −{pct(base_b-nb,base_b)}")
    if any('mt_explore' in r['M'] for r in rs):
        calls_rm=M['calls']-orc['pack_all']['calls']
        print(f"    wall ceiling: model+tool time in explore = {pct(M['mt_explore']+M['tt_explore'],M['model_s']+M['tool_s'])}")
    ch=Counter()
    for r in rs: ch+=r["chains"]
    print("search chains:",dict(ch))
    print("top bash programs:", ", ".join(f"{c}:{p}={v}" for (c,p),v in cmds.most_common(28)))
    print("flags:", ", ".join(f"{p} {f}={v}" for (p,f),v in flags.most_common(30)))
groups=defaultdict(list)
for r in rows:
    if r["dir"]=="lean-REQ-034-pilot" and r["variant"] in ("A-builtin","H-lean","HE1000"): continue
    groups[group_name(r)].append(r)
want=[("explore","A"),("explore","H"),("edit","A"),("edit","L")]
for g in want: report(str(g), groups[g])
base=[r for g in want for r in groups[g]]
report("ALL A+H+L (native-tool arms)", base)
# per variant brief
print("\n=== per family/variant brief")
for g,rs in sorted(groups.items()):
    M,K,cm,fl,sz,orc=pool(rs); n=len(rs)
    print(f"{g} n={n} calls/run={M['calls']/n:.1f} explore_calls/run={M['n_explore']/n:.1f} expl_chars/run={K['expl_chars']/n:,.0f} toolchars/run={K['ch_all']/n:,.0f} tokens/run={sum(r['total'] for r in rs)/n:,.0f} bill/run={M['billtot']/n:,.0f} red={pct(K['red_chars'],K['expl_chars'])} empty={K['search_empty']}/{K['search_calls']}")
    if g[1] in ("B-serena","C-codegraph"): print("   ", ", ".join(f"{p}={v}" for (c,p),v in cm.most_common(12)))
# paired pack effects
print("\n=== paired effects (median ratio, bootstrap90)")
from compare import ci
src=[r for r in rows if r["dir"] in ("lean-REQ-034-pilot","lean-REQ-034-combined")]
def paired(ds, v, b, model, field):
    base_={(r["case"],r["run"]):r for r in rows if r["dir"]==ds and r["variant"]==b and r["model"]==model}
    out=[]
    for r in rows:
        if r["dir"]==ds and r["variant"]==v and r["model"]==model and (r["case"],r["run"]) in base_:
            a=base_[(r["case"],r["run"])]
            f={"tokens":lambda x:x["total"],"billed":lambda x:x["M"]["billtot"],"calls":lambda x:x["M"]["calls"],"explore_calls":lambda x:x["M"]["n_explore"],"tool_chars":lambda x:x["K"]["ch_all"]+x.get("pack",0),"time":lambda x:x["seconds"],"cost":lambda x:x["cost"]}[field]
            if f(a): out.append(f(r)/f(a)-1)
    return out
for ds,v,b,models in [("lean-REQ-034-pilot","E1000","A-builtin",["haiku"]),("lean-REQ-034-combined","HE1000","A-builtin",["haiku","sonnet-medium"]),("lean-REQ-034-combined","HE1000","H-lean",["haiku","sonnet-medium"]),("lean-REQ-034-combined","H-lean","A-builtin",["haiku","sonnet-medium"])]:
    for m in models:
        s=[]
        for fld in ["tokens","billed","cost","calls","explore_calls","time"]:
            x=paired(ds,v,b,m,fld)
            if x: lo,hi=ci(x); s.append(f"{fld} {st.median(x):+.0%} [{lo:+.0%},{hi:+.0%}]")
        print(ds[-8:],v,"vs",b,m,len(paired(ds,v,b,m,"tokens")),"|", "; ".join(s))
# per-run oracle ceiling distribution for L and H
for g in want:
    for key in ("cum","bill"):
        v=[]
        for r in groups[g]:
            o=r["oracle"]["pack_all_keep1"]
            if key=="cum": v.append(1-(o["cum"]+r["M"]["output"]-o["saved_out"])/r["total"])
            else:
                bo=r["M"]["billtot"]-r["M"]["billed_in"]; v.append(1-(o["bill"]+bo-5*o["saved_out"])/(r["oracle"]["base_model"]["bill"]+bo))
        print(g,"per-run pack_all_keep1",key,"median",f"{st.median(v):.0%}","IQR",f"{q(v,.25):.0%}..{q(v,.75):.0%}")
