import itertools,random,collections,time,sys,json
exec(open('r134.py').read().split("tab=collections.Counter(); bad=[]")[0]); rng=random.Random(135); t0=time.time()
E3i={m:i for i,m in enumerate(E3)}
def cv(C):
    v=0
    for m in C: v^=1<<E3i[m]
    return v
def tdim(pairs):
    # pairs: list of (l,m,A,B) with l,m sets (linear forms as sets of single-bit masks), A,B quadric sets
    t=len(pairs); nu=t*(72+18); rows=collections.defaultdict(int); img=[0]*nu
    for k,(l,m,A,B) in enumerate(pairs):
        oa=k*72; ob=oa+36; ol=t*72+k*18; om=ol+9
        for u,q in enumerate(allq):
            for mm_ in pm(B,{q}): rows[mm_]^=1<<(oa+u)     # dA*B
            for mm_ in pm(A,{q}): rows[mm_]^=1<<(ob+u)     # A*dB
            img[oa+u]=cv(pm(m,{q})); img[ob+u]=cv(pm(l,{q}))
        for j in range(9):
            img[ol+j]=cv(pm({1<<j},B)); img[om+j]=cv(pm({1<<j},A))
    N=nullbasis(list(rows.values()),nu); out=[]
    for v in N:
        c=0; b=0
        while v:
            if v&1: c^=img[b]
            v>>=1; b+=1
        out.append(c)
    return rk(out)
def lset(): return lf()
# t = 1
res=collections.Counter(); st1=collections.Counter()
for _ in range(120):
    p,q,r,r2=lf(),lf(),lf(),lf(); A=pm(p,q); B=pm(p,r)^pm(q,r2)
    if rng.random()<0.5: B^=pm(lf(),A and lf()) and set()  # keep simple
    if not A or not B or pm(A,B): continue
    l,m=lf(),lf(); C=pm(l,B)^pm(m,A)
    if not C: continue
    res[tdim([(l,m,A,B)])]+=1; st1[stab(C)]+=1
print('t=1, A = pq, B = pr + qr\': tangent dim of S_1 at planted points',dict(sorted(res.items())),'| stabiliser dims',dict(sorted(st1.items())),'%.0fs'%(time.time()-t0),flush=True)
# t = 2 families
def fam_point(fam):
    while True:
        if fam=='slice2':
            A1=set();A2=set(); B1={q for q in allq if rng.random()<0.5}; B2={q for q in allq if rng.random()<0.5}
        else:
            if fam=='gen': A1={q for q in allq if rng.random()<0.5}; A2={q for q in allq if rng.random()<0.5}
            else:
                p1,p2=lf(),lf(); A1=pm(p1,lf())^pm(p2,lf()); A2=pm(p1,lf())^pm(p2,lf())
                if fam=='low3': p3=lf(); A1^=pm(p3,lf()); A2^=pm(p3,lf())
            if not A1 or not A2: continue
            r1=cols(A1,0); r2=cols(A2,36); comb=collections.defaultdict(int)
            for mo,v in r1.items(): comb[mo]^=v
            for mo,v in r2.items(): comb[mo]^=v
            N=nullbasis(list(comb.values())); v=0
            for b in N:
                if rng.random()<0.5: v^=b
            B1,B2=dec(v)
        L=[{1},{2},{4},{8}]
        C=pm(L[0],B1)^pm(L[1],A1)^pm(L[2],B2)^pm(L[3],A2)
        if C: return [(L[0],L[1],A1,B1),(L[2],L[3],A2,B2)],C
mx=0
for fam in ('slice2','gen','low','low3'):
    d=collections.Counter(); t1=time.time()
    while time.time()-t1<40:
        P,C=fam_point(fam); td=tdim(P); d[(td,stab(C))]+=1; mx=max(mx,td)
    print('t=2',fam,'(tangent dim, stabiliser dim):',dict(sorted(d.items())),flush=True)
print('max tangent dim over all samples',mx,'-> 81 - max =',81-mx)
