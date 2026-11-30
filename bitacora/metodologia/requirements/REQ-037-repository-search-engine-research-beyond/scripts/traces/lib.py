"""Shared parsing: normalize a stream-json run or a transcript into a list of API calls, then classify."""
import json, re, shlex
from collections import Counter, defaultdict
from datetime import datetime

def ctx(u): return int(u.get("input_tokens",0)+u.get("cache_read_input_tokens",0)+u.get("cache_creation_input_tokens",0))
def ts(s): return datetime.fromisoformat(s.replace("Z","+00:00")).timestamp() if s else None

def load(path, transcript=False):
    calls, order, bytool = {}, [], {}
    final = ""; result = None; last_input_ts = None; cwd0 = None
    for line in open(path, errors="replace"):
        try: e = json.loads(line)
        except ValueError: continue
        t = e.get("type")
        if transcript and e.get("isSidechain"): continue
        if transcript and e.get("cwd"): cwd0 = e["cwd"]
        if t == "assistant":
            m = e["message"]; mid = m.get("id")
            if m.get("model") == "<synthetic>": continue
            u = m.get("usage") or {}
            if mid not in calls:
                calls[mid] = {"u": u, "tools": [], "ts": ts(e.get("timestamp")), "end": ts(e.get("timestamp")),
                              "prev": last_input_ts, "model": m.get("model"), "outchars": 0, "cwd": cwd0, "text": ""}
                order.append(mid)
            c0 = calls[mid]
            if u.get("output_tokens",0) >= c0["u"].get("output_tokens",0): c0["u"] = u
            c0["end"] = ts(e.get("timestamp")) or c0["end"]
            for c in m.get("content") or []:
                if c.get("type") == "tool_use":
                    tc = {"name": c.get("name",""), "input": c.get("input") or {}, "out": "", "ts": ts(e.get("timestamp")), "rts": None, "err": False}
                    c0["tools"].append(tc); bytool[c["id"]] = tc
                    c0["outchars"] += len(json.dumps(tc["input"]))
                elif c.get("type") == "text":
                    c0["outchars"] += len(c.get("text",""))
                    if c.get("text","").strip(): final = c["text"]; c0["text"] += c["text"]
        elif t == "user":
            if e.get("timestamp"): last_input_ts = ts(e["timestamp"])
            content = (e.get("message") or {}).get("content")
            if isinstance(content, list):
                for c in content:
                    if c.get("type") == "tool_result" and c.get("tool_use_id") in bytool:
                        b = c.get("content")
                        if isinstance(b, list):
                            b = "\n".join(x.get("text","") if x.get("type")=="text" else f"[{x.get('type')}]" for x in b)
                        tc = bytool[c["tool_use_id"]]; tc["out"] = b or ""; tc["err"] = bool(c.get("is_error"))
                        tc["rts"] = ts(e.get("timestamp"))
        elif t == "system" and e.get("subtype") == "init":
            cwd0 = e.get("cwd")
        elif t == "result":
            result = e
    out=[calls[i] for i in order if ctx(calls[i]["u"]) > 0]
    for c in out: c["cwd"]=c["cwd"] or cwd0
    return out, final, result

SEARCH = {"rg","grep","egrep","fgrep","find","fd","ls","tree","wc","du","stat","file","which","ag","locate","realpath","readlink","dirname","basename","type","whereis"}
READ = {"cat","sed","head","tail","nl","awk","less","bat","jq","cut"}
VALID = {"pytest","tsc","eslint","vitest","jest","ruff","mypy","playwright","cargo","node","deno","bun","npx","npm","pnpm","yarn","make","shellcheck","pyright","biome","prettier","next","tsx"}
GITRO = {"status","log","diff","show","branch","blame","remote","rev-parse","ls-files","grep","describe","reflog","worktree","stash","config","merge-base","rev-list","cat-file","ls-remote","shortlog","ls-tree"}
NOISE = {"cd","echo","printf","true","false","export","set","sort","uniq","tr","column","pwd","date","exit","return","wait","test","[","[[","fi","done","esac","else","source",".","local","read","break","continue","}","{","(",")","seq","paste","comm","tac","rev","xxd","env","unset","shift","trap"}

