# Round 1211: VTW analogue of the pattern constants (Lemma UNI) and rooted domination (Lemma DOM) on the five selected
# cyclotomic hosts. In the VTW blow-up with uniformly random blob labels, the first-order constant of a count test of P is
#   C_P = [sum_{ab in E(P)} avg_{x in non-edge orbital} hom(P - ab; a -> 0, b -> x)] /
#         [sum_{ab in E(P)} avg_{x in edge orbital} hom(P - ab; a -> 0, b -> x)]
# (uniform density p cancels; vertex-transitivity fixes a -> 0; the multiplicative d-th powers make every element of a
# class equivalent, so one representative per class, weighted equally since classes have equal size).
# Rooted domination: for rooted R (roots v, u), max over edge classes of hom(R; v -> 0, u -> x) versus the non-edge class.
# Patterns: all connected graphs on 3 and 4 vertices (all edges ab as the planted position).
import numpy as np, networkx as nx, itertools
from sympy import primitive_root
def host(p,d):
    g=primitive_root(p); cls=[sorted(set((pow(g,c,p)*pow(g,d*i,p))%p for i in range((p-1)//d))) for c in range(d)]
    S=set(range(1,p))-set(cls[0]); A=np.zeros((p,p),dtype=np.float64)
    for x in range(p):
        for s in S: A[x,(x+s)%p]=1
    return A,[cls[c][0] for c in range(1,d)],[cls[0][0]]
def hom_rooted(A,E,nv,a,b,x):
    # count homomorphisms of graph (nv vertices, edges E) with a -> 0, b -> x, other vertices free (<= 2 free vertices)
    free=[v for v in range(nv) if v not in (a,b)]; p=A.shape[0]
    fixed={a:0,b:x}
    if not free:
        return float(all(A[fixed[u],fixed[w]] for u,w in E))
    if len(free)==1:
        f=free[0]; vec=np.ones(p)
        for u,w in E:
            if u in fixed and w in fixed:
                if not A[fixed[u],fixed[w]]: return 0.0
            elif u==f and w in fixed: vec=vec*A[:,fixed[w]]
            elif w==f and u in fixed: vec=vec*A[:,fixed[u]]
        return vec.sum()
    f1,f2=free; M=np.ones((p,p))
    for u,w in E:
        if u in fixed and w in fixed:
            if not A[fixed[u],fixed[w]]: return 0.0
        elif {u,w}=={f1,f2}: M=M*A
        elif u==f1 and w in fixed: M=M*A[:,fixed[w]][:,None]
        elif w==f1 and u in fixed: M=M*A[:,fixed[u]][:,None]
        elif u==f2 and w in fixed: M=M*A[:,fixed[w]][None,:]
        elif w==f2 and u in fixed: M=M*A[:,fixed[u]][None,:]
    return M.sum()
pats=[G for G in nx.graph_atlas_g() if G.number_of_nodes() in (3,4) and nx.is_connected(G)]
out=[]
for p,d in [(61,6),(89,4),(97,6),(109,6),(233,4)]:
    A,erep,nrep=host(p,d)
    worstC=(0,None); worstR=(0,None)
    for G in pats:
        nv=G.number_of_nodes(); E=list(G.edges())
        num=0.0; den=0.0
        for (a,b) in E:
            Em=[e for e in E if e!=(a,b)]
            hn=np.mean([hom_rooted(A,Em,nv,a,b,x) for x in nrep]); he=np.mean([hom_rooted(A,Em,nv,a,b,x) for x in erep])
            num+=hn; den+=he
            # rooted domination for R = P - ab rooted at (a, b): best edge class versus non-edge class
            hmax=max(hom_rooted(A,Em,nv,a,b,x) for x in erep)
            if hmax>0 and hn/hmax>worstR[0]: worstR=(hn/hmax,(nv,E,(a,b)))
        C=num/den if den>0 else np.inf
        if C>worstC[0]: worstC=(C,(nv,E))
    out.append(f"p={p} d={d}: max C_P over connected patterns on 3-4 vertices = {worstC[0]:.4f} at {worstC[1]}; max rooted ratio (non-edge / best edge class) = {worstR[0]:.4f} at {worstR[1]}")
    print(out[-1],flush=True)
open('experiments/s41/r1211_out.txt','w').write("\n".join(out)+"\n")
