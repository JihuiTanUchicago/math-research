# r384.py (round 370): library method for the translation h (shift (1,1)): orbit products A B with A, B two cross-type
# monomials each.  For each product: parity vector over h-orbit classes of quartic monomials (Q-classes = diagonals a-b).
# Keep products with at most J junk classes; then CryptoMiniSat selects m products whose XOR equals exactly the p diagonals.
# usage: python3 r384.py p lam J m time
import sys,time,itertools
import pycryptosat
p,lam,J,m=[int(a) for a in sys.argv[1:5]]; TL=float(sys.argv[5])
sh=(1,1,2,(1+lam)%p)
act=lambda v,j:(v//p)*p+(v%p+j*sh[v//p])%p
cross=[(u,v) for u in range(4*p) for v in range(u+1,4*p) if u//p!=v//p]
canon_cache={}
def cls(q):
    q=tuple(sorted(q))
    c=canon_cache.get(q)
    if c is None:
        c=min(tuple(sorted(act(v,j) for v in q)) for j in range(p))
        for j in range(p): canon_cache[tuple(sorted(act(v,j) for v in q))]=c
    return c
Qset={tuple(sorted((a,p+b,2*p+(a+b)%p,3*p+(a+lam*b)%p))) for a in range(p) for b in range(p)}
diag={}
for a in range(p):
    for b in range(p):
        diag[cls((a,p+b,2*p+(a+b)%p,3*p+(a+lam*b)%p))]=(a-b)%p
# anchors: Q monomials up to h (one per diagonal) and their 3 splittings into two cross monomials
anch=[]
for c in diag:
    a,b,cc,d=c
    for (u,v) in (((a,b),(cc,d)),((a,cc),(b,d)),((a,d),(b,cc))):
        anch.append((u,v))
lib={}; t0=time.time(); stats={}
for (m1,m3) in anch:
    for m2 in cross:
        if m2==m1: continue
        for m4 in cross:
            if m4==m3: continue
            par={}
            for x in (m1,m2):
                for y in (m3,m4):
                    if set(x)&set(y): continue
                    c=cls(x+y); par[c]=par.get(c,0)^1
            S=frozenset(c for c,v in par.items() if v)
            junk=[c for c in S if c not in diag]; nq=len(S)-len(junk)
            stats[(nq,len(junk))]=stats.get((nq,len(junk)),0)+1
            if len(junk)<=J and nq>=1:
                key=S
                if key not in lib: lib[key]=(m1,m2,m3,m4)
print('p',p,'lambda',lam,'library: distinct class-sets with <=%d junk classes'%J,len(lib),'| (diagonals, junk) histogram of all products:',dict(sorted(stats.items())),'| %.0fs'%(time.time()-t0),flush=True)
best=max(len([c for c in S if c in diag]) for S in lib)
print('max diagonals in one product with <=%d junk:'%J,best,'| with 0 junk:',max([len(S) for S in lib if all(c in diag for c in S)]+[0]))
# selection
keys=list(lib); S=pycryptosat.Solver(threads=1,time_limit=TL)
x={i:i+1 for i in range(len(keys))}
classes={}
for i,K in enumerate(keys):
    for c in K: classes.setdefault(c,[]).append(x[i])
for c,L in classes.items(): S.add_xor_clause(L,c in diag)
for c in diag:
    if c not in classes: print('diagonal not reachable'); sys.exit()
from pysat.card import CardEnc,EncType
cnf=CardEnc.atmost(lits=list(x.values()),bound=m,top_id=len(keys),encoding=EncType.seqcounter)
for cl in cnf.clauses: S.add_clause(cl)
t1=time.time(); sat,sol=S.solve()
print('selection: at most',m,'orbit products covering all',p,'diagonals exactly ->',{True:'SAT',False:'UNSAT',None:'UNKNOWN'}[sat],'%.0fs'%(time.time()-t1),flush=True)
if sat:
    nm=lambda v:'xyzw'[v//p]+str(v%p)
    for i,K in enumerate(keys):
        if sol[x[i]]:
            m1,m2,m3,m4=lib[K]; print('  (%s + %s)(%s + %s)'%(nm(m1[0])+nm(m1[1]),nm(m2[0])+nm(m2[1]),nm(m3[0])+nm(m3[1]),nm(m4[0])+nm(m4[1])))
