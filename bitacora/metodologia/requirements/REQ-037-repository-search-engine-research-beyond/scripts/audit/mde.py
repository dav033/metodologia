import json, sys, math, statistics
from pathlib import Path
sys.path.insert(0, str(Path.home()/'dev/metodologia/evals/explore'))
from analyze import run_metrics
R = Path.home()/'dev/metodologia/evals/results'
def billed(u):
    cw=u.get('cache_creation',{})
    return u['input_tokens']+0.1*u['cache_read_input_tokens']+2*cw.get('ephemeral_1h_input_tokens',0)+1.25*cw.get('ephemeral_5m_input_tokens',0)+5*u['output_tokens']
def load(dirs):
    idx={}
    for d in dirs:
        for l in open(R/d/'results.jsonl'):
            r=json.loads(l); m=run_metrics(R/d/'streams'/f"{r['cell']}.jsonl")
            r['tok']=m['cum_input']+m['output']; r['bill']=billed(r['usage'])
            idx[(d,r.get('case') or r.get('task'),r['variant'],r['model'],r['run'])]=r
    return idx
def sd(idx,a,b,k):
    v=[]
    for (d,c,var,mo,ru),r in idx.items():
        if var==b and (d,c,a,mo,ru) in idx: v.append(math.log(r[k]/idx[(d,c,a,mo,ru)][k]))
    return len(v), statistics.stdev(v)
E=['edit-REQ-035-p1-haiku','edit-REQ-035-p1-sonnet-medium','edit-REQ-035-p1-sonnet-high','edit-REQ-035-p1-holdout']
for name,dirs,a,b in [('edit L vs A',E,'A','L'),('explore H vs A',['lean-REQ-034-combined'],'A-builtin','H-lean'),('explore HE vs H',['lean-REQ-034-combined'],'H-lean','HE1000')]:
    idx=load(dirs)
    for k in ['tok','bill']:
        n,s=sd(idx,a,b,k)
        mde=(1.645+0.84)*s/math.sqrt(n)
        need=lambda eff: math.ceil(((1.645+0.84)*s/abs(math.log(1-eff)))**2)
        print(f"{name} {k}: n={n} sd(log ratio)={s:.2f} MDE@n={1-math.exp(-mde):.0%}  pairs needed for 10%: {need(.10)}  for 15%: {need(.15)}")
