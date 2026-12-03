"""Independently check the emitted OR-of-parities by comparing its dual row space."""
import json
import re
from itertools import combinations
from pathlib import Path
from mixed_joint import emit
from jm_check import check_cert, rows
from compare_check import pair_masks, expand

pairs = list(combinations(range(23), 2))
index = {e:j for j,e in enumerate(pairs)}
names = {s:[[f"{s}{i}_{j}" for j in range(253)] for i in range(7)] for s in "ab"}
coordinates = {(r,v):21*r+v-2 for r in (0,1) for v in range(2,23)}
tokens = {factor[index[e]]:(s,i,1<<k) for s,table in names.items()
          for i,factor in enumerate(table) for e,k in coordinates.items()}
cubic = list(combinations(range(2,23),3))
targets = rows(3)


def canonical(words):
    basis = {}
    for x in words:
        while x:
            k = x & -x
            if k not in basis:
                basis[k] = x
                break
            x ^= basis[k]
    for k in sorted(basis, reverse=True):
        for j in basis:
            if j < k and basis[j] & k:
                basis[j] ^= basis[k]
    return sorted(basis.values())


def audit(cert, rho, zeros):
    # Reconstruct both row functionals on triples, then contract each pure edge.
    selected = {(k//len(cubic), cubic[k%len(cubic)]) for k in cert}
    raw = []
    for u,v in combinations(range(2,23),2):
        raw.append(sum(1<<h for (r,w),h in coordinates.items()
                       if (r,tuple(sorted((u,v,w)))) in selected))
    smt = emit(cert,targets,rho,names,index,zeros)
    actual = {}
    if smt != "(assert false)":
        for atom in re.findall(r"\(xor [^()]*\)|[ab]\d+_\d+", smt):
            terms = re.findall(r"[ab]\d+_\d+",atom)
            s,i,_ = tokens[terms[0]]
            w = 0
            for name in terms:
                a,b,bit = tokens[name]
                assert (a,b)==(s,i) and name not in zeros
                w ^= bit
            actual.setdefault((s,i),[]).append(w)
    before = after = 0
    for s in "ab":
        for i,row in enumerate(names[s]):
            mask = sum(1<<k for e,k in coordinates.items() if row[index[e]] not in zeros)
            want = [] if s=="b" and i<14-rho else [w&mask for w in raw if w&mask]
            got = actual.pop((s,i),[])
            assert canonical(want)==canonical(got)
            before += len(want)
            after += len(got)
    assert not actual
    return before,after


if __name__=="__main__":
    total = [0,0]
    count = 0
    for name,rho in (("jm10",10),("leaf-10-02-180",10),("leaf-10-02-150",10),
                     ("leaf-14-33333333333333-135",14),("leaf-14-33333333333333-160",14)):
        for line in Path(name+".log").read_text().splitlines():
            if not line.startswith("mixed_joint_cut "): continue
            cert = json.loads(line.split(" ",1)[1])
            sizes = audit(cert,rho,set())
            for j,size in enumerate(sizes): total[j]+=size
            count+=1
            if count==1:
                audit(cert,rho,{key for j,key in enumerate(tokens) if j%3})
                audit(cert,rho,set(tokens))
    print("certificates",count,"original parity tests",total[0],"basis parity tests",total[1])
    print("independent row-space checks passed, including partial and total forced-zero substitutions")
