"""Round 1121: block families for the negation-limited Clique bound (R256).
Builds a linear, triangle-closed R-uniform family on m points (any two blocks share <= 1 point; every triangle of
the union graph H lies inside one block) by random choice + deletion, and verifies both properties directly on H.
Also brute-forces Lemma S on a tiny family: every k-clique (k >= 3) of a union of blocks lies in one block."""
import random, itertools, sys, math
def build(m,R,N0,seed):
    rnd=random.Random(seed)
    B=[frozenset(rnd.sample(range(m),R)) for _ in range(N0)]
    alive=set(range(N0))
    # bad pairs
    owner={}
    for i in range(N0):
        for e in itertools.combinations(sorted(B[i]),2):
            owner.setdefault(e,[]).append(i)
    for e,L in owner.items():
        L=[i for i in L if i in alive]
        for i in L[1:]: alive.discard(i)
    # bad triangles: three alive blocks pairwise meeting in distinct points
    def edges_alive():
        own={}
        for i in alive:
            for e in itertools.combinations(sorted(B[i]),2): own[e]=i
        return own
    changed=True
    while changed:
        changed=False
        own=edges_alive(); adj={}
        for (u,v) in own: adj.setdefault(u,set()).add(v); adj.setdefault(v,set()).add(u)
        for (u,v),i in list(own.items()):
            for w in adj[u]&adj[v]:
                a=own[tuple(sorted((u,w)))]; b=own[tuple(sorted((v,w)))]
                if not (a==b==i):
                    victim=max(i,a,b) if len({i,a,b})>1 else i
                    if victim in alive: alive.discard(victim); changed=True
            if changed: break
    return [B[i] for i in sorted(alive)]
def verify(m,fam):
    own={}
    for j,Q in enumerate(fam):
        for e in itertools.combinations(sorted(Q),2):
            if e in own: return False,"not linear"
            own[e]=j
    adj={}
    for (u,v) in own: adj.setdefault(u,set()).add(v); adj.setdefault(v,set()).add(u)
    for (u,v),j in own.items():
        for w in adj[u]&adj[v]:
            if own[tuple(sorted((u,w)))]!=j or own[tuple(sorted((v,w)))]!=j: return False,"triangle across blocks"
    return True,"ok"
def main():
    for (m,R) in [(2000,4),(4000,5),(6000,6)]:
        N0=int(m**1.5/(2*R**3))
        fam=build(m,R,N0,seed=m+R)
        ok,msg=verify(m,fam)
        N=len(fam); bound=m**1.5/(4*R**3)
        print(f"m={m} R={R} N0={N0} N={N} bound m^1.5/(4R^3)={bound:.1f} log2N={math.log2(N):.2f} 1.5log2m-3log2R-2={1.5*math.log2(m)-3*math.log2(R)-2:.2f} verify={msg}")
    # Lemma S on a tiny family: k-cliques of union lie in a block
    fam=build(60,4,40,seed=7); ok,msg=verify(60,fam)
    own={}
    for j,Q in enumerate(fam):
        for e in itertools.combinations(sorted(Q),2): own[e]=j
    V=sorted({x for Q in fam for x in Q}); bad=0; cnt=0
    for k in (3,4):
        for S in itertools.combinations(V,k):
            es=list(itertools.combinations(S,2))
            if all(e in own for e in es):
                cnt+=1
                if len({own[e] for e in es})>1: bad+=1
    print(f"tiny family: blocks={len(fam)} verify={msg} cliques(k=3,4)={cnt} multi-block cliques={bad}")
if __name__=="__main__": main()
