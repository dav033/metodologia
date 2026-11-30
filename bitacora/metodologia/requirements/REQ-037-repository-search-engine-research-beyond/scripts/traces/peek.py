import sys; sys.path.insert(0,'.')
from lib import *; from pathlib import Path; import random
R=Path("/home/david/dev/metodologia/evals/results/edit-REQ-035-p1-sonnet-medium/streams")
for p in sorted(R.glob("*__L__*r1.jsonl"))[:6]:
    calls,_,_=load(p); print("##",p.name, calls[0]["cwd"])
    for c in calls:
        cl=call_class(c)
        print(" ",cl, [ (t["name"], (t["input"].get("command") or t["input"].get("file_path") or t["input"].get("pattern") or "")[:110].replace("\n"," ")) for t in c["tools"]])
