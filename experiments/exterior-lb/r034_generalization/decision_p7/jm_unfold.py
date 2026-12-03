"""Test transfer of orbit-fiber parity certificates to independent pure factors."""
import json
import ast
from itertools import combinations
from pathlib import Path
from random import Random
from jm_fiber import mixed, expand, code_target, edges
from decide import wedge


def affine_system(d,individual=False):
    fixed=[mixed(3,b) for b in range(7)]
    for b,pair in enumerate(fixed):
        for side in range(2):
            if d>>(2*b+side if individual else side)&1: pair[side].add(3)
    target={sum(1<<v for v in q) for q in code_target(7,3)}
    rhs=target^expand(fixed)
    rows={q:0 for q in rhs}
    for i,pair in enumerate(fixed):
        for side in range(2):
            for j,e in enumerate(edges):
                k=(2*i+side)*210+j
                for q in wedge({e},pair[1-side]):
                    rows[q]=rows.get(q,0)|(1<<k)
    bas={}
    for q,x in rows.items():
        y=int(q in rhs)
        while x:
            p=x.bit_length()-1
            if p not in bas:
                bas[p]=x,y
                break
            v,t=bas[p]
            x^=v
            y^=t
        assert x or not y
    return fixed,target,bas


def run(d):
    rng=Random(7400+d)
    fixed,target,bas=affine_system(d)
    cert=set(ast.literal_eval(Path(f"jm-residual3{d}.log").read_text().split("quartets ")[1]))
    for trial in range(1,65):
        sol=rng.getrandbits(2940)
        for p,(v,t) in sorted(bas.items()):
            if (sol&v).bit_count()%2^t: sol^=1<<p
        factors=[[fixed[b][s]|{e for j,e in enumerate(edges) if sol>>((2*b+s)*210+j)&1}
                  for s in range(2)] for b in range(7)]
        errors=expand(factors)^target
        assert all(not m&3 for m in errors)
        if len(errors&cert)%2==0:
            assert errors
            Path(f"jm-unfold{d}.json").write_text(json.dumps([[sorted(a),sorted(b)] for a,b in factors])+"\n")
            print(d,"full linear nullity",2940-len(bas),"trial",trial,"orbit-certificate parity 0",
                  "pure errors",len(errors),"all row-containing errors 0")
            return
    raise RuntimeError("no parity flip observed")


if __name__=="__main__":
    run(1)
    run(2)
