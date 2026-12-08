# Auditor script, run 114 (2026-12-08), Section 357.1. Usage: python3 audit_r1495_atlas_complete.py (needs networkx).
# Independent completeness check of the 7-vertex part of the networkx atlas: pairwise distinct canonical codes and
# sum over graphs of 7!/|Aut| = 2^21 (orbit counting), so the 1044 graphs meet every isomorphism class.
import itertools, networkx as nx
n=7; pairs=[(u,v) for u in range(n) for v in range(u+1,n)]; idx={p:i for i,p in enumerate(pairs)}
perms=list(itertools.permutations(range(n)))
maps=[[idx[(min(p[u],p[v]),max(p[u],p[v]))] for (u,v) in pairs] for p in perms]
canon=set(); total=0; cnt=0
for G in nx.graph_atlas_g():
    if G.number_of_nodes()!=n: continue
    cnt+=1; bits=[idx[(min(u,v),max(u,v))] for u,v in G.edges()]; code=sum(1<<b for b in bits)
    best=None; aut=0
    for mp in maps:
        c=0
        for b in bits: c|=1<<mp[b]
        if c==code: aut+=1
        if best is None or c<best: best=c
    canon.add(best); total+=5040//aut
print("atlas graphs on 7 vertices:",cnt,"distinct canonical codes:",len(canon),"sum of orbit sizes:",total,"2^21 =",2**21)
