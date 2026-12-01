"""Verify that the recorded prefixes partition every raw 14-digit word at each rank."""
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import json
from cyclic_prefixes import smaller_rotation
from first_digit import actions,relabel_digit


def audit(state):
    by_rank=defaultdict(list)
    owners=defaultdict(list)
    for item in state["pending"]+state["unsat_to_certify"]:
        if item.get("owners"):
            assert item["prefix"]=="3"*14
            owners[item["rho"]].append(tuple(item["owners"]))
        else:
            by_rank[item["rho"]].append(item["prefix"])
    for rho, paths in owners.items():
        paths.sort()
        assert all(len(q)<=42 and all(0<=v<rho for v in q) for q in paths)
        assert all(b[:len(a)]!=a for a,b in zip(paths,paths[1:]))
        assert sum(Fraction(1,rho**len(q)) for q in paths)==1
        by_rank[rho].append("3"*14)
    for item in state["symmetry_skips"]:
        assert smaller_rotation(item["prefix"])==item["shift"]
        by_rank[item["rho"]].append(item["prefix"])
    from incidence_prefix import group, improves
    for item in state.get("incidence_skips", []):
        assert improves(item["prefix"], group()[item["action"]])
        by_rank[item["rho"]].append(item["prefix"])
    perms={p for p,_ in actions(3)}
    assert [min(relabel_digit(d,p) for p in perms) for d in range(4)]==[0,0,0,3]
    for item in state["first_digit_skips"]:
        q=item["prefix"]
        assert q[0] in "12" or (q[0]=="3" and any(c!="3" for c in q))
        by_rank[item["rho"]].append(q)
    for item in state["forced_completions"]:
        q=item["prefix"]
        assert q and all(c=="3" for c in q)
        for index in range(len(q),14):
            by_rank[item["rho"]].extend("3"*index+d for d in "012")
    for rho in range(8,15):
        leaves=sorted(by_rank[rho])
        assert all(0<=len(s)<=14 and set(s)<=set("0123") for s in leaves)
        assert all(not b.startswith(a) for a,b in zip(leaves,leaves[1:]))
        assert sum(Fraction(1,4**len(p)) for p in leaves)==1
        print("rho",rho,"prefix partition verified")
    print("pending:",len(state["pending"]),"unrestricted UNSAT awaiting certification:",len(state["unsat_to_certify"]))


if __name__=="__main__":
    audit(json.loads(Path("frontier.json").read_text()))
