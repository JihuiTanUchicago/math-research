import sys,collections,time,random,itertools,json,math
exec(open('r128.py').read().split("tab=collections.defaultdict")[0])
def stab(C):
    T=[]
    for i in range(9):
        for j in range(9):
            v=0
            for t in C:
                if t>>i&1:
                    u=t^(1<<i)
                    if not u>>j&1: v^=1<<(u|(1<<j))
            T.append(v)
    return 81-rk(T)
t0=time.time(); allmin=99; zero=[]
for fam in ('gen','low','low3'):
    n=0; t1=time.time(); tab=collections.Counter(); nul=[]
    while n<150 and time.time()-t1<60:
        if fam=='gen': A1={q for q in allq if rng.random()<0.5}; A2={q for q in allq if rng.random()<0.5}
        else:
            p1,p2=lf(),lf(); A1=pm(p1,lf())^pm(p2,lf()); A2=pm(p1,lf())^pm(p2,lf())
            if fam=='low3': p3=lf(); A1^=pm(p3,lf()); A2^=pm(p3,lf())
        if not A1 or not A2: continue
        ns=nullspace(A1,A2); nul.append(len(ns)); v=0
        for b in ns:
            if rng.random()<0.5: v^=b
        B1,B2=dec(v); Cp=pm({1},B1)^pm({2},A1)^pm({4},B2)^pm({8},A2)
        if not Cp or dspan(Cp)<9: continue
        s=stab(Cp); tab[s]+=1; n+=1; allmin=min(allmin,s)
        if s==0: zero.append(sorted(Cp))
    print(fam,'stabiliser dim distribution',dict(sorted(tab.items())),'| nullity of (S) system: min %d max %d'%(min(nul),max(nul)),flush=True)
print('MIN stabiliser dim over planted:',allmin,'| count with 0:',len(zero)); json.dump(zero,open('r131_zero.json','w'))
r=collections.Counter()
for _ in range(300):
    C={m for m in E3 if rng.random()<0.5}; r[stab(C)]+=1
print('random cubics stabiliser dim',dict(sorted(r.items())))
