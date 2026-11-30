from dc import *
from pipe import planted, evaluate
import random, itertools, time, math
def flat_rank(Q,N):
    pairs=[(1<<a)|(1<<b) for a in range(N) for b in range(a)]
    idx={p:i for i,p in enumerate(pairs)}
    rows=[0]*len(pairs)
    for m in Q:
        bits=[i for i in range(N) if m>>i&1]
        for a,b in itertools.combinations(bits,2):
            p=(1<<a)|(1<<b); rows[idx[p]]|=1<<idx[m^p]
    return len(rank_basis(rows))
rng=random.Random(99)
for N in (6,7):
    cache={k:subspaces(N,k) for k in range(0,5)}
    monos=[sum(1<<i for i in c) for c in itertools.combinations(range(N),4)]
    viol=0;tight=0;tot=0;gap={}
    for t in range(120):
        if t%2: Q={m for m in monos if rng.random()<rng.choice([0.1,0.3,0.6])}
        else: Q,_=planted(N,rng.choice([2,3]),0.5,rng)
        if not Q: continue
        kb=b2_brute(Q,N,cache) or 5
        lb=math.ceil(flat_rank(Q,N)/(N-1))
        tot+=1; viol+=lb>kb; tight+=lb==kb; gap[kb-lb]=gap.get(kb-lb,0)+1
    print("N",N,"instances",tot,"violations",viol,"tight",tight,"gap dist",gap)
# generic tensors: lower bound growth
for N in (8,10,12,14,16):
    monos=[sum(1<<i for i in c) for c in itertools.combinations(range(N),4)]
    Q={m for m in monos if rng.random()<0.5}
    r=flat_rank(Q,N); print("generic N",N,"flat rank",r,"of",N*(N-1)//2,"=> b2 >=",math.ceil(r/(N-1)),"(trivial upper bound",N-2,")")
# beyond brute force: found cover vs planted cover must give same Z
agree=tot=0
for N,k in [(20,3),(24,3),(24,4)]:
    for _ in range(4):
        Q,Upl=planted(N,k,0.03,rng)
        Om={(1<<i)|(1<<j) for i in range(N) for j in range(i) if rng.random()<0.5}
        t0=time.time(); S=Search(Q,N,k); U=S.run(); t1=time.time()
        z1=evaluate(Om,Q,N,U); z2=evaluate(Om,Q,N,Upl); t2=time.time()
        same=sorted(rank_basis(U))==sorted(rank_basis(Upl))
        tot+=1; agree+=z1==z2
        print(N,k,"|Q|",len(Q),"search %.1fs eval %.1fs"%(t1-t0,(t2-t1)/2),"Z",z1,z2,"same subspace",same,flush=True)
print("consistency",agree,"/",tot)
