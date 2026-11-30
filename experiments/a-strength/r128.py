import sys,collections,time,random,itertools,json
exec(open('r125.py').read().split("diag=collections.Counter()")[0])
def rk(rows):
    piv={};r=0
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
E3=[sum(1<<i for i in c) for c in itertools.combinations(range(9),3)]
def ANN3(C):
    rows=[]
    for m in E3:
        v=0
        for t in C:
            if not t&m: v^=1<<(t|m)
        rows.append(v)
    return 84-rk(rows)
def dspan(C):
    D=[]
    for i in range(9):
        v=0
        for t in C:
            if t>>i&1: v^=1<<(t^(1<<i))
        D.append(v)
    return rk(D)
tab=collections.defaultdict(collections.Counter)
for fam in ('gen','low','low3'):
    n=0; t1=time.time()
    while n<200 and time.time()-t1<55:
        if fam=='gen': A1={q for q in allq if rng.random()<0.5}; A2={q for q in allq if rng.random()<0.5}
        else:
            p1,p2=lf(),lf(); A1=pm(p1,lf())^pm(p2,lf()); A2=pm(p1,lf())^pm(p2,lf())
            if fam=='low3': p3=lf(); A1^=pm(p3,lf()); A2^=pm(p3,lf())
        if not A1 or not A2: continue
        ns=nullspace(A1,A2); v=0
        for b in ns:
            if rng.random()<0.5: v^=b
        B1,B2=dec(v); assert not pm(A1,B1)^pm(A2,B2)
        Cp=pm({1},B1)^pm({2},A1)^pm({4},B2)^pm({8},A2)
        if not Cp or dspan(Cp)<9: continue
        lam=2 if killers(Cp,2) else 3 if killers(Cp,3) else 4
        if killers(Cp,1): lam=1
        tab[(fam,lam)][ANN3(Cp)]+=1; n+=1
    print(fam,{k[1]:dict(sorted(v.items())) for k,v in tab.items() if k[0]==fam},flush=True)
r=collections.Counter()
for _ in range(300):
    C={m for m in E3 if rng.random()<0.5}; r[ANN3(C)]+=1
print('random',dict(sorted(r.items())))
D=json.load(open('r125_control.json')); print('control Cp ann3',ANN3(set(D['Cp'])))
