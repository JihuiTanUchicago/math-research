# r377.py (round 362): can ONE spoke linked to the hub yield four rows?  Hub pure part y0 w0 (P' = 0, row 0).
# Spoke (P, P') with termwise P P' = 0: (3+1): P' = m0, P = three monomials each sharing a variable with m0;
# (2+2): P' = m0 + m1, P = m2 + m3, each of m2, m3 sharing a variable with m0 and with m1.
# Symmetry: g (translation) and scalings fix the hub span; m0 is taken up to these.
# usage: python3 r377.py p lam mode(31|22) tlimit
import sys,time
p=int(sys.argv[1]); lam=int(sys.argv[2]); mode=sys.argv[3]; TL=float(sys.argv[4])
n=3*p; sh=(1,1,lam)
def tr(v,j): G=v//p; return G*p+(v%p+j*sh[G])%p
def canon(mon): return min(tuple(sorted(tr(v,j) for v in mon)) for j in range(p))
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
Y=lambda i:i%p; Z=lambda i:p+i%p; W=lambda i:2*p+i%p
Trow=[1<<oid((0,p+a,2*p+a)) for a in range(p)]
def red(basis,v):
    for b in basis: v=min(v,v^b)
    return v
def add(basis,gs):
    for g in gs:
        x=red(basis,g)
        if x: basis.append(x); basis.sort(reverse=True)
B=[]; add(B,gens_sum([(Y(0),W(0))]))
cross=[(u,v) for u in range(n) for v in range(u+1,n) if u//p!=v//p]
def sym_rep(m):
    best=None
    for t in range(1,p):
        mm=tuple(sorted((v//p)*p+(v%p*t)%p for v in m))
        c=min(tuple(sorted(tr(v,j) for v in mm)) for j in range(p))
        if best is None or c<best: best=c
    return best
reps=sorted({sym_rep(m) for m in cross})
G1={m:gens_sum([m]) for m in cross}
nm=lambda i:'yzw'[i//p]+str(i%p); fm=lambda ms:' + '.join(nm(a)+nm(b) for a,b in ms)
hist={}; best=0; t0=time.time(); done=0
def rows_of(Bm,P):
    Bx=list(Bm)
    for g in gens_sum(P):
        x=red(Bx,g)
        if x: Bx.append(x); Bx.sort(reverse=True)
    return [a for a in range(p) if red(Bx,Trow[a])==0]
for m0 in reps:
    if mode=='31':
        Bm=list(B); add(Bm,G1[m0])
        nb=[m for m in cross if m!=m0 and (set(m)&set(m0))]
        for i in range(len(nb)):
            for j in range(i+1,len(nb)):
                for k in range(j+1,len(nb)):
                    P=(nb[i],nb[j],nb[k]); r=rows_of(Bm,P); gain=len(r)-1
                    hist[gain]=hist.get(gain,0)+1
                    if gain>best: best=gain; print('gain',gain,'rows',r,"| P =",fm(P),"| P' =",fm([m0]),flush=True)
            if time.time()-t0>TL: break
    else:
        for m1 in cross:
            if m1==m0: continue
            Bm=list(B); add(Bm,gens_sum([m0,m1]))
            nb=[m for m in cross if m not in (m0,m1) and (set(m)&set(m0)) and (set(m)&set(m1))]
            for i in range(len(nb)):
                for j in range(i+1,len(nb)):
                    P=(nb[i],nb[j]); r=rows_of(Bm,P); gain=len(r)-1
                    hist[gain]=hist.get(gain,0)+1
                    if gain>best: best=gain; print('gain',gain,'rows',r,"| P =",fm(P),"| P' =",fm([m0,m1]),flush=True)
            if time.time()-t0>TL: break
    done+=1
    if time.time()-t0>TL: print('time limit; representatives done',done,'of',len(reps)); break
print('p',p,'lambda',lam,'mode',mode,'representatives',len(reps),'done',done,'histogram of rows gained by the spoke:',dict(sorted(hist.items())))
