import itertools
from math import comb
def rk(rows):
    piv={};r=0
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
def tensor(nv,edges):
    ne=len(edges); return ne+nv,{(1<<k)|(1<<(ne+v))|(1<<(ne+w)) for k,(v,w) in enumerate(edges)}
def stab(n,C):
    idx={}; T=[]; diag=[]
    for i in range(n):
        for j in range(n):
            v=0
            for t in C:
                if t>>i&1:
                    u=t^(1<<i)
                    if not u>>j&1:
                        m=u|(1<<j); v^=1<<idx.setdefault(m,len(idx))
            T.append(v)
            if i==j: diag.append(v)
    return n*n-rk(T), n-rk(diag)
cyc=lambda k,o=0:[(o+i,o+(i+1)%k) for i in range(k)]
pet=[(i,(i+1)%5) for i in range(5)]+[(5+i,5+(i+2)%5) for i in range(5)]+[(i,i+5) for i in range(5)]
G={'C5':(5,cyc(5)),'C5+K2':(7,cyc(5)+[(5,6)]),'2C5':(10,cyc(5)+cyc(5,5)),'C7':(7,cyc(7)),'K33':(6,[(i,3+j) for i in range(3) for j in range(3)]),'Petersen':(10,pet),'K2':(2,[(0,1)]),'P3':(3,[(0,1),(1,2)])}
for name,(nv,ed) in G.items():
    n,C=tensor(nv,ed); s,d=stab(n,C)
    print('%-9s n=%2d n^2=%3d  stabiliser %3d (diagonal part %2d)  orbit dim %3d   slice-rank-k family dims k=2,3,4: %s   cubics %d'%(name,n,n*n,s,d,n*n-s,[comb(n,3)-comb(n-k,3)+k*(n-k) for k in (2,3,4)],comb(n,3)))
