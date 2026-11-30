from pilot import *
from itertools import product,combinations
E=Exterior(12)
A=E.decode2(13918220);B=E.decode2(818701580)
Q={sum(1<<(3*i+v) for i,v in enumerate((a,b,(a+b)%3,(a+2*b)%3))) for a,b in product(range(3),repeat=2)}
assert all((x&7).bit_count()==1 for x in A|B)
for a in range(3):
    z=1<<a
    T={q^z for q in Q if q&z}
    L=[sum(x^z for x in P if x&z) for P in [A,B]]
    base,_=columns_to_basis(L)
    def red(x):
        for j,(b,w) in sorted(base.items(),reverse=True):
            if x>>j&1:x^=b
        return x
    R=set()
    for m in T:
        P={0}
        for j in indices(m):P=mul(P,{1<<k for k in indices(red(1<<j))})
        R^=P
    G=set()
    for x,y in combinations(R,2):
        if not x&y:G^={x|y}
    print('slice',a,'linears',L,'rank',len(base),'cubic terms',len(R),'gamma2',sorted(G))
    assert G
