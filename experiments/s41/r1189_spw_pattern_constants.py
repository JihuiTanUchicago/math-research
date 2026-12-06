# Round 1189: first-order host-domination constants C_P of pattern-count tests on the sparse-part witness SPW.
# Labels iid: part 0 (sparse, weight wa), parts 1..q (weight w each); densities P[0,d] = c p, P[d,d'] = p (d != d'),
# P[x,x] = 0. Densities move with p (p uniform on an interval), so the host average uses Russo weights
# beta = dP/dp (c for sparse-dense pairs, 1 for dense-dense pairs).
#   planted creations per pair = sum_{ab in E} sum_{sigma: a,b -> 0} prod_v w * prod_{E - ab} P / wa^2
#   host creations (Russo-weighted average) = sum_{ab} sum_{sigma: sigma(a) != sigma(b)} prod w * beta(ab) prod_{E-ab} P
#                                            / sum_{x != y} w_x w_y beta_xy
# C_P = planted / host. Exhaustive over connected graphs on <= 7 vertices, plus the bridge family of R270.
import numpy as np, itertools, networkx as nx
def setup(q,wa,c,p):
    K=q+1; w=np.array([wa]+[(1-wa)/q]*q)
    P=np.full((K,K),p); P[0,:]=c*p; P[:,0]=c*p; np.fill_diagonal(P,0.0)
    B=np.full((K,K),1.0); B[0,:]=c; B[:,0]=c; np.fill_diagonal(B,0.0)
    norm=sum(w[x]*w[y]*B[x,y] for x in range(K) for y in range(K) if x!=y)
    return K,w,P,B,norm
def CP(E,nv,K,w,P,B,norm,cols):
    C=cols; W=np.prod(w[C],axis=1)
    base={e:P[C[:,e[0]],C[:,e[1]]] for e in E}
    pl=0.0; ho=0.0
    for e in E:
        val=W.copy()
        for f in E:
            if f!=e: val=val*base[f]
        z=(C[:,e[0]]==0)&(C[:,e[1]]==0)
        pl+=val[z].sum()
        dif=C[:,e[0]]!=C[:,e[1]]
        ho+=(val*B[C[:,e[0]],C[:,e[1]]])[dif].sum()
    if ho==0: return np.inf if pl>0 else 0.0
    return (pl/w[0]**2)/(ho/norm)
out=[]
for q,wa,c,p in [(4,0.3,0.5,0.6),(6,0.3,0.5,0.6),(6,0.2,0.4,0.7),(4,0.3,0.8,0.6)]:
    K,w,P,B,norm=setup(q,wa,c,p)
    colsby={nv:np.array(list(itertools.product(range(K),repeat=nv)),dtype=np.int8) for nv in range(2,8)}
    bysize={}; best=(0,None)
    for G in nx.graph_atlas_g():
        nv=G.number_of_nodes()
        if nv<2 or G.number_of_edges()==0 or not nx.is_connected(G): continue
        if nv==7 and q>=6: continue   # 7^7 labellings too slow for q = 6; covered for q = 4
        v=CP(list(G.edges()),nv,K,w,P,B,norm,colsby[nv])
        bysize[nv]=max(bysize.get(nv,0),v)
        if v>best[0]: best=(v,sorted(G.edges()))
    # bridge family of R270 (k = q + 2): two complete (q+1)-partite blocks with a big part of size N, joined at the big parts
    br=[]
    for N in (1,2):
        def block(off):
            big=list(range(off,off+N)); sing=list(range(off+N,off+N+q)); E=[(u,s) for u in big for s in sing]
            E+=[(sing[i],sing[j]) for i in range(q) for j in range(i+1,q)]; return big[0],E,N+q
        a0,EA,na=block(0); b0,EB,nb=block(na); nvb=na+nb
        if K**nvb>3e6: br.append((N,None)); continue
        cols=np.array(list(itertools.product(range(K),repeat=nvb)),dtype=np.int8)
        br.append((N,CP(EA+EB+[(a0,b0)],nvb,K,w,P,B,norm,cols)))
    out.append(f"q={q} wa={wa} eps/p={c} p={p}: max C_P by size: "+", ".join(f"{s}:{bysize[s]:.3f}" for s in sorted(bysize))+f"; overall max {best[0]:.3f} at {best[1]}; bridge P_N: "+", ".join(f"N={N}: {'skip' if v is None else f'{v:.3f}'}" for N,v in br))
    print(out[-1],flush=True)
open('experiments/s41/r1189_out.txt','w').write("\n".join(out)+"\n")
