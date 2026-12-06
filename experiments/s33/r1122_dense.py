"""Round 1122: dense random linear block families (only pairs deleted, no triangle condition).
N0 = m^2/(2R^4) random R-sets; delete one block from every pair sharing >= 2 points; then list all maximal cliques of
the union graph H and report the largest clique not contained in a single block (the property (K) of R257 asks this
to be < k)."""
import random, itertools, math, networkx as nx
def run(m,R,seed):
    rnd=random.Random(seed); N0=int(m*m/(2*R**4))
    B=[frozenset(rnd.sample(range(m),R)) for _ in range(N0)]
    owner={}; dead=set()
    for i,Q in enumerate(B):
        for e in itertools.combinations(sorted(Q),2):
            if e in owner and owner[e] not in dead: dead.add(i); break
        else:
            for e in itertools.combinations(sorted(Q),2): owner[e]=i
    fam=[B[i] for i in range(N0) if i not in dead]
    own={}
    for j,Q in enumerate(fam):
        for e in itertools.combinations(sorted(Q),2):
            assert e not in own; own[e]=j
    G=nx.Graph(); G.add_edges_from(own)
    best=0; nmax=0
    for C in nx.find_cliques(G):
        nmax=max(nmax,len(C))
        if len({own[tuple(sorted(e))] for e in itertools.combinations(C,2)})>1:
            # largest sub-clique not inside one block = the clique itself (it is not inside a block)
            best=max(best,len(C))
    return N0,len(fam),nmax,best
for (m,R) in [(400,3),(800,3),(1500,4),(3000,4),(3000,5)]:
    N0,N,w,b=run(m,R,m*R)
    print(f"m={m} R={R} N0=m^2/(2R^4)={N0} N_linear={N} log2N={math.log2(N):.2f} 2log2m-4log2R-2={2*math.log2(m)-4*math.log2(R)-2:.2f} clique_number(H)={w} largest_multi_block_clique={b}")
