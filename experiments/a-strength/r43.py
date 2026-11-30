# Round 43: cover number of the hard instances Q_T = sum_t y_t * (triple t).
# Compare exact b2 with (a) the coordinate bound: min |S|+|Y'| such that every triple has
# >=2 points in S, or is in Y' and has >=1 point in S; (b) lower bound 2*(max number of
# pairwise disjoint triples) from additivity.
import random, itertools, time
from dc import b2_alg
def coord_bound(n,T):
    best=99
    for r in range(n+1):
        for S in itertools.combinations(range(n),r):
            Ss=set(S); c=r; ok=True
            for t in T:
                h=len(Ss&set(t))
                if h>=2: continue
                if h==1: c+=1
                else: ok=False; break
            if ok: best=min(best,c)
    return best
def packing(T):
    best=0
    for r in range(len(T),0,-1):
        for C in itertools.combinations(T,r):
            if len(set().union(*map(set,C)))==3*r: return r
    return 0
rng=random.Random(3)
allt=None
for trial in range(8):
    n=rng.choice([6,6,7]); m=rng.choice([3,4,5])
    T=rng.sample(list(itertools.combinations(range(n),3)),m)
    if trial==0: n=6; T=[(0,1,2),(3,4,5)]
    if trial==1: n=6; T=[(0,1,2),(3,4,5),(0,3,4),(1,2,5)]
    Q=set()
    for k,t in enumerate(T): Q^={(1<<t[0])|(1<<t[1])|(1<<t[2])|(1<<(n+k))}
    N=n+len(T); t0=time.time()
    b=b2_alg(Q,N,N)[0]
    print('n',n,'triples',len(T),'b2',b,'coord bound',coord_bound(n,T),'2*packing',2*packing(T),'%.1fs'%(time.time()-t0),flush=True)
