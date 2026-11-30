from dc import *
import random, itertools
rng=random.Random(8)
N=6
subs={d:subspaces(N,d) for d in range(0,N+1)}
monos=[sum(1<<i for i in c) for c in itertools.combinations(range(N),4)]
def hide(Q):
    while True:
        M=[rng.randrange(1,1<<N) for _ in range(N)]
        if len(rank_basis(M))==N: return transform(Q,M)
def nu(Q):
    # cache double contractions by standard basis? do direct
    best=N+N
    for d in range(N+1):
        for B in subs[d]:
            vs=[]
            for a,b in itertools.combinations(B,2):
                T2=contract(contract(Q,a),b)
                for x in range(N):
                    v=0
                    for m in contract(T2,1<<x): v^=m
                    if v: vs.append(v)
            best=min(best,N-d+len(rank_basis(vs)))
    return best
viol=0;tot=0;stats={}
for t in range(70):
    if t%2:
        Q={m for m in monos if rng.random()<rng.choice([0.1,0.3,0.6])}
    else:
        k=rng.choice([2,3]); Q=hide({m for m in monos if pc(m&((1<<k)-1))>=2 and rng.random()<0.5})
    if not Q: continue
    b,_,_=b2_alg(Q,N,4); v=nu(Q); tot+=1
    if not (v<=2*b and b<=v): viol+=1; print("VIOLATION",v,b)
    stats[(v,b)]=stats.get((v,b),0)+1
print("instances",tot,"violations",viol,"(nu,b2):",sorted(stats.items()))
