"""Replay timeout artifacts against an immutable batch frontier. Run in decision_p7."""
import ast
import hashlib
import json
import re
import sys
from pathlib import Path
from zipfile import ZipFile

def collect(frontier, directory, manifest, output):
    state=json.loads(Path(frontier).read_text())
    out=Path(output)
    out.mkdir(exist_ok=True)
    summary=[]
    for art in json.loads(Path(manifest).read_text())["artifacts"]:
        path=Path(directory)/f"{art['id']}.zip"
        if not path.exists(): continue
        digest=hashlib.sha256(path.read_bytes()).hexdigest()
        assert art.get("digest") in (None,"sha256:"+digest)
        idx=int(art["name"].removeprefix("r034-"))
        assert -1<=idx<len(state["pending"])
        leaf={"rho":9,"prefix":"3"*14} if idx==-1 else state["pending"][idx]
        tag="parent9" if idx==-1 else f"leaf{idx}"
        budget=3600 if idx in (-1,0) else 1800
        with ZipFile(path) as z:
            raw=z.read(tag+".log").decode()
            dispatch=z.read("dispatch.log").decode()
        start,end=dispatch.strip().splitlines()
        command=ast.literal_eval(start.removeprefix("START "+tag+" "))
        expected=["decide.py","3",str(leaf["rho"]),"--gauge","--full-word","--cube",leaf["prefix"],"--seconds",str(budget)]
        if leaf.get("owners"):expected+=["--owners",*map(str,leaf["owners"])]
        assert command[1:]==expected
        assert re.fullmatch("END "+tag+r" unknown [\d.]+",end)
        assert [s for s in raw.splitlines() if s in ("sat","unsat","unknown")]==["unknown"]
        assert '(:reason-unknown "timeout")' in raw
        (out/(tag+".log")).write_text(raw)
        summary.append(dict(tag=tag,artifact_id=art["id"],sha256=digest,leaf=leaf,budget=budget,dispatch=dispatch))
    (out/"manifest.json").write_text(json.dumps(summary,indent=2)+"\n")
    print(len(summary),"verified timeout artifacts;",sum(i["budget"] for i in summary)/3600,"budget hours")
if __name__=="__main__":
    collect(*sys.argv[1:])
