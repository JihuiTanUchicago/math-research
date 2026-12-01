"""Enumerate the boxes independently and compare their contractions."""
from itertools import combinations, product
from pure_probes import probes
from ast import literal_eval
from pathlib import Path


def row_target(lam,r):
    return {(2+b,9+(r+b)%7,16+(r+lam*b)%7) for b in range(7)}


def gf8(a,b):
    value=0
    while b:
        if b&1: value ^= a
        a <<= 1
        if a&8: a ^= 11
        b >>= 1
    return value


def visible(columns,box):
    for left,right in combinations(box,2):
        value=0
        for a,b in product(left,right):
            value ^= columns.get((a,b),0)
        if value: return True
    return False


def main():
    factors=literal_eval(Path("probe-full-control2.log").read_text().split("Verified SAT witness: ")[1])
    columns={}
    for i,F in enumerate(side for pair in factors for side in pair):
        for mask in F:
            pair=tuple(j for j in range(23) if mask>>j&1)
            columns[pair]=columns.get(pair,0)^(1<<i)
    toy={(2+i,9+j):gf8(i+1,j+1) for i in range(7) for j in range(7)}
    for lam in (2,3):
        rows=[row_target(lam,r) for r in (0,1)]
        raw={(r,*q) for r,row in enumerate(rows) for q in row}
        expected=set()
        for axis in range(3):
            for a,b in product(range(7),repeat=2):
                for mask in range(1,128):
                    sides=iter((a,b))
                    box=tuple(tuple(2+7*i+j for j in range(7) if mask>>j&1)
                              if i==axis else (2+7*i+next(sides),) for i in range(3))
                    if any(len(set(product(*box))&row)%2 for row in rows):
                        expected.add(box)
        assert expected==set(probes(raw))
        short=probes(raw,False)
        assert all(visible(toy,box) for box in short)
        failures=sum(not visible(toy,box) for box in expected)
        assert failures>0
        if lam==2: assert all(visible(columns,box) for box in expected)
        print("lambda",lam,"exact box-set check",len(expected),"short checks",len(short),
              "synthetic failed full checks",failures)
    print("harmonic witness passes every full probe")


if __name__=="__main__":
    main()
