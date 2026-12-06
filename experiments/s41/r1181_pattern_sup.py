# Round 1181: adversarial patterns for host domination. For a pattern P (connected graph, chi(P) <= k-1), the first-order
# host-domination constant of the count test [#copies of P >= c] on the giant-part witness (limit m -> inf) is
#   C_P = [sum_{ab in E(P)} M_G(ab) / alpha^2] / [e(P) hom_w(P) / h],
# M_G(ab) = sum over colourings phi of V(P) into parts {0 (giant, weight alpha), 1..q (weight x = (1-alpha)/q)} proper on
# P - ab with phi(a) = phi(b) = 0 of prod w; hom_w(P) = weighted proper colourings of P; h = 1 - alpha^2 - q x^2.
# (Creations by one giant pair vs average creations by one host pair; the p-power is identical on both sides.)
# Exhaustive over all graphs on <= 7 vertices (networkx atlas) and over a parametric family of larger patterns.
import numpy as np, itertools, networkx as nx
def prep(nv,K):
    cols=np.array(list(itertools.product(range(K),repeat=nv)),dtype=np.int8)
    return cols
def CP(Gr,cols,alpha,q):
    x=(1-alpha)/q; w=np.array([alpha]+[x]*q)
    nv=Gr.number_of_nodes(); C=cols[:, :nv] if cols.shape[1]==nv else None
    W=np.prod(w[C],axis=1)
    E=list(Gr.edges()); same={e:(C[:,e[0]]==C[:,e[1]]) for e in E}
    proper=np.ones(len(C),bool)
    for e in E: proper&=~same[e]
    hom=W[proper].sum()
    if hom==0: return None
    num=0.0
    for e in E:
        mk=np.ones(len(C),bool)
        for f in E:
            if f!=e: mk&=~same[f]
        mk&=(C[:,e[0]]==0)&(C[:,e[1]]==0)
        num+=W[mk].sum()
    h=1-alpha**2-q*x**2
    return (num/alpha**2)/(len(E)*hom/h)
out=[]
for k,alpha in [(5,0.5),(6,0.5),(6,0.75)]:
    q=k-2; K=q+1; colsby={nv:prep(nv,K) for nv in range(2,8)}
    best=[]; bysize={}
    for Gr in nx.graph_atlas_g():
        nv=Gr.number_of_nodes()
        if nv<2 or Gr.number_of_edges()==0 or not nx.is_connected(Gr): continue
        c=CP(Gr,colsby[nv],alpha,q)
        if c is None: continue
        best.append((c,nv,Gr.number_of_edges(),sorted(Gr.edges())))
        bysize[nv]=max(bysize.get(nv,0),c)
    best.sort(reverse=True)
    out.append(f"k={k} alpha={alpha}: patterns with chi<=k-1 on <=7 vertices: {len(best)}; max C_P by size: "+", ".join(f"{s}:{bysize[s]:.3f}" for s in sorted(bysize)))
    for c,nv,ne,E in best[:3]: out.append(f"   top C_P={c:.3f} nv={nv} ne={ne} edges={E}")
    print("\n".join(out[-4:]),flush=True)
open('r1181_out.txt','w').write("\n".join(out)+"\n")
