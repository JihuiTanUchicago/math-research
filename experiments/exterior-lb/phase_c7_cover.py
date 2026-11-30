from pilot import *
from itertools import combinations,product
from time import monotonic
import sys
E=Exterior(12); F=[13918220,818701580,35184506306580,9077567999967512,2199291691032,2305843558969770508,9126805516,576460769483818004]
Q={sum(1<<(3*i+v) for i,v in enumerate((a,b,(a+b)%3,(a+2*b)%3))) for a,b in product(range(3),repeat=2)}
def subspaces(d,k):
    for piv in combinations(range(d),k):
        cells=[(i,j) for i,p in enumerate(piv) for j in range(p+1,d) if j not in piv]
        base=[1<<p for p in piv]
        for v in range(1<<len(cells)):
            rows=base.copy()
            for k,(i,j) in enumerate(cells):
                if v>>k&1:rows[i]^=1<<j
            yield rows
def go(g,k):
    kill=7<<(3*g);pure=[{q for q in E.decode2(x) if not q&kill} for x in F]
    bb,_=columns_to_basis([sum(1<<i for i,q in enumerate(E.pairs) if q in s) for s in pure]);b=[v for v,w in bb.values()];d=len(b)
    tris=[x for x in masks(12,3) if not x&kill];ix={x:i for i,x in enumerate(tris)};enc=lambda s:sum(1<<ix[q] for q in s)
    T=[enc({q^(1<<(3*g+a)) for q in Q if q&(1<<(3*g+a))}) for a in range(3)]
    V=[1<<i for i in range(12) if not kill>>i&1];columns={};vals={}
    for x in range(1,1<<d):
        z=0
        for i in indices(x):z^=b[i]
        vals[x]=z;columns[x]=[enc(mul({v},E.decode2(z))) for v in V]
    now=monotonic();count=0
    for s in subspaces(d,k):
        count+=1;basis,_=columns_to_basis([c for x in s for c in columns[x]])
        sols=[solve(basis,t) for t in T]
        if None not in sols:
            Bs=[vals[x] for x in s];As=[0]*k;acc=set()
            for a,sol in enumerate(sols):
                for i,j in enumerate(V):
                    for h in range(k):
                        if sol>>(9*h+i)&1:As[h]^=1<<E.pairs.index(j|(1<<(3*g+a)))
            for a,b in zip(As,Bs):acc^=mul(E.decode2(a),E.decode2(b))
            assert acc==Q
            print('FOUND group',g+1,'projection dimension',d,'checked',count,'certificate',list(zip(As,Bs)),flush=True);return True
    print('no cover group',g+1,'projection dimension',d,'checked',count,'seconds',round(monotonic()-now,3),flush=True)
    return False
k=int(sys.argv[1]) if len(sys.argv)>1 else 4
for g in [0,3,1,2]:
    if go(g,k):break
