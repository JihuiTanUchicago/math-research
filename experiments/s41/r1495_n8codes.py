"""Round 1495: edge codes of 8-vertex graphs covering every isomorphism class: each of the 1044 graphs on 7 vertices
(networkx graph atlas) extended by a vertex 7 with each of the 128 neighbourhoods. Every 8-vertex graph minus vertex 7 is
isomorphic to some 7-vertex atlas graph, so every isomorphism class appears (with repetitions). Edge t is the t-th pair
(u, v), u < v, in lexicographic order, as in experiments/s41/r1492_closed8.c."""
import sys, networkx as nx
pairs=[(u,v) for u in range(8) for v in range(u+1,8)]; idx={p:i for i,p in enumerate(pairs)}
out=open(sys.argv[1],'w'); cnt=0
for G in nx.graph_atlas_g():
    if G.number_of_nodes()!=7: continue
    base=0
    for u,v in G.edges():
        a,b=min(u,v),max(u,v); base|=1<<idx[(a,b)]
    for nb in range(128):
        code=base
        for x in range(7):
            if nb>>x&1: code|=1<<idx[(x,7)]
        out.write("%d\n"%code); cnt+=1
print(cnt)
