import json, re, sys, statistics as st
from collections import Counter, defaultdict
from pathlib import Path
sys.path.insert(0,"/tmp/req037-traces")
from lib import *

def session_metrics(calls, final, result, transcript=False):
    n=len(calls)
    for c in calls: c["cls"]=call_class(c)
    cx=[ctx(c["u"]) for c in calls]
    # segments split at compaction (context drops > 30 %)
    seg=[0]*n; s=0
    for k in range(1,n):
        if cx[k] < 0.7*cx[k-1]: s+=1
        seg[k]=s
    seg_end={}
    for k in range(n): seg_end[seg[k]]=k
    M=Counter(); M["calls"]=n; M["segments"]=s+1
    M["cum_input"]=sum(cx); M["fixed"]=cx[0]
    def billed_in(u):
        cc=u.get("cache_creation") or {}
        w=u.get("cache_creation_input_tokens",0); w5=cc.get("ephemeral_5m_input_tokens",0)
        return u.get("input_tokens",0)+0.1*u.get("cache_read_input_tokens",0)+2*(w-w5)+1.25*w5
    bi=[billed_in(c["u"]) for c in calls]
    M["billed_in"]=sum(bi)
    for key in ("input_tokens","cache_read_input_tokens","cache_creation_input_tokens"):
        M[key]=sum(c["u"].get(key,0) for c in calls)
    if result: M["output"]=(result.get("usage") or {}).get("output_tokens",0)
    else: M["output"]=sum(c["u"].get("output_tokens",0) for c in calls)
    outch=sum(c["outchars"] for c in calls) or 1
    for k,c in enumerate(calls):
        cl=c["cls"]
        c["out_est"]=M["output"]*c["outchars"]/outch if result else c["u"].get("output_tokens",0)
        M["n_"+cl]+=1; M["cum_"+cl]+=cx[k]; M["bill_"+cl]+=bi[k]+5*c["out_est"]
        M["billtot"]+=bi[k]+5*c["out_est"]
        if c["prev"] and c["end"]:
            d=c["end"]-c["prev"]
            if 0<=d<900: M["mt_"+cl]+=d; M["model_s"]+=d
        tt=[(tc["rts"]-tc["ts"]) for tc in c["tools"] if tc["rts"] and tc["ts"]]
        if tt:
            d=max(tt)
            if 0<=d<3600: M["tt_"+cl]+=d; M["tool_s"]+=d
    return M, cx, bi, seg, seg_end

