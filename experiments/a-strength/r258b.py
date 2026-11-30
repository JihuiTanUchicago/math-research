import time
src=open('r258.py').read().split("# positive control")[0]; exec(src)
PIS=[]
for code in range(1,1<<15):
    M=[0]*6
    for k,(a,b) in enumerate(idx):
        if code>>k&1: M[a]|=1<<b; M[b]|=1<<a
    if rank(M)==6: PIS.append(code)
i=j=3
C=CR[i]+[{q<<7 for q in c} for c in CR[j]]; prods=[pm(C[a],C[b]) for a,b in idx]
m6={}; e6=lambda s: sum(1<<m6.setdefault(q,len(m6)) for q in s)
vec=[[e6(pm(p,{m})) for m in qm] for p in prods]
print('degree-6 monomials seen',len(m6),'| nonzero vectors',sum(1 for v in vec for x in v if x),'of',15*91)
import random; random.seed(1); bad=0; t0=time.time()
for code in random.sample(PIS,300):
    sup=[k for k in range(15) if code>>k&1]; cols=[0]*91
    for k in sup:
        for m in range(91): cols[m]^=vec[k][m]
    d1=len(annbasis(cols))
    P=set()
    for k in sup: P^=prods[k]
    d2=len(annP(P))
    if d1!=d2: bad+=1
print('300 random pi: fast pipeline vs direct Ann_2 computation, mismatches:',bad,'| time %.1f s'%(time.time()-t0))
code=sum(1<<k for k,ab in enumerate(idx) if ab in ((0,1),(2,3),(4,5)))
sup=[k for k in range(15) if code>>k&1]; cols=[0]*91
for k in sup:
    for m in range(91): cols[m]^=vec[k][m]
print('pi = 01|23|45 on (3,3): dim Ann_2 =',len(annbasis(cols)),'(r257b gave 4)')
