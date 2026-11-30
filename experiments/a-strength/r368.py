# r368.py (round 358): third product on top of the five-row gadget (R040). Criterion: rows a with T_a in the span.
# P3' = one cross monomial m0; P3 = one or two cross monomials each sharing a variable with m0 (so P3 P3' = 0).
# usage: python3 r368.py p lam gamma part nparts
import sys,time
p=int(sys.argv[1]); lam=int(sys.argv[2]); gam=int(sys.argv[3]); part=int(sys.argv[4]); nparts=int(sys.argv[5])
n=3*p; sh=(1,1,lam)
def tr(v,j): G=v//p; return G*p+(v%p+j*sh[G])%p
def canon(mon): return min(tuple(sorted(tr(v,j) for v in mon)) for j in range(p))
cid={}
def oid(mon):
    c=canon(mon)
    if c not in cid: cid[c]=len(cid)
    return cid[c]
def gens1(mon):
    a,b=mon; out=[]
    for v in range(n):
        if v!=a and v!=b: out.append(1<<oid((v,a,b)))
    return out
Y=lambda i:i%p; Z=lambda i:p+i%p; W=lambda i:2*p+i%p
inv=pow(lam,-1,p); c=lam-1; beta=(-(lam+1)*inv)%p
base=[(Y(0),W(0)),(Y(0),Z(gam)),(Z(c),W(0))]
Trow=[1<<oid((0,p+a,2*p+a)) for a in range(p)]
def reduce_into(basis,v):
    for b in basis: v=min(v,v^b)
    return v
B=[]
def add(basis,gs):
    for g in gs:
        x=reduce_into(basis,g)
        if x: basis.append(x); basis.sort(reverse=True)
for mon in base: add(B,gens1(mon))
# P2 = y_beta w0 + z_c w_c is a sum: generators are sums
g2=[a^b for a,b in zip(gens1((Y(beta),W(0))),gens1((Z(c),W(c))))] if False else None
def gens_sum(mons):
    out=[]
    for v in range(n):
        m=0
        for (a,b) in mons:
            if v!=a and v!=b: m^=1<<oid((v,a,b))
        if m: out.append(m)
    return out
add(B,gens_sum([(Y(beta),W(0)),(Z(c),W(c))]))
rows0=[a for a in range(p) if reduce_into(B,Trow[a])==0]
print('p',p,'lambda',lam,'base rows',rows0,flush=True)
cross=[(u,v) for u in range(n) for v in range(u+1,n) if u//p!=v//p]
G1={m:gens1(m) for m in cross}
nm=lambda i:'yzw'[i//p]+str(i%p); fm=lambda ms:' + '.join(nm(a)+nm(b) for a,b in ms)
best=len(rows0); hist={}; t0=time.time()
for idx,m0 in enumerate(cross):
    if idx%nparts!=part: continue
    Bm=list(B); add(Bm,G1[m0])
    nb=[m for m in cross if m!=m0 and (set(m)&set(m0))]
    cands=[(m,) for m in nb]+[(nb[i],nb[j]) for i in range(len(nb)) for j in range(i+1,len(nb))]
    for P3 in cands:
        Bx=list(Bm)
        gs=G1[P3[0]] if len(P3)==1 else gens_sum(P3)
        for g in gs:
            x=reduce_into(Bx,g)
            if x: Bx.append(x); Bx.sort(reverse=True)
        r=[a for a in range(p) if reduce_into(Bx,Trow[a])==0]
        hist[len(r)]=hist.get(len(r),0)+1
        if len(r)>best or (len(r)>=8 and hist[len(r)]<=5):
            best=max(best,len(r)); print('rows',len(r),r,"| P3 =",fm(P3),"| P3' =",fm([m0]),flush=True)
    if time.time()-t0>400: print('time limit at index',idx,'of',len(cross)); break
print('part',part,'histogram',dict(sorted(hist.items())))
