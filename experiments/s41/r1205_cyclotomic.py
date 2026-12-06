# Round 1205: cyclotomic Cayley graphs on Z_p as VTW hosts (C1202). For prime p and an index d with -1 in the subgroup
# of d-th powers (so each coset is symmetric), S = union of a subset of the d cosets. The multiplicative group of the
# d-th powers acts as automorphisms fixing 0, so one representative non-edge (0, j) per coset suffices.
# Records clique number w (k = w + 1), K_k-saturation, codegree margin and rooted-triangle margin (as in r1202),
# and the rooted K_4 margin (number of triangles in the common neighbourhood).
import networkx as nx, itertools, time, numpy as np
from sympy import primerange, primitive_root
t0=time.time(); out=[]; rows=[]
def analyse(p,S):
    G=nx.Graph(); G.add_nodes_from(range(p))
    for x in range(p):
        for s in S:
            G.add_edge(x,(x+s)%p)
    cl=nx.find_cliques(G); w=max(len(c) for c in cl); k=w+1
    return G,w,k
for p in primerange(13,140):
    g=primitive_root(p)
    for d in (3,4,5,6,8):
        if (p-1)%d: continue
        H=[pow(g,d*i,p) for i in range((p-1)//d)]
        if (p-1)//d%2==1 and (p-1) % (2*d)!=0: pass
        if (p-1) not in [h for h in H] and pow(g,(p-1)//2,p) not in H: continue  # need -1 in subgroup
        cos=[sorted((pow(g,c,p)*h)%p for h in H) for c in range(d)]
        for r in range(1,d):
            for C in itertools.combinations(range(d),r):
                if time.time()-t0>480: break
                S=sorted(set(x for c in C for x in cos[c]))
                G,w,k=analyse(p,S)
                if w<3 or w>=p//2: continue
                N0=set(G[0]); reps=[cos[c][0] for c in range(d) if c not in C]
                def cod(j): return len(N0&set(G[j]))
                def tri(j):
                    Cn=N0&set(G[j]); return sum(1 for a,b in itertools.combinations(Cn,2) if G.has_edge(a,b))
                sat=all(max((len(c) for c in nx.find_cliques(G.subgraph(N0&set(G[j])))),default=0)>=k-2 for j in reps)
                if not sat: continue
                ereps=[cos[c][0] for c in C]
                m1=max(cod(i) for i in ereps)-max(cod(j) for j in reps)
                m2=max(tri(i) for i in ereps)-max(tri(j) for j in reps)
                rows.append((p,d,C,k,m1,m2,len(S)))
    if time.time()-t0>480: break
good=[r for r in rows if r[4]>=0 and r[5]>=0]
out.append(f"cyclotomic Cayley graphs, primes 13..{rows[-1][0] if rows else 13}, d in 3,4,5,6,8: K_k-saturated {len(rows)}; with codegree and triangle margins >= 0: {len(good)}")
for r in sorted(good,key=lambda r:-r[3])[:12]: out.append(f"  p={r[0]} d={r[1]} cosets={r[2]} |S|={r[6]} k={r[3]} codegree margin {r[4]} triangle margin {r[5]}")
ks=sorted({r[3] for r in good}); out.append(f"k values among good hosts: {ks}")
print("\n".join(out)); open('experiments/s41/r1205_out.txt','w').write("\n".join(out)+"\n")
