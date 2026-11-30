import json, sys, statistics, random
from pathlib import Path
sys.path.insert(0, str(Path.home()/'dev/metodologia/evals/explore'))
from analyze import run_metrics
D = Path.home()/'dev/metodologia/evals/results'/sys.argv[1]
rows=[json.loads(l) for l in open(D/'results.jsonl') if l.strip()]
def billed(u):
    # CLI result usage: 1h writes 2x, read .1x, uncached 1x, output 5x (relative to input price)
    cw=u.get('cache_creation',{}); w1=cw.get('ephemeral_1h_input_tokens',0); w5=cw.get('ephemeral_5m_input_tokens',0)
    return u['input_tokens']+0.1*u['cache_read_input_tokens']+2*w1+1.25*w5+5*u['output_tokens']
def ci(v,reps=2000):
    rng=random.Random(7); m=sorted(statistics.median(rng.choices(v,k=len(v))) for _ in range(reps)); return m[100],m[1900]
idx={}
for r in rows:
    m=run_metrics(D/'streams'/f"{r['cell']}.jsonl")
    r['tok']=m['cum_input']+m['output']; r['calls']=m['calls']; r['bill']=billed(r['usage']); r['time']=r['seconds']+r.get('prep_s',0)
    g=(r.get('verdict') or {}).get('grade'); r['acc']={'correct':1,'partial':.5}.get(g,0) if g else None
    idx[(r.get('case') or r.get('task'),r['variant'],r['model'],r['run'])]=r
def pair(a,b):
    out={}
    for (c,v,mo,ru),r in idx.items():
        if v!=b: continue
        base=idx.get((c,a,mo,ru))
        if base: out.setdefault(mo,[]).append((base,r))
    for mo,ps in sorted(out.items()):
        s=f"{b} vs {a} {mo} n={len(ps)}:"
        for k in ['tok','bill','cost','calls','time']:
            v=[x[k]/y[k]-1 for y,x in ps if y[k]]
            md=statistics.median(v); lo,hi=ci(v); s+=f" {k} {md*100:+.0f}[{lo*100:+.0f},{hi*100:+.0f}]"
        accs=[(y['acc'],x['acc']) for y,x in ps if y['acc'] is not None]
        if accs: s+=f" acc {sum(a for a,_ in accs)/len(accs):.2f}->{sum(b for _,b in accs)/len(accs):.2f}"
        wins=sum(1 for y,x in ps if x['tok']<y['tok']); s+=f" tokwins {wins}/{len(ps)}"
        print(s)
for a,b in [tuple(p.split(':')) for p in sys.argv[2:]]: pair(a,b)
