import json, glob, re, collections, statistics
from pathlib import Path
R = Path.home()/'dev/metodologia/evals/results'
V = re.compile(r'\b(pytest|python3? -m (pytest|unittest)|python3? \S*test|npx tsx|npm (run )?test|node --test|tsc|vitest|jest|ruff|npx)\b')
tot=collections.Counter(); per=[]
for f in glob.glob(str(R/'edit-REQ-035-p1-*/streams/*__L__*.jsonl')):
    calls={}; order=[]; tu={}; res={}
    for l in open(f):
        try: e=json.loads(l)
        except: continue
        if e.get('type')=='assistant':
            m=e['message']
            if m['id'] not in calls: calls[m['id']]=[]; order.append(m['id'])
            for c in m.get('content') or []:
                if c.get('type')=='tool_use': calls[m['id']].append(c['id']); tu[c['id']]=(c['name'],json.dumps(c.get('input')))
        elif e.get('type')=='user':
            cont=e['message']['content']
            for c in cont if isinstance(cont,list) else []:
                if c.get('type')=='tool_result':
                    b=c.get('content'); b=b if isinstance(b,str) else json.dumps(b)
                    res[c['tool_use_id']]=(c.get('is_error',False), b[:3000])
    n=len(order); v=0; vfail=0; setup=0
    for i in order:
        ids=calls[i]
        if ids and all(tu[t][0]=='Bash' and V.search(tu[t][1]) for t in ids):
            v+=1
            err=any(res.get(t,(0,''))[0] or re.search(r'not found|No module|ModuleNotFound|cannot find|ERR_MODULE|usage:|No such file', res.get(t,(0,''))[1]) for t in ids)
            vfail+=bool(err)
    tot['runs']+=1; tot['calls']+=n; tot['validate']+=v; tot['validate_err']+=vfail
print(dict(tot))
