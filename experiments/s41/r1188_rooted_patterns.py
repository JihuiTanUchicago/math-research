# Round 1188: exhaustive search over small rooted patterns on the sparse-part witness SPW.
# Roots v (label a = 0) and u; extra vertices x_1..x_r (r <= 3); every edge set on {v,u,x_1..x_r} not containing vu,
# with every extra vertex connected to the roots' component. Rooted density
#   t(label of u) = sum over labels of extras of prod w_label * prod_{edges} P[label, label],
# planted: u in part a; host: u in dense part b (all b equivalent). Ratio planted / host; > 1 would separate.
import numpy as np, itertools, networkx as nx
out=[]
def run(q,eps,p,wa,rmax):
    K=q+1; w=np.array([wa]+[(1-wa)/q]*q)
    P=np.full((K,K),p); P[0,:]=eps; P[:,0]=eps; np.fill_diagonal(P,0.0)
    best=(0,None)
    for r in range(1,rmax+1):
        nodes=list(range(r+2)); pairs=[(i,j) for i in nodes for j in nodes if i<j and (i,j)!=(0,1)]
        labs=np.array(list(itertools.product(range(K),repeat=r)))
        W=np.prod(w[labs],axis=1)
        for mask in range(1,1<<len(pairs)):
            E=[pairs[t] for t in range(len(pairs)) if mask>>t&1]
            G=nx.Graph(); G.add_nodes_from(nodes); G.add_edges_from(E+[(0,1)])
            if not nx.is_connected(G): continue
            if not any(1 in e for e in E): continue          # u must have an edge in the pattern
            def dens(lu):
                full=np.concatenate([np.zeros((len(labs),1),int),np.full((len(labs),1),lu),labs],axis=1)
                val=W.copy()
                for (i,j) in E: val=val*P[full[:,i],full[:,j]]
                return val.sum()
            pl=dens(0); ho=dens(1)
            if ho==0: ratio=np.inf if pl>0 else 0
            else: ratio=pl/ho
            if ratio>best[0]: best=(ratio,(r,E))
    return best
for q,eps,p,wa in [(4,0.25,0.6,0.3),(6,0.3,0.7,0.3),(10,0.3,0.6,0.3),(4,0.5,0.6,0.3),(10,0.5,0.6,0.3)]:
    b=run(q,eps,p,wa,3)
    out.append(f"q={q} eps={eps} p={p} wa={wa}: max planted/host rooted-density ratio over patterns with <= 3 extra vertices = {b[0]:.4f}, pattern (r, edges; 0 = v, 1 = u) = {b[1]}")
    print(out[-1],flush=True)
open('experiments/s41/r1188_out.txt','w').write("\n".join(out)+"\n")
