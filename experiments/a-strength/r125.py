import random, itertools, time, sys, collections, json, subprocess, os
src=open('r124.py').read().split("tries=0")[0]; exec(src)
allq=[(1<<i)|(1<<j) for i,j in itertools.combinations(range(9),2)]
def lf(): return {1<<j for j in range(9) if rng.random()<0.4} or {1}
def nullspace(A1,A2):
    # unknown bits: B1 coeffs 0..35, B2 coeffs 36..71 ; rows per quartic monomial
    rows=collections.defaultdict(int)
    for u,q in enumerate(allq):
        for m in pm(A1,{q}): rows[m]^=1<<u
        for m in pm(A2,{q}): rows[m]^=1<<(36+u)
    piv={}
    for r in rows.values():
        while r:
            h=r.bit_length()-1
            if h in piv: r^=piv[h]
            else: piv[h]=r; break
    # reduce fully, free vars
    hs=sorted(piv)
    for h in hs:
        for g in hs:
            if g!=h and piv[g]>>h&1: piv[g]^=piv[h]
    free=[u for u in range(72) if u not in piv]; basis=[]
    for f in free:
        v=1<<f
        for h in hs:
            if piv[h]>>f&1: v|=1<<h
        basis.append(v)
    return basis
def dec(v): return {allq[u] for u in range(36) if v>>u&1},{allq[u] for u in range(36) if v>>(36+u)&1}
diag=collections.Counter(); found=None
fam=sys.argv[2]
while time.time()-t0<float(sys.argv[1]) and not found:
    if fam=='gen': A1={q for q in allq if rng.random()<0.5}; A2={q for q in allq if rng.random()<0.5}
    else:
        p1,p2=lf(),lf(); A1=pm(p1,lf())^pm(p2,lf()); A2=pm(p1,lf())^pm(p2,lf())
        if fam=='low3': p3=lf(); A1^=pm(p3,lf()); A2^=pm(p3,lf())
    if not A1 or not A2: continue
    ns=nullspace(A1,A2); diag['nulldim %d'%len(ns)]+=1
    for _ in range(6):
        v=0
        for b in ns:
            if rng.random()<0.5: v^=b
        B1,B2=dec(v)
        if pm(A1,B1)^pm(A2,B2): diag['BAD']+=1; continue
        Cp=pm({1},B1)^pm({2},A1)^pm({4},B2)^pm({8},A2)
        if not Cp: continue
        k=3 if not killers(Cp,3) else 0
        diag['lam>=4' if k else 'lam<=3']+=1
        if k: found=(A1,B1,A2,B2,Cp); break
print(fam,dict(diag),'%.0fs'%(time.time()-t0),flush=True)
if found:
    A1,B1,A2,B2,Cp=found; a=1<<9
    lhs=pm({a},Cp); rhs=pm(pm({a},{1})^A1,pm({a},{2})^B1)^pm(pm({a},{4})^A2,pm({a},{8})^B2)
    print('identity a*C = sum of 2 pairs:',lhs==rhs,'monomials',len(Cp),flush=True)
    while True:
        M=[rng.randrange(1,512) for _ in range(9)]
        if rank(M)==9: break
    C2=subst(Cp,M); json.dump({'Cp':sorted(Cp),'C2':sorted(C2),'A1':sorted(A1),'B1':sorted(B1),'A2':sorted(A2),'B2':sorted(B2),'M':M},open('r125_control.json','w'))
    k4=killers(C2,4); random.Random(1).shuffle(k4); print('after GL9: monomials',len(C2),'3-dim killers',len(killers(C2,3)),'4-dim killers',len(k4),flush=True); n=0; hit=None
    for i in range(0,len(k4),40):
        if time.time()-t0>float(sys.argv[3]): break
        insts=[]
        for B in k4[i:i+40]:
            Tc,L=coordinatise(C2,B); insts+=[([L[0],L[1],L[2],L[3],-2,-2],recoordk(Tc,L,Mm)) for Mm in F28]
        sts=bsat(insts,'r125',tl=5); n+=len(insts)
        if 's SATISFIABLE' in sts: hit=i; break
    print('instances',n,'SAT in batch starting',hit,'%.0fs'%(time.time()-t0),flush=True)
