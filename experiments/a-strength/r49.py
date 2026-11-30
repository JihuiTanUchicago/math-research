# Round 49. (a) Hardness with trivial Q: exact cover by triples (point degrees <= 3)
# reduces to Z(Omega, Q) with Q a sum of pairwise DISJOINT quartic monomials.
# Each point x of degree d gets d copies (one per triple) and d-1 auxiliary vertices,
# joined by the bipartite graph with matrix I_1 (d=2: [[1],[1]]) or [[1,0],[0,1],[1,1]] (d=3):
# every maximal minor is 1 over F2, so the free copies can be matched in an odd number of
# ways exactly when one copy is taken by its monomial.
# (b) cut rank lower bound check on Q_T: rank >= crossing/(2 d).
import random, itertools, sys
sys.setrecursionlimit(10000)
def parity_partitions(F,N):
    by=[[] for _ in range(N)]
    for m in F: by[(m&-m).bit_length()-1].append(m)   # index by lowest variable
    full=(1<<N)-1
    from functools import lru_cache
    @lru_cache(None)
    def rec(cov):
        if cov==full: return 1
        v=(~cov&full); v=(v&-v).bit_length()-1
        r=0
        for m in by[v]:
            if m&cov==0: r^=rec(cov|m)
        return r
    return rec(0)
def exact_cover_parity(n,T):
    r=0
    for k in range(len(T)+1):
        for C in itertools.combinations(T,k):
            if 3*k==n and len(set().union(*map(set,C)))==n: r^=1
    return r
def build(n,T):
    deg=[sum(1 for t in T if i in t) for i in range(n)]
    idx={}; N=0
    def var(key):
        nonlocal N
        if key not in idx: idx[key]=N; N+=1
        return idx[key]
    F=set()
    for k,t in enumerate(T):
        F.add((1<<var(('y',k)))|sum(1<<var(('c',i,k)) for i in t))
    for i in range(n):
        ks=[k for k,t in enumerate(T) if i in t]; d=len(ks)
        if d==2:
            a=var(('a',i,0))
            for k in ks: F.add((1<<a)|(1<<var(('c',i,k))))
        if d==3:
            a0=var(('a',i,0)); a1=var(('a',i,1))
            for (k,row) in zip(ks,[(1,0),(0,1),(1,1)]):
                if row[0]: F.add((1<<a0)|(1<<var(('c',i,k))))
                if row[1]: F.add((1<<a1)|(1<<var(('c',i,k))))
    ys=[var(('y',k)) for k in range(len(T))]
    if (len(T)-n//3)%2: ys.append(var(('dummy',)))
    for a,b in itertools.combinations(ys,2): F.add((1<<a)|(1<<b))
    return F,N
rng=random.Random(8); bad=0; tot=0; ones=0
while tot<60:
    n=6; m=rng.choice([3,4,5,6]); T=rng.sample(list(itertools.combinations(range(n),3)),m)
    deg=[sum(1 for t in T if i in t) for i in range(n)]
    if max(deg)>3 or min(deg)<1: continue
    F,N=build(n,T); z=parity_partitions(F,N); e=exact_cover_parity(n,T)
    tot+=1; bad+=(z!=e); ones+=e
print('gadget reduction: mismatches',bad,'/',tot,' (instances with odd count:',ones,')')
