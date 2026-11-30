from pilot import *
from time import monotonic
n=8;e=Exterior(n);q=e.enc(xor_planes(n));A=sum(1<<e.pairs.index((1<<i)|(1<<(i+1))) for i in range(0,n,2));cols=e.wedge_cols(A);basis,ker=columns_to_basis(cols)
print('A',A,'rank',len(basis),flush=True)
r=Random(20261130);now=monotonic()
def red(c):
    for j in sorted(basis,reverse=True):
        if c>>j&1:c^=basis[j][0]
    return c
T=[[red(v) for v in row] for row in e.table];target=red(q)
for it in range(30000):
    C=r.getrandbits(e.m);cs=[0]*e.m
    for i in indices(C):
        for j,v in enumerate(T[i]):cs[j]^=v
    D=solve(columns_to_basis(cs)[0],target)
    if D is not None:
        B=solve(basis,q^e.enc(mul(e.decode2(C),e.decode2(D))))
        assert B is not None and mul(e.decode2(A),e.decode2(B))^mul(e.decode2(C),e.decode2(D))==xor_planes(n)
        print('FOUND',it+1,'certificate',[(A,B),(C,D)],'seconds',monotonic()-now,flush=True);break
else:print('NOT FOUND',it+1,'seconds',monotonic()-now,flush=True)
