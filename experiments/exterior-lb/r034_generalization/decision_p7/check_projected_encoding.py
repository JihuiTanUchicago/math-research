"""Expand the emitted SMT polynomial and compare every bilinear coefficient."""
import json
import re
import argparse
from itertools import combinations
from pathlib import Path
from projected_dual import exact_pairing


def parse(tokens):
    token = next(tokens)
    if token != "(":
        return token
    expr = []
    while True:
        child = parse(tokens)
        if child == ")":
            return expr
        expr.append(child)


def linear(expr):
    if isinstance(expr,str):
        return [expr]
    assert expr[0] == "xor"
    return expr[1:]


parser = argparse.ArgumentParser()
parser.add_argument("--factor-shear",action="store_true")
args=parser.parse_args()
pairs = list(combinations(range(23),2))
masks = [sum(1<<v for v in pair) for pair in pairs]
names = {s:[[f"{s}{i}_{j}" for j in range(len(pairs))] for i in range(7)] for s in "ab"}
target = {sum(1<<v for v in (r,2+b,9+(r+b)%7,16+(r+3*b)%7)) for r in (0,1) for b in range(7)}
for support in json.loads(Path("projected-all.json").read_text()):
    script = exact_pairing(support,target,pairs,names,shear=args.factor_shear)
    tokens = iter(re.findall(r"\(|\)|[^\s()]+",script))
    assertion, expr = parse(tokens)
    assert next(tokens,None) is None and assertion=="assert" and expr[0]=="xor"
    terms = set()
    for op,left,right in expr[1:]:
        assert op=="and"
        for a in linear(left):
            for b in linear(right):
                terms.symmetric_difference_update([(a,b)])
    support = set(support)
    expected = {(aa[j],bb[k]) for aa,bb in zip(names["a"],names["b"])
                for j,m in enumerate(masks) for k,n in enumerate(masks)
                if not m&n and m|n in support}
    assert terms==expected
    print("input occurrences",sum(len(linear(l))+len(linear(r)) for _,l,r in expr[1:]),end=" ")
    print("support",len(support),"bilinear terms",len(terms),"factored products",len(expr)-1,"exact")
