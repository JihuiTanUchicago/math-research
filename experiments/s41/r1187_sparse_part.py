# Round 1187: sparse-part CLIQUE witness. Parts: a (weight wa, density eps to every other part) and q dense parts
# (weight w = (1 - wa)/q each, density p between them). Planted pair e inside part a.
# Checks at a vertex v in part a: (i) codegree of a within-a pair vs codegrees of present edges at v (to dense parts);
# (ii) weighted common-neighbour counts restricted to N(w) for a fixed vertex w (radius-2 weighting);
# (iii) first moment of K_k created by e. Simulation of the gated local test of R275 adapted (degree gate isolates a).
import numpy as np
rng=np.random.default_rng(1187)
out=[]
def sample(m,q,wa,eps,p):
    na=int(wa*m); lab=np.empty(m,int); lab[:na]=0; lab[na:]=1+np.arange(m-na)%q
    P=np.full((q+1,q+1),p); P[0,:]=eps; P[:,0]=eps; np.fill_diagonal(P,0.0)
    pr=P[lab[:,None],lab[None,:]]; A=np.triu(rng.random((m,m))<pr,1); A=A|A.T
    return lab,A
for m,q,wa,eps,p in [(1200,4,0.3,0.25,0.6),(2000,4,0.3,0.25,0.6),(2000,6,0.3,0.3,0.7)]:
    lab,A=sample(m,q,wa,eps,p); Ai=A.astype(np.int32)
    res=[]
    for v in np.nonzero(lab==0)[0][:20]:
        cod=Ai[v]@Ai                      # codeg(v, u) for all u
        within=cod[(lab==0)]; within=np.delete(within,np.nonzero(np.nonzero(lab==0)[0]==v)[0])
        edges=cod[A[v]]
        w0=np.nonzero(lab==1)[0][0]       # restriction to N(w0) for a dense vertex w0 (radius-2 weighting)
        cw=(Ai[v]*Ai[w0])@Ai; ia=np.nonzero(lab==0)[0]; within2=cw[ia[ia!=v]]; edges2=cw[A[v]]
        res.append((within.max(),edges.max(),within2.max(),edges2.max()))
    r=np.array(res)
    deg_a=A[lab==0].sum(1).mean(); deg_d=A[lab>0].sum(1).mean()
    w=(1-wa)/q; k=q+2
    logE=q*np.log(w*m*eps**2)+(q*(q-1)/2)*np.log(p)
    out.append(f"m={m} q={q} wa={wa} eps={eps} p={p}: over 20 vertices v in part a: max within-a codeg {r[:,0].mean():.1f} vs max edge codeg at v {r[:,1].mean():.1f}; restricted to N(w0): within {r[:,2].mean():.1f} vs edges {r[:,3].mean():.1f}; mean degree part a {deg_a:.1f}, dense parts {deg_d:.1f}; first moment of K_k (k={k}) created by e: {np.exp(logE):.3g}")
    print(out[-1],flush=True)
open('experiments/s41/r1187_out.txt','w').write("\n".join(out)+"\n")