def split_top(cmd, seps):
    out, buf, q, i = [], "", None, 0
    while i < len(cmd):
        ch = cmd[i]
        if q:
            buf += ch
            if ch == q and (q == "'" or cmd[i-1] != "\\"): q = None
        elif ch in "\"'": q = ch; buf += ch
        elif ch == "\\" and i+1 < len(cmd): buf += cmd[i:i+2]; i += 1
        else:
            for s in seps:
                if cmd.startswith(s, i): out.append(buf); buf = ""; i += len(s)-1; break
            else: buf += ch
        i += 1
    out.append(buf)
    return [x.strip() for x in out if x.strip()]

HERE = re.compile(r"<<-?\s*(['\"]?)([A-Za-z_]\w*)\1")
def strip_heredocs(cmd):
    lines = cmd.split("\n"); keep=[]; bodies=[]; i=0
    while i < len(lines):
        l = lines[i]; m = HERE.search(l); keep.append(l)
        if m:
            tag = m.group(2); body=[]; i+=1
            while i < len(lines) and lines[i].strip()!=tag: body.append(lines[i]); i+=1
            bodies.append((l,"\n".join(body)))
        i+=1
    return "\n".join(keep), bodies

def words(seg):
    try: return shlex.split(seg, comments=True)
    except ValueError: return seg.split()

def bash_ops(cmd):
    """Return list of (category, program, words). category: search read edit validate state script other"""
    cmd, bodies = strip_heredocs(cmd.replace("\\\n"," "))
    ops=[]
    for l, body in bodies:
        if re.search(r"\b(python3?|node)\b", l):
            if re.search(r"write_text|\.write\(|writeFile|open\([^)]*['\"][wa]['\"]|os\.replace|shutil\.", body): ops.append(("edit","heredoc-write",[]))
            else: ops.append(("script","heredoc-script",[]))
        elif re.search(r">\s*\S+", HERE.sub("",l)) : ops.append(("edit","heredoc-file",[]))
    for seg in split_top(cmd, ["\n","&&","||",";"]):
        pipes = split_top(seg, ["|"])
        if not pipes: continue
        w = words(pipes[0])
        while w and (re.match(r"^[A-Za-z_]\w*=", w[0]) or w[0] in {"do","then","if","while","!","time","sudo","nohup","rtk","exec","{","(","elif","command","nice","for"} ):
            if w[0]=="for": w=[]; break
            w = w[1:]
        if w and w[0]=="timeout": w = w[2:]
        if not w: continue
        p = w[0].lstrip("(").split("/")[-1]
        redir = re.search(r"(?<![0-9&=<>-])>{1,2}\s*(?!/dev/null|&)[\w~$./\"'-]+", re.sub(r"'[^']*'|\"[^\"]*\"", "''", pipes[0]))
        if HERE.search(pipes[0]): continue
        if redir and p in {"cat","echo","printf","tee"}: ops.append(("edit",p,w)); continue
        if p in NOISE: continue
        if p == "sed" and any(a.startswith("-i") for a in w[1:]): ops.append(("edit","sed -i",w))
        elif p in {"apply_patch","tee","patch","mv","cp","rm","mkdir","touch","chmod","ln"}: ops.append(("edit" if p in {"apply_patch","patch","tee"} else "fsop",p,w))
        elif p == "git":
            rest=w[1:]
            while rest and rest[0].startswith("-"):
                rest = rest[2:] if rest[0] in {"-C","-c"} else rest[1:]
            sub = rest[0] if rest else ""
            if sub in {"grep","ls-files"}: ops.append(("search","git "+sub,w))
            elif sub in GITRO: ops.append(("state","git "+sub,w))
            else: ops.append(("vcswrite","git "+sub,w))
        elif p in {"python","python3","uv"}:
            s=" ".join(w)
            if re.search(r"unittest|pytest|ruff|compileall|py_compile|mypy|\btest", s): ops.append(("validate",p,w))
            else: ops.append(("script",p,w))
        elif p in VALID: ops.append(("validate",p,w))
        elif p in SEARCH: ops.append(("search",p,w))
        elif p in READ: ops.append(("read",p,w))
        else: ops.append(("state",p,w))
    return ops

OUTSIDE = re.compile(r"(^|[\s'\"=])(/tmp/|/var/|/proc/|/etc/|~/\.claude|/home/\w+/\.claude)|\.log\b|\.output\b")
def tool_ops(tc):
    n, i = tc["name"], tc["input"]
    if n in {"Grep","Glob","LS"}: return [("search",n,[])]
    if n in {"Read"}: return [("read","Read",[])]
    if n in {"Edit","Write","MultiEdit","NotebookEdit"}: return [("edit",n,[])]
    if n in {"Bash","bash"}: return bash_ops(i.get("command",""))
    if n.startswith("mcp__"):
        low=n.lower()
        if re.search(r"serena|codegraph", low):
            if re.search(r"replace|insert|rename|edit|write|create|delete", low): return [("edit",n,[])]
            return [("search",n,[])]
        return [("other",n,[])]
    return [("other",n,[])]

