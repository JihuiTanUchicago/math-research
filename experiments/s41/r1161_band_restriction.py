# Round 1161: Lemma BR check. m vertices = V1 (m1) + V2; filler F = sub-graph of the Turan graph T(m - m1, k - 1) on V2
# with exactly w0 edges; cross edges 0. Check CLIQUE_k(G1 + F) == CLIQUE_k(G1) for all graphs G1 on V1, and that the
# total weights lie in [w0, w0 + C(m1, 2)].
import itertools, random
random.seed(1161)
def has_clique(adj, verts, k):
    for S in itertools.combinations(verts,k):
        if all(b in adj[a] for a,b in itertools.combinations(S,2)): return True
    return False
out=[]
for m1,m2,k in [(4,6,3),(4,8,4),(5,6,4)]:
    V1=list(range(m1)); V2=list(range(m1,m1+m2))
    parts={v:(i % (k-1)) for i,v in enumerate(V2)}
    turan=[(a,b) for a,b in itertools.combinations(V2,2) if parts[a]!=parts[b]]
    ok=0; tot=0
    for w0 in sorted(set([0,len(turan)//2,len(turan)])):
        F=random.sample(turan,w0)
        for mask in range(1<<(m1*(m1-1)//2)):
            E1=[e for i,e in enumerate(itertools.combinations(V1,2)) if mask>>i &1]
            adj={v:set() for v in V1+V2}
            for a,b in E1+F: adj[a].add(b); adj[b].add(a)
            adj1={v:set(u for u in adj[v] if u in V1) for v in V1}
            tot+=1; ok+= (has_clique(adj,V1+V2,k)==has_clique(adj1,V1,k))
    out.append(f"m1={m1} m2={m2} k={k}: CLIQUE(G1+F)==CLIQUE(G1) in {ok}/{tot} cases (fillers of size 0, half, full Turan)")
print("\n".join(out)); open('r1161_out.txt','w').write("\n".join(out)+"\n")
