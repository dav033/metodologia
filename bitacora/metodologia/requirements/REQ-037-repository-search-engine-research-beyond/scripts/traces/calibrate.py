import sys,glob,statistics as st
sys.path.insert(0,"/tmp/req037-traces")
from lib import *
r=[]
for p in glob.glob("/home/david/dev/metodologia/evals/results/*REQ-03*/streams/*.jsonl")+glob.glob("/home/david/dev/metodologia/evals/results/lean-*/streams/*.jsonl"):
    calls,_,_=load(p)
    for k in range(len(calls)-1):
        ch=sum(len(t["out"]) for t in calls[k]["tools"]); d=ctx(calls[k+1]["u"])-ctx(calls[k]["u"])
        if ch>8000 and d>0: r.append(ch/d)
r.sort(); print(len(r), r[len(r)//4], st.median(r), r[3*len(r)//4])
xs=[];ys=[]
for p in glob.glob("/home/david/dev/metodologia/evals/results/*REQ-03*/streams/*.jsonl")+glob.glob("/home/david/dev/metodologia/evals/results/lean-*/streams/*.jsonl"):
    calls,_,_=load(p)
    for k in range(len(calls)-1):
        ch=sum(len(t["out"]) for t in calls[k]["tools"]); d=ctx(calls[k+1]["u"])-ctx(calls[k]["u"])
        if ch and d>0: xs.append(ch); ys.append(d)
mx=st.mean(xs);my=st.mean(ys)
b=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs)
res=[y-(my+b*(x-mx)) for x,y in zip(xs,ys)]
print(len(xs),"chars/token slope",1/b,"intercept tokens",my-b*mx,"r2",1-sum(e*e for e in res)/sum((y-my)**2 for y in ys))
