# Round 1190: high-degree rooted patterns on SPW. Checks Lemma HD: if every neighbour of u in R has degree <= q/2,
# planted/host <= (eps / (p (1 - 2/q)))^(d_u). Patterns: star at u with t leaves (+ edge v-x1 to tie v in),
# K_(2,t) (codegree^t), and 'fan' (u adjacent to a path of t vertices, v adjacent to the path's first vertex).
import numpy as np, itertools
def dens(E,r,lu,q,wa,eps,p):
    K=q+1; w=np.array([wa]+[(1-wa)/q]*q)
    P=np.full((K,K),p); P[0,:]=eps; P[:,0]=eps; np.fill_diagonal(P,0.0)
    labs=np.array(list(itertools.product(range(K),repeat=r)),dtype=np.int8)
    full=np.concatenate([np.zeros((len(labs),1),np.int8),np.full((len(labs),1),lu,np.int8),labs],axis=1)
    val=np.prod(w[labs],axis=1)
    for (i,j) in E: val=val*P[full[:,i],full[:,j]]
    return val.sum()
out=[]
for q,wa,eps,p in [(4,0.3,0.25,0.6),(6,0.3,0.3,0.7)]:
    for name in ('star','K2t','fan'):
        for t in range(1,8 if q==4 else 6):
            if name=='star': E=[(1,2+i) for i in range(t)]+[(0,2)]; r=t
            elif name=='K2t': E=[(0,2+i) for i in range(t)]+[(1,2+i) for i in range(t)]; r=t
            else: E=[(1,2+i) for i in range(t)]+[(2+i,3+i) for i in range(t-1)]+[(0,2)]; r=t
            pl=dens(E,r,0,q,wa,eps,p); ho=dens(E,r,1,q,wa,eps,p)
            du=sum(1 for e in E if 1 in e); bound=(eps/(p*(1-2/q)))**du
            out.append(f"q={q} eps={eps} p={p} {name} t={t}: planted/host = {pl/ho:.4f}, Lemma HD bound {bound:.4f}")
    print("\n".join(out[-3:]),flush=True)
open('experiments/s41/r1190_out.txt','w').write("\n".join(out)+"\n")