def analyze(path, transcript=False):
    calls, final, result = load(path, transcript)
    if not calls: return None
    M,cx,bi,seg,seg_end=session_metrics(calls,final,result,transcript)
    n=len(calls)
    # persistence weight: t tokens added after call k are re-sent on calls k+1..segment end
    def cost_of(k, tok):
        later=seg_end[seg[k]]-k
        if later<=0: return 0,0
        return tok*later, 2*tok + 0.1*tok*(later-1)
    cmds=Counter(); flags=Counter(); sizes=defaultdict(list); K=Counter()
    seen_ranges=defaultdict(list); seen_lines=set(); inputs=Counter()
    read_files=Counter(); edited=set(); reads_calls=0
    prev_search=None
    CPT=2.2  # chars per token, calibrated on observed context deltas (calibrate.py)
    for k,c in enumerate(calls):
        batch_lines=set()
        for tc in c["tools"]:
            nm=tc["name"]; kind=tool_kind(tc); L=len(tc["out"]); tok=L/CPT
            sizes[kind].append(L)
            cum,bill=cost_of(k,tok)
            K["ch_"+kind]+=L; K["cum_"+kind]+=cum; K["bill_"+kind]+=bill
            K["ch_all"]+=L; K["cum_all"]+=cum; K["bill_all"]+=bill
            # cap simulation on exploration outputs
            if kind in ("search-only","read-only","search+read"):
                for cap in (2000,8000):
                    cu,bl=cost_of(k,max(0,L-cap)/CPT); K[f"cap{cap}_cum"]+=cu; K[f"cap{cap}_bill"]+=bl
                    K[f"cap{cap}_n"]+= L>cap
            if kind=="search-only":
                cu,bl=cost_of(k,tok*0.5); K["half_cum"]+=cu; K["half_bill"]+=bl
            if nm in ("Bash","bash"):
                for cat,p,w in tc["ops"]:
                    cmds[(cat,p)]+=1
                    if p in ("rg","grep","find","sed","sed -i","ls","cat","head"):
                        for a in w[1:]:
                            if a.startswith("-") and len(a)<20 and not re.match(r"-\d",a):
                                if a.startswith("--") or p=="find": flags[(p,a.split("=")[0])]+=1
                                else:
                                    for ch in a[1:]:
                                        if ch.isalpha(): flags[(p,"-"+ch)]+=1
            else:
                cmds[("tool",nm)]+=1
                if nm=="Grep": 
                    for a,v in tc["input"].items():
                        if a!="pattern": flags[("Grep",a+("="+str(v) if a=="output_mode" else ""))]+=1
                if nm=="Read": flags[("Read","ranged" if {"offset","limit"}&set(tc["input"]) else "full")]+=1
            if nm in ("Edit","Write","MultiEdit"):
                edited.add(tc["input"].get("file_path","").split("/")[-1])
                # an edit invalidates earlier ranges of that file
                f=tc["input"].get("file_path","")
                for key in list(seen_ranges):
                    if key.split("/")[-1]==f.split("/")[-1]: seen_ranges[key]=[]
            if any(x[0]=="edit" and x[1]!="Edit" for x in tc.get("ops",[])) and nm in ("Bash","bash"):
                seen_ranges.clear()
            # exact duplicate call
            key=(nm,json.dumps(tc["input"],sort_keys=True))
            if inputs[key]:
                K["dup_calls"]+=1
                if kind in ("search-only","read-only","search+read"): K["dup_explore_calls"]+=1
            inputs[key]+=1
            # range re-reads
            rr=ranges(tc)
            for f,a,b in rr:
                read_files[f.split("/")[-1]]+=1; K["file_reads"]+=1
                prior=[(x,y,s) for x,y,s in seen_ranges[f] if s==seg[k]]
                if prior:
                    K["reread_same_file"]+=1
                    if any(x<=a and b<=y for x,y,_ in prior): K["reread_contained"]+=1
                    elif any(not(b<x or a>y) for x,y,_ in prior): K["reread_overlap"]+=1
                    else: K["reread_disjoint"]+=1
                seen_ranges[f].append((a,b,seg[k]))
            # content-line redundancy (same segment, line >= 25 chars already shown by an earlier call)
            if kind in ("search-only","read-only","search+read"):
                red=0; red_read=0
                for s_,ln in norm_lines(tc["out"]):
                    if len(s_)>=25:
                        h=(seg[k],s_)
                        if h in seen_lines: red+=ln
                        else: batch_lines.add(h)
                K["red_chars"]+=red; K["expl_chars"]+=L
                cu,bl=cost_of(k,red/CPT); K["red_cum"]+=cu; K["red_bill"]+=bl
            # empty / noisy
            o=tc["out"].strip()
            if kind=="search-only":
                K["search_calls"]+=1
                if not o or re.fullmatch(r"(\(?(Bash completed with )?[Nn]o output\)?|No (matches|files) found|Found 0 \w+)\.?",o) or (tc["err"] and L<200):
                    K["search_empty"]+=1
            if tc["err"] and kind in ("search-only","read-only","search+read"): K["explore_errors"]+=1
            if L>10000: K["out_gt10k"]+=1
            if L>25000: K["out_gt25k"]+=1
            if "persisted-output" in tc["out"][:300] or "Output too large" in tc["out"][:300]: K["persisted"]+=1
            nl=tc["out"].split("\n")
            bad=sum(len(x) for x in nl if re.match(r"^\S*(node_modules/|\.next/|dist/|package-lock\.json|[\w-]+\.lock[:-]|\.min\.(js|css))",x))
            if bad: K["noise_calls"]+=1; K["noise_chars"]+=bad
            K["tool_calls"]+=1
        seen_lines|=batch_lines
    # successive search refinement: search-only call followed immediately by another explore call with search op
    cl=[c["cls"] for c in calls]
    def has_search(c): return any(x[0]=="search" for tc in c["tools"] for x in tc.get("ops",[]))
    for k in range(n-1):
        if cl[k]=="explore" and has_search(calls[k]):
            K["search_steps"]+=1
            if cl[k+1]=="explore" and has_search(calls[k+1]): K["search_then_search"]+=1
    # runs of consecutive explore calls
    runlen=[];r=0
    for x in cl+["end"]:
        if x=="explore": r+=1
        elif r: runlen.append(r); r=0
    K["explore_runs"]=len(runlen); K["explore_run_calls"]=sum(runlen)
    # unused files
    used_names=set(edited)
    for name in read_files:
        if name and name in final: used_names.add(name)
        if any(name in tc["input"].get("command","") and any(x[0]=="edit" for x in tc.get("ops",[])) for c in calls for tc in c["tools"]): used_names.add(name)
    K["files_read"]=len(read_files); K["files_unused"]=len([f for f in read_files if f not in used_names])
    K["has_edit"]=int(M["n_edit"]>0)
    # oracle simulation: remove explore calls, move their tool output (pack) to the first call
    removed=[k for k in range(n-1) if cl[k]=="explore"]
    return {"M":M,"K":K,"cmds":cmds,"flags":flags,"sizes":sizes,"oracle":oracle(calls,cx,bi,seg,seg_end,M,CPT),"chains":chains(calls),"calls":calls,"cx":cx,"seg":seg}

