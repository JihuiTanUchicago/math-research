# Round 1213: orbital constants C_P(H) and rooted ratios for all connected 5-vertex patterns on selected VTW hosts.
# Three free vertices: the rooted homomorphism count is a contraction of a p x p x p tensor built by broadcasting.
import numpy as np, networkx as nx, time
from sympy import primitive_root
def host(p,d):
    g=primitive_root(p); cls=[sorted(set((pow(g,c,p)*pow(g,d*i,p))%p for i in range((p-1)//d))) for c in range(d)]
    S=set(range(1,p))-set(cls[0]); A=np.zeros((p,p))
    for x in range(p):
        for s in S: A[x,(x+s)%p]=1
    return A,[cls[c][0] for c in range(1,d)],[cls[0][0]]
def hom3(A,E,a,b,x):
    p=A.shape[0]; fixed={a:0,b:x}; free=[v for v in range(5) if v not in fixed]; pos={f:i for i,f in enumerate(free)}
    T=np.ones((p,p,p))
    for u,w in E:
        if u in fixed and w in fixed:
            if not A[fixed[u],fixed[w]]: return 0.0
            continue
        if u in fixed or w in fixed:
            fv,fx=(w,u) if u in fixed else (u,w); vec=A[:,fixed[fx]]; sh=[1,1,1]; sh[pos[fv]]=p; T=T*vec.reshape(sh)
        else:
            i,j=sorted((pos[u],pos[w])); sh=[1,1,1]; sh[i]=p; sh[j]=p; T=T*A.reshape(sh)
    return T.sum()
pats=[G for G in nx.graph_atlas_g() if G.number_of_nodes()==5 and nx.is_connected(G)]
out=[]; t0=time.time()
for p,d in [(61,6),(89,4),(97,6)]:
    A,erep,nrep=host(p,d); worstC=(0,None); worstR=(0,None)
    for G in pats:
        E=list(G.edges()); num=0.0; den=0.0
        for (a,b) in E:
            Em=[e for e in E if e!=(a,b)]
            hn=np.mean([hom3(A,Em,a,b,x) for x in nrep]); hs=[hom3(A,Em,a,b,x) for x in erep]
            num+=hn; den+=np.mean(hs)
            if max(hs)>0 and hn/max(hs)>worstR[0]: worstR=(hn/max(hs),(E,(a,b)))
        C=num/den if den>0 else np.inf
        if C>worstC[0]: worstC=(C,E)
    out.append(f"p={p} d={d}: {len(pats)} connected 5-vertex patterns: max C_P(H) = {worstC[0]:.4f} at {worstC[1]}; max rooted ratio (non-edge / best edge class) = {worstR[0]:.4f} at {worstR[1]}")
    print(out[-1],flush=True)
open('experiments/s41/r1213_out.txt','w').write("\n".join(out)+"\n")
