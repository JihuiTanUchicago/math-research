# r398.py (round 386): exhaustive single orbit product (x-fixing shift) with P' = one cross monomial m0 (up to translation
# and scaling) and P = two cross monomials (ALL pairs, connected or not), Tr(P m0) = 0. Max rows by the criterion.
# usage: python3 r398.py p lam
import sys,time
p,lam=int(sys.argv[1]),int(sys.argv[2])
n=3*p; sh=(1,1,lam)
def tr(v,j): G=v//p; return G*p+(v%p+j*sh[G])%p
cc={}
def canon(mon):
    mon=tuple(sorted(mon)); c=cc.get(mon)
    if c is None:
        T=[tuple(sorted(tr(v,j) for v in mon)) for j in range(p)]; c=min(T)
        for t in T: cc[t]=c
    return c
cid={}
def oid(mon):
    c=canon(mon)
    if c not in cid: cid[c]=len(cid)
    return cid[c]
cross=[(u,v) for u in range(n) for v in range(u+1,n) if u//p!=v//p]
G1={}
for m in cross:
    a,b=m; G1[m]=[1<<oid((t,a,b)) for t in range(n) if t!=a and t!=b]
Trow=[1<<oid((0,p+a,2*p+a)) for a in range(p)]
def rep(m):
    best=None
    for t in range(1,p):
        mm=tuple(sorted((v//p)*p+(v%p*t)%p for v in m)); c=canon(mm)
        if best is None or c<best: best=c
    return best
reps=sorted({rep(m) for m in cross})
def red(B,v):
    for b in B: v=min(v,v^b)
    return v
def basis_of(gs):
    B=[]
    for g in gs:
        x=red(B,g)
        if x: B.append(x); B.sort(reverse=True)
    return B
hist={}; t0=time.time(); best=(0,None)
for m0 in reps:
    B0=basis_of(G1[m0])
    for i,m1 in enumerate(cross):
        if m1==m0: continue
        B1=basis_of(B0+G1[m1]) if False else None
        for m2 in cross[i+1:]:
            if m2==m0: continue
            # trace condition Tr(P m0) = 0: each m in P shares a variable with m0, or the two quartic classes cancel
            k1=None if set(m1)&set(m0) else canon(m1+m0)
            k2=None if set(m2)&set(m0) else canon(m2+m0)
            if (k1 is None)!=(k2 is None) or (k1 is not None and k1!=k2): continue
            # P = m1 + m2: generators are Tr(t (m1 + m2))
            gs=[]
            for t in range(n):
                v=0
                if t not in m1: v^=1<<oid((t,)+m1)
                if t not in m2: v^=1<<oid((t,)+m2)
                if v: gs.append(v)
            B=basis_of(B0+gs)
            r=sum(1 for a in range(p) if red(B,Trow[a])==0)
            hist[r]=hist.get(r,0)+1
            if r>best[0]: best=(r,(m0,m1,m2))
nm=lambda i:'yzw'[i//p]+str(i%p)
m0,m1,m2=best[1]
print('p',p,'lambda',lam,'products',sum(hist.values()),'rows histogram',dict(sorted(hist.items())),'| best',best[0],"P' =",nm(m0[0])+nm(m0[1]),'P =',nm(m1[0])+nm(m1[1]),'+',nm(m2[0])+nm(m2[1]),'| %.0fs'%(time.time()-t0),flush=True)