def oracle(calls,cx,bi,seg,seg_end,M,CPT):
    """Counterfactuals on the observed per-call contexts. For each removed explore call k (not the last of its
    segment) we drop its own context re-send and its assistant output from all later contexts; its tool output is
    (a) kept, delivered up-front as a pack at the segment start, or (b) scaled to a fraction `keep`."""
    n=len(calls); res={}
    for name,keep,mode in (("pack_all_keep1",1.0,"keep1"),("pack_all",1.0,"all"),("pack_half",0.5,"all"),("piggyback",1.0,"piggy"),("one_per_run",1.0,"run")):
        new_cum=0; new_bill=0; kept=0; saved_out=0
        S=max(seg)+1
        for s in range(S):
            idx=[k for k in range(n) if seg[k]==s]
            expl=[k for k in idx[:-1] if calls[k]["cls"]=="explore"]
            allow={"all":0,"keep1":1,"piggy":0,"run":0}[mode]
            rm=set(expl[allow:])
            if mode=="run": rm={k for k in expl if k-1 in expl and k-1>=idx[0]}
            pack=0; deltas={}; late=defaultdict(float)
            for k in idx[:-1]:
                d=max(0,cx[k+1]-cx[k]); deltas[k]=d
                if k in rm:
                    tool=min(d,sum(len(tc["out"]) for tc in calls[k]["tools"])/CPT)
                    if mode in ("all","keep1"): pack+=tool*keep
                    else:
                        j=k+1
                        while j in rm: j+=1
                        late[j]+=tool*keep
            cur=cx[idx[0]]+pack; prev=None; first=True
            for k in idx:
                if k not in rm:
                    cur+=late.get(k,0)
                    new_cum+=cur; kept+=1
                    if first:
                        # first call of a segment: observed billing + pack written to cache
                        new_bill+=bi[idx[0]]+2*max(0,cur-cx[idx[0]]); first=False
                    else:
                        new_bill+=0.1*prev+2*max(0,cur-prev)
                    prev=cur
                    if k in deltas: cur+=deltas[k]
                else: saved_out+=calls[k]["out_est"]
        res[name]={"cum":new_cum,"bill":new_bill,"calls":kept,"saved_out":saved_out}
    # observed billing under the same idealised cache model, for an unbiased comparison
    base=0
    for k in range(n):
        if k==0 or seg[k]!=seg[k-1]: base+=bi[k]
        else: base+=0.1*cx[k-1]+2*max(0,cx[k]-cx[k-1])
    res["base_model"]={"bill":base}
    return res

def patterns(tc):
    if tc["name"]=="Grep": return [tc["input"].get("pattern","")]
    out=[]
    for cat,p,w in tc.get("ops",[]):
        if p not in ("rg","grep","git grep"): continue
        args=w[2:] if p=="git grep" else w[1:]; i=0
        while i<len(args):
            a=args[i]
            if a=="-e" and i+1<len(args): out.append(args[i+1]); break
            if a in ("-g","--glob","-A","-B","-C","-m","-t","--type","--include","--exclude","--exclude-dir","--max-columns","--max-depth","-d"): i+=2; continue
            if a.startswith("-"): i+=1; continue
            out.append(a); break
        
    return out
IDT=re.compile(r"[A-Za-z_][A-Za-z0-9_]{3,}")
def chains(calls):
    """For each content search that follows earlier searches: where do its terms come from?"""
    C=Counter(); seen_out=set(); seen_pat=set(); have=False
    for c in calls:
        new_out=set(); new_pat=set()
        for tc in c["tools"]:
            ps=patterns(tc)
            if ps:
                terms={t.lower() for p in ps for t in IDT.findall(p.replace("\\b"," ").replace("\\s"," "))}
                if have and terms:
                    fresh=terms-seen_pat
                    if not fresh: C["repeat_terms_only"]+=1
                    elif terms & seen_pat: C["refine(shares a term)"]+=1
                    elif fresh & seen_out: C["hop(term seen in earlier output)"]+=1
                    else: C["new_terms"]+=1
                elif terms: C["first_search"]+=1
                new_pat|=terms
            new_out|={t.lower() for t in IDT.findall(tc["out"])}
        if new_pat: have=True
        seen_out|=new_out; seen_pat|=new_pat
    return C
