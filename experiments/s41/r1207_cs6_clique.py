# Round 1207: clique number and K_k-saturation of the CS6 hosts H_p = Cay(Z_p, Z_p^* minus the sextic class C_0),
# p = 1 mod 12. By vertex-transitivity, w(H_p) = 1 + w(H_p[N(0)]); saturation: for the non-edge (0, j), j in C_0, the
# common neighbourhood contains K_(k-2) (one j suffices: the sextic group fixes 0 and acts transitively on C_0).
# Exact maximum cliques via networkx.max_weight_clique (branch and bound), with a per-prime time budget.
import networkx as nx, numpy as np, time, signal
from sympy import primitive_root, primerange
class TO(Exception): pass
def handler(s,f): raise TO()
signal.signal(signal.SIGALRM,handler)
out=[]; t0=time.time()
for p in [x for x in primerange(60,260) if x%12==1]:
    if time.time()-t0>480: break
    g=primitive_root(p); C0=set(pow(g,6*i,p) for i in range((p-1)//6))
    S=set(range(1,p))-C0
    G=nx.Graph(); G.add_nodes_from(range(p)); G.add_edges_from((x,(x+s)%p) for x in range(p) for s in S if x<(x+s)%p or True)
    N0=list(G[0]); j=min(C0); CN=[x for x in N0 if G.has_edge(j,x)]
    budget=int(max(10,min(150,480-(time.time()-t0))))
    signal.alarm(budget)
    try:
        c1,_=nx.max_weight_clique(G.subgraph(N0),weight=None); w=len(c1)+1; k=w+1
        c2,_=nx.max_weight_clique(G.subgraph(CN),weight=None); sat=len(c2)>=k-2
        signal.alarm(0)
        out.append(f"p={p}: |S|={len(S)}, clique number w={w}, k={k}, 2*sqrt(p)={2*p**0.5:.1f}, max clique in common nbhd of a non-edge = {len(c2)} (need k-2 = {k-2}): saturated={sat}")
    except TO:
        out.append(f"p={p}: time budget {budget}s exceeded")
    print(out[-1],flush=True)
open('experiments/s41/r1207_out.txt','w').write("\n".join(out)+"\n")
