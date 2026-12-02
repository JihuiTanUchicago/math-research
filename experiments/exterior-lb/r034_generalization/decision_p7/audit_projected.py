"""Rebuild the exterior pairing from disjoint pairs and audit saved functionals."""
import json
from itertools import combinations
from pathlib import Path


def inspect(support, target):
    assert len(set(support)) == len(support) and all(q.bit_count()==4 and 0<q<2**23 for q in support)
    support = set(support)
    pairs = [sum(1<<v for v in ij) for ij in combinations(range(23),2)]
    basis = {}
    for a in pairs:
        col = sum(1<<j for j,b in enumerate(pairs) if not a&b and (a|b) in support)
        while col:
            k = col.bit_length()-1
            if k not in basis:
                basis[k] = col
                break
            col ^= basis[k]
    return len(basis),len(support & target)%2


if __name__ == "__main__":
    rows = [list(map(int,line.split("support=")[1].split(","))) for line in
            Path("projected-leaf14.log").read_text().splitlines() if line.startswith("dual side=")]
    assert rows[:2] == json.loads(Path("projected-transfer.json").read_text())
    assert rows[:1] == json.loads(Path("projected-common.json").read_text())
    for j,row in enumerate(rows):
        for lam in (2,3):
            target = {sum(1<<x for x in (r,2+i,9+(i+r)%7,16+(lam*i+r)%7))
                      for r in range(2) for i in range(7)}
            rank,val = inspect(row,target)
            print(f"dual={j+1} terms={len(row)} lambda={lam} pairing_rank={rank} target_value={val}")
            if lam==3: assert val==1
    Path("projected-all.json").write_text(json.dumps(rows)+"\n")
