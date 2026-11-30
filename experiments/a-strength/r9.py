from dc import *
import random, itertools, sys, time
rng=random.Random(9)
def setup(N):
    return {d:subspaces(N,d) for d in range(N+1)}
def tables(Q,N):
    c={}
    for a in range(N):
        Ta=contract(Q,1<<a)
        for b in range(N):
            Tab=contract(Ta,1<<b)
            for x in range(N):
                v=0
                for m in contract(Tab,1<<x): v^=m
                c[a,b,x]=v
    return c
def bil(c,N,w1,w2,x):
    v=0
    for a in range(N):
        if w1>>a&1:
            for b in range(N):
                if w2>>b&1: v^=c[a,b,x]
    return v
def altmin(Q,N,subs,iters=6):
    c=tables(Q,N); full=[1<<i for i in range(N)]
    allsubs=[B for d in range(N+1) for B in subs[d]]
    def best_other(W1):
        # maps g_{b1,x}: w2 -> vector ; precompute images of basis vectors
        img={(b1,x,j):bil(c,N,b1,1<<j,x) for b1 in W1 for x in range(N) for j in range(N)}
        best=None
        for B in allsubs:
            vs=[]
            for b1 in W1:
                for x in range(N):
                    for b2 in B:
                        v=0
                        for j in range(N):
                            if b2>>j&1: v^=img[b1,x,j]
                        if v: vs.append(v)
            S=rank_basis(vs); val=N-len(B)+len(S)
            if best is None or val<best[0]: best=(val,B,S)
        return best
    W1=full; prev=None
    for it in range(iters):
        val,W2,S=best_other(W1)
        obj=(N-len(W1))+val
        if prev is not None and obj>=prev: break
        prev=obj; last=(W1,W2,S)
        W1,W2=W2,W1  # symmetric roles (Q alternating): now optimise the other side
        W1=last[1]
    W1,W2,S=last
    # isotropic space: W1 ∩ W2 ∩ S^perp
    cand=[w for w in range(1,1<<N)]
    def inspan(w,B):
        for b in rank_basis(B): w=min(w,w^b)
        return w==0
    Wpp=rank_basis([w for w in cand if inspan(w,W1) and inspan(w,W2) and all(pc(w&s)%2==0 for s in S)])
    # verify isotropy: Q(w1,w2,w3,x)=0
    ok=all(pc(bil(c,N,a,b,x)&d)%2==0 for a in Wpp for b in Wpp for d in Wpp for x in range(N))
    return prev,N-len(Wpp),ok
if __name__=="__main__":
    N=6; subs=setup(N)
    monos=[sum(1<<i for i in c) for c in itertools.combinations(range(N),4)]
    def hide(Q):
        while True:
            M=[rng.randrange(1,1<<N) for _ in range(N)]
            if len(rank_basis(M))==N: return transform(Q,M)
    stats={};bad=0;tot=0
    for t in range(60):
        if t%2: Q={m for m in monos if rng.random()<rng.choice([0.1,0.3,0.6])}
        else:
            k=rng.choice([2,3]); Q=hide({m for m in monos if pc(m&((1<<k)-1))>=2 and rng.random()<0.5})
        if not Q: continue
        b,_,_=b2_alg(Q,N,4); obj,kalt,ok=altmin(Q,N,subs)
        tot+=1; bad+=(not ok) or kalt<b
        stats[(b,kalt)]=stats.get((b,kalt),0)+1
    print("N=6 instances",tot,"invalid",bad,"(b2, codim found by alt-min):",sorted(stats.items()))
