# Sanity check of R119: Q(T) <= m_free(T) := max # support elements pairwise distinct in all coordinates except the free one (min over free factor)
import itertools, random, time
exec(open('r597_q4.py').read().split('def nu(H)')[0])
def mfree(S,free,d):
    others=[f for f in range(d) if f!=free]
    for k in range(len(S),0,-1):
        for M in itertools.combinations(S,k):
            if all(len({e[f] for e in M})==k for f in others): return k
    return 0
rng=random.Random(3); viol=0; tight=0
for t in range(60):
    S=sorted({tuple(rng.randrange(2) for _ in range(4)) for _ in range(rng.randint(2,10))})
    b=min(mfree(S,f,4) for f in range(4))
    if b>=2: continue
    q2=subrank_ge([2]*4,S,b+1); viol+=q2
print("order-4 2x2x2x2 over F2: violations",viol)
rng=random.Random(4); viol=0; cnt=0
for t in range(40):
    S=sorted({tuple(rng.randrange(3) for _ in range(4)) for _ in range(rng.randint(3,12))})
    b=min(mfree(S,f,4) for f in range(4))
    if b>=3: continue
    cnt+=1; viol+=subrank_ge([3]*4,S,b+1)
print("order-4 3^4 over F2:",cnt,"cases, violations",viol)
