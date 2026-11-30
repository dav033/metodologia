"""Independent keep1/all ceiling for edit L runs. Own classifier, own cost model."""
import json, re, sys, statistics
from pathlib import Path
R = Path.home()/'dev/metodologia/evals/results'
EXPL = {'rg','grep','cat','ls','find','head','tail','wc','nl','tree','file','stat','awk','sort','uniq','cut','echo','pwd','cd','true','xargs','basename','dirname','realpath'}
def ctx(u): return u.get('input_tokens',0)+u.get('cache_read_input_tokens',0)+u.get('cache_creation_input_tokens',0)
def bash_explore(cmd):
    cmd = re.sub(r"'[^']*'|\"[^\"]*\"", "Q", cmd)
    if re.search(r'sed\s+-i|[^2&]>\s*[^&/]|\btee\b|\bpython|\bpytest|\bnode\b|\bnpm\b|\bnpx\b|\buv\b|\bgit (commit|add)|\bmv\b|\bcp\b|\brm\b|\bmkdir\b|\bpatch\b', cmd): return False
    for seg in re.split(r'&&|\|\||;|\||\n', cmd):
        w = seg.strip().split()
        if not w: continue
        p = w[0]
        if p == 'sed' and '-n' in w: continue
        if p not in EXPL: return False
    return True
def load(stream):
    calls, order = {}, []
    for line in open(stream):
        try: e = json.loads(line)
        except ValueError: continue
        if e.get('type') == 'assistant':
            m = e['message']; i = m['id']
            if i not in calls: calls[i] = {'u': m.get('usage') or {}, 'tools': []}; order.append(i)
            for c in m.get('content') or []:
                if c.get('type') == 'tool_use': calls[i]['tools'].append((c['name'], c.get('input') or {}))
        elif e.get('type') == 'result': res = e
    return [calls[i] for i in order], res
def kind(c):
    if not c['tools']: return 'answer'
    ks = set()
    for n, inp in c['tools']:
        if n in ('Read','Grep','Glob'): ks.add('x')
        elif n == 'Bash': ks.add('x' if bash_explore(inp.get('command','')) else 'o')
        else: ks.add('o')
    return 'explore' if ks == {'x'} else 'other'
def cost(seq_ctx, outs, first_read):
    # idealised: 1st call: first_read cached, rest written; later: previous ctx read, delta written (1h=2x)
    b = 0; prev = None
    for k, (c, o) in enumerate(zip(seq_ctx, outs)):
        if prev is None: r = min(first_read, c); w = c - r
        else: r = prev; w = max(c - prev, 0)
        b += 0.1*r + 2*w + 5*o; prev = c
    return b
def run(stream, mode):
    calls, res = load(stream)
    n = len(calls); C = [ctx(c['u']) for c in calls]; K = [kind(c) for c in calls]
    tot_out = res['usage']['output_tokens']; vis = [max(c['u'].get('output_tokens',0),1) for c in calls]
    outs = [tot_out*v/sum(vis) for v in vis]
    d = [C[k+1]-C[k] for k in range(n-1)] + [0]   # growth after call k (its output + tool results)
    # files that get edited via Edit/Write: Reads of them must stay (Edit needs prior Read)
    edited = {inp.get('file_path') for c in calls for nm, inp in c['tools'] if nm in ('Edit','MultiEdit')}
    removable = []
    for k in range(n-1):
        if K[k] != 'explore': continue
        if mode == 'keepread' and any(nm == 'Read' and inp.get('file_path') in edited for nm, inp in c_tools(calls[k])): continue
        removable.append(k)
    if mode in ('keep1','keepread') and removable: removable = removable[1:]   # keep the first explore call
    pack = sum(max(d[k] - outs[k], 0) for k in removable)   # tool-result content delivered up front
    newC, newO, shift = [], [], pack
    for k in range(n):
        if k in removable: shift -= d[k]; continue
        newC.append(C[k] + shift); newO.append(outs[k])
    base_t = sum(C) + tot_out; cf_t = sum(newC) + sum(newO)
    fr = calls[0]['u'].get('cache_read_input_tokens',0)
    return cf_t/base_t-1, cost(newC,newO,fr)/cost(C,outs,fr)-1, len(removable), n
def c_tools(c): return c['tools']
mode = sys.argv[1]
T, B, rem, calls = [], [], [], []
st = 0; stc = 0
for d in ['edit-REQ-035-p1-haiku','edit-REQ-035-p1-sonnet-medium','edit-REQ-035-p1-sonnet-high','edit-REQ-035-p1-holdout','edit-REQ-035-p2-long']:
    for l in open(R/d/'results.jsonl'):
        r = json.loads(l)
        if r['variant'] != sys.argv[2]: continue
        t, b, k, n = run(R/d/'streams'/f"{r['cell']}.jsonl", mode)
        T.append(t); B.append(b); rem.append(k); calls.append(n)
print(f"{mode} {sys.argv[2]} n={len(T)} median tok {statistics.median(T)*100:+.1f}% billed {statistics.median(B)*100:+.1f}%  mean tok {statistics.mean(T)*100:+.1f} billed {statistics.mean(B)*100:+.1f}  removed calls med {statistics.median(rem)} of {statistics.median(calls)}")
