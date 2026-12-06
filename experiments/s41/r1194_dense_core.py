# Round 1194: dense cores on SPW. Exhaustive over rooted patterns with r = 4 extra vertices (all edge sets on 6 vertices
# without vu, u non-isolated, connected), reporting the maximum planted/host ratio overall and among patterns that
# violate the Lemma HD hypothesis (some neighbour of u has degree > q/2).
import numpy as np, itertools
def run(q,wa,eps,p,r):
    K=q+1; w=np.array([wa]+[(1-wa)/q]*q)
    P=np.full((K,K),p); P[0,:]=eps; P[:,0]=eps; np.fill_diagonal(P,0.0)
    labs=np.array(list(itertools.product(range(K),repeat=r)),dtype=np.int8); W=np.prod(w[labs],axis=1)
    nodes=r+2; pairs=[(i,j) for i in range(nodes) for j in range(i+1,nodes) if (i,j)!=(0,1)]
    fullP=np.concatenate([np.zeros((len(labs),1),np.int8),np.zeros((len(labs),1),np.int8),labs],axis=1)
    fullH=fullP.copy(); fullH[:,1]=1
    FP={e:P[fullP[:,e[0]],fullP[:,e[1]]] for e in pairs}; FH={e:P[fullH[:,e[0]],fullH[:,e[1]]] for e in pairs}
    best=0; bestv=0; bestE=None; bestEv=None; cnt=0; ninf=0
    for mask in range(1,1<<len(pairs)):
        E=[pairs[t] for t in range(len(pairs)) if mask>>t&1]
        if not any(1 in e for e in E): continue
        # connectivity including vu
        par=list(range(nodes))
        def f(x):
            while par[x]!=x: par[x]=par[par[x]]; x=par[x]
            return x
        for a,b in E+[(0,1)]: par[f(a)]=f(b)
        if len({f(x) for x in range(nodes)})>1: continue
        deg=[0]*nodes
        for a,b in E: deg[a]+=1; deg[b]+=1
        Nu=[b if a==1 else a for (a,b) in E if 1 in (a,b)]
        viol=any(deg[x]>q/2 for x in Nu)
        vp=W.copy(); vh=W.copy()
        for e in E: vp=vp*FP[e]; vh=vh*FH[e]
        pl=vp.sum(); ho=vh.sum(); cnt+=1
        if ho==0:
            ninf+=1 if pl>0 else 0; continue
        ratio=pl/ho
        if ratio>best: best,bestE=ratio,E
        if viol and ratio>bestv: bestv,bestEv=ratio,E
    return cnt,best,bestE,bestv,bestEv,ninf
out=[]
for q,wa,eps,p in [(4,0.3,0.25,0.6),(4,0.3,0.3,0.6),(6,0.3,0.3,0.7)]:
    cnt,b,E,bv,Ev,ninf=run(q,wa,eps,p,4)
    out.append(f"q={q} wa={wa} eps={eps} p={p}, r=4 ({cnt} connected rooted patterns; {ninf} with host density 0, i.e. not completable inside the (k-1)-partite host = K_k-completion patterns, excluded): max finite ratio {b:.4f} at {E}; among HD-violating (dense core next to u): {bv:.4f} at {Ev}")
    print(out[-1],flush=True)
open('experiments/s41/r1194_out.txt','w').write("\n".join(out)+"\n")
