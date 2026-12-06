# Round 1202: search for vertex-transitive (circulant) K_k-saturated hosts H whose non-edges are NOT codegree-elevated.
# For a blow-up witness of H (all vertices typical), the planted pair joins two non-adjacent blobs; the R275 mechanism is
# absent iff codeg(non-edge) <= max codeg over edges at the same vertex. We record, for circulants C_n(S), n <= 22:
# clique number w (k = w + 1), K_k-saturation (every non-edge lies in a K_k after adding it), and the codegree margin
# min over non-edges (0, j) of [max_{i in S} codeg(0, i) - codeg(0, j)] (>= 0 means not elevated), plus the same for the
# rooted triangle count in the common neighbourhood (edges inside N(0) cap N(j)).
import itertools, networkx as nx
out=[]; found=[]
for n in range(7,23):
    half=list(range(1,n//2+1))
    for r in range(2,len(half)):
        for S0 in itertools.combinations(half,r):
            S=set(S0)|{n-s for s in S0}
            G=nx.circulant_graph(n,sorted(S0))
            w=max(len(c) for c in nx.find_cliques(G)); k=w+1
            if w<3: continue
            nonnb=[j for j in range(1,n) if j not in S]
            if not nonnb: continue
            N0=set(G[0])
            def cod(j): return len(N0&set(G[j]))
            def tri(j):
                C=N0&set(G[j]); return sum(1 for a,b in itertools.combinations(C,2) if G.has_edge(a,b))
            # saturation: adding (0,j) creates K_k iff common nbhd contains K_(k-2)
            sat=True
            for j in nonnb:
                C=list(N0&set(G[j]))
                H=G.subgraph(C)
                if not C or max((len(c) for c in nx.find_cliques(H)),default=0)<k-2: sat=False; break
            if not sat: continue
            mc=max(cod(i) for i in S); mt=max(tri(i) for i in S)
            marg=min(mc-cod(j) for j in nonnb); margt=min(mt-tri(j) for j in nonnb)
            found.append((n,sorted(S0),k,marg,margt))
good=[f for f in found if f[3]>=0]
goodt=[f for f in found if f[3]>=0 and f[4]>=0]
out.append(f"K_k-saturated circulants with w >= 3, n <= 22: {len(found)}; with codegree margin >= 0: {len(good)}; with codegree and rooted-triangle margins >= 0: {len(goodt)}")
for f in good[:15]: out.append(f"  n={f[0]} S={f[1]} k={f[2]} codegree margin {f[3]} triangle margin {f[4]}")
print("\n".join(out)); open('experiments/s41/r1202_out.txt','w').write("\n".join(out)+"\n")