def call_class(c):
    if not c["tools"]: return "answer/text"
    cats=[]; 
    for tc in c["tools"]:
        o=tool_ops(tc); tc["ops"]=o
        cats += [x[0] for x in o] or ["state"]
    s=set(cats)
    if "edit" in s: return "edit"
    if "validate" in s: return "validate"
    if "vcswrite" in s: return "vcs-write"
    if s <= {"search","read"} or (s & {"search","read"} and s <= {"search","read","state"} and sum(x in ("search","read") for x in cats) >= sum(x=="state" for x in cats)):
        # exploration of source; reads of logs / tmp outputs count as state inspection
        blob=" ".join(json.dumps(tc["input"]) for tc in c["tools"])
        if c.get("cwd"): blob=blob.replace(c["cwd"],".")
        return "inspect-state" if OUTSIDE.search(blob) and "/.cache/metodologia-bench" not in blob else "explore"
    if s & {"state"}: return "inspect-state"
    if "script" in s: return "script"
    return "other"

def tool_kind(tc):
    cats={x[0] for x in tc.get("ops") or tool_ops(tc)}
    if not cats: return "other"
    if cats=={"search"}: return "search-only"
    if cats=={"read"}: return "read-only"
    if cats<={"search","read"}: return "search+read"
    if "edit" in cats: return "edit"
    if "validate" in cats: return "validate"
    if cats & {"search","read"}: return "explore+other"
    return "other"

# ---- ranges read ----
EXT = re.compile(r"\.(py|ts|tsx|js|jsx|mjs|cjs|json|md|toml|ya?ml|sh|sql|css|html|txt|lua|conf|rs|go|log)$")
def ranges(tc):
    """[(file, start, end)] of file content displayed by this tool call (parsed from arguments)."""
    n,i=tc["name"],tc["input"]
    if tc["err"]: return []
    if n=="Read":
        f=i.get("file_path","")
        if not f: return []
        a=int(i.get("offset") or 1); b=a+int(i["limit"])-1 if i.get("limit") else a+max(0,tc["out"].count("\n"))
        return [(f,a,b)]
    if n not in {"Bash","bash"}: return []
    cmd=i.get("command",""); out=[]
    cwd=""
    m=re.match(r"\s*cd\s+([^\s;&]+)",cmd)
    if m: cwd=m.group(1).strip("'\"").rstrip("/")
    def full(f): return f if f.startswith(("/","~")) or not cwd else cwd+"/"+f.removeprefix("./")
    stripped,_=strip_heredocs(cmd)
    for seg in split_top(stripped,["\n","&&","||",";"]):
        pipes=split_top(seg,["|"]); w=words(pipes[0]) if pipes else []
        if not w or w[0] not in {"cat","sed","head","tail","nl"}: continue
        if ">" in seg.replace("2>/dev/null","").replace("2>&1","") and w[0]=="cat" and re.search(r"(?<![0-9])>",pipes[0]): continue
        files=[x for x in w[1:] if EXT.search(x) and not x.startswith("-") and "*" not in x and "$" not in x]
        a,b=1,10**6
        if w[0]=="sed":
            m=re.search(r"(\d+)(?:,(\d+))?p",seg)
            if not m or "-n" not in w: continue
            a=int(m.group(1)); b=int(m.group(2) or a)
        elif w[0]=="head":
            m=re.search(r"-n?\s*(\d+)",pipes[0]); b=int(m.group(1)) if m else 10
        elif w[0]=="tail":
            continue
        elif len(pipes)>1:
            m=re.match(r"sed -n ['\"]?(\d+),(\d+)p",pipes[1]); h=re.match(r"head\s+-n?\s*(\d+)",pipes[1])
            if m: a,b=int(m.group(1)),int(m.group(2))
            elif h: b=int(h.group(1))
            elif re.match(r"(grep|rg)",pipes[1]): continue
        for f in files: out.append((full(f),a,b))
    return out

LINENO = re.compile(r"^(?:[\w./@\[\]()-]+[:-])?\s*\d+(?:[\t:→-])\s?")
def norm_lines(text):
    for l in text.split("\n"):
        s=LINENO.sub("",l).strip()
        yield s, len(l)+1
