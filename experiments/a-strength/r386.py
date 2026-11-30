# r386.py (round 372; optional 4th argument: also four monomials in P): single orbit product (x-fixing shift) with P' = one monomial m0 and P = 1..3 pure cross monomials
# forming a connected "shares a variable" graph with m0 (each new monomial shares a variable with m0 or an earlier one).
# Requires Tr(P m0) = 0. Counts rows covered by the criterion span Tr(W P) + Tr(W m0).  usage: p lam time
import sys,time
p,lam,TL=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); FOUR=len(sys.argv)>4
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
def gens_sum(mons):
    out=[]
    for v in range(n):
        m=0
        for (a,b) in mons:
            if v!=a and v!=b: m^=1<<oid((v,a,b))
        if m: out.append(m)
    return out
Trow=[1<<oid((0,p+a,2*p+a)) for a in range(p)]
def rows(gs):
    basis=[]
    for g in gs:
        for b in basis: g=min(g,g^b)
        if g: basis.append(g); basis.sort(reverse=True)
    out=[]
    for a in range(p):
        v=Trow[a]
        for b in basis: v=min(v,v^b)
        if v==0: out.append(a)
    return out
cross=[(u,v) for u in range(n) for v in range(u+1,n) if u//p!=v//p]
def rep(m):
    best=None
    for t in range(1,p):
        mm=tuple(sorted((v//p)*p+(v%p*t)%p for v in m)); c=canon(mm)
        if best is None or c<best: best=c
    return best
reps=sorted({rep(m) for m in cross})
def trace_zero(P,m0):
    par={}
    for m in P:
        if set(m)&set(m0): continue
        k=canon(m+m0); par[k]=par.get(k,0)^1
    return not any(par.values())
hist={}; best=(0,None); t0=time.time(); cnt=0
for m0 in reps:
    g0=gens_sum([m0])
    def nbrs(S):
        vs=set(v for m in S for v in m)
        return [m for m in cross if m not in S and (set(m)&vs)]
    L1=nbrs([m0])
    for i1,m1 in enumerate(L1):
        L2=[m for m in nbrs([m0,m1]) if m>m1]
        for P in [(m1,)]+[(m1,m2) for m2 in L2]:
            if not trace_zero(P,m0): continue
            r=rows(g0+gens_sum(list(P))); cnt+=1
            hist[len(r)]=hist.get(len(r),0)+1
            if len(r)>best[0]: best=(len(r),(m0,P,r))
        for m2 in L2:
            for m3 in nbrs([m0,m1,m2]):
                if m3<=m2: continue
                P=(m1,m2,m3)
                if not trace_zero(P,m0): continue
                r=rows(g0+gens_sum(list(P))); cnt+=1
                hist[len(r)]=hist.get(len(r),0)+1
                if len(r)>best[0]: best=(len(r),(m0,P,r))
                if FOUR:
                    for m4 in nbrs([m0,m1,m2,m3]):
                        if m4<=m3: continue
                        P4=(m1,m2,m3,m4)
                        if not trace_zero(P4,m0): continue
                        r=rows(g0+gens_sum(list(P4))); cnt+=1
                        hist[len(r)]=hist.get(len(r),0)+1
                        if len(r)>best[0]: best=(len(r),(m0,P4,r))
        if time.time()-t0>TL: break
    if time.time()-t0>TL: print('time limit'); break
nm=lambda i:'yzw'[i//p]+str(i%p); fm=lambda ms:' + '.join(nm(a)+nm(b) for a,b in ms)
print('p',p,'lambda',lam,'products',cnt,'rows histogram',dict(sorted(hist.items())),'| best',best[0],"P' =",fm([best[1][0]]),'P =',fm(best[1][1]),'rows',best[1][2],'| %.0fs'%(time.time()-t0))
