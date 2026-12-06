# Round 1193: stress test of SPW against the R275-type degree-gated local codegree tests, with thresholds optimised
# over a grid (adversarial tuning). g = [deg v >= theta] OR OR_u (x_vu AND [codeg(v,u) >= theta2]) at a fixed v.
# SPW: part a (weight wa, density rho p to dense parts), q dense parts (density p), p uniform on [0.4, 0.6];
# e uniform among pairs inside part a. Discrepancy computed exactly given X:
#   disc(theta, theta2) = E[ 1{g(X)=0} * #{u in a : codeg(v,u) >= theta2, deg(v)+1 < theta or ...} ] / |G_a|.
# Reports max over the grid of n * disc. Control: the giant-part witness (R275) under the same optimiser.
import numpy as np
rng=np.random.default_rng(1193)
def sample(m,q,wa,rho,p,mode):
    if mode=='spw':
        lab=np.where(rng.random(m)<wa,0,1+rng.integers(0,q,m))
        K=q+1; P=np.full((K,K),p); P[0,:]=rho*p; P[:,0]=rho*p; np.fill_diagonal(P,0.0)
    else:  # giant part: part 0 weight wa, all cross densities p
        lab=np.where(rng.random(m)<wa,0,1+rng.integers(0,q,m))
        K=q+1; P=np.full((K,K),p); np.fill_diagonal(P,0.0)
    return lab,P
def run(m,q,wa,rho,mode,T):
    recs=[]; v=0
    for t in range(T):
        p=0.4+0.2*rng.random(); lab,P=sample(m,q,wa,rho,p,mode)
        if lab[v]!=0: recs.append(None); continue          # g_v has no influence unless v is in part a (gate)
        pv=P[lab[v],lab]; pv[v]=0; row=rng.random(m)<pv; N=np.nonzero(row)[0]
        pr=P[lab[:,None],lab[None,N]]; A=rng.random((m,len(N)))<pr
        sub=np.triu(A[N,:],1); sub=sub|sub.T; A[N,:]=sub; A[N,np.arange(len(N))]=False
        cod=A.sum(1); deg=len(N)
        Mx=cod[N].max() if len(N) else -1
        ua=np.nonzero(lab==0)[0]; ua=ua[ua!=v]
        recs.append((deg,Mx,np.sort(cod[ua])))
    na=int(wa*m); Ga=na*(na-1)/2; n=m*(m-1)/2
    good=[r for r in recs if r is not None]
    degs=np.array([r[0] for r in good]); thetas=np.unique(np.quantile(degs,np.linspace(0.05,1,12)).astype(int)+1)
    maxc=max(r[2].max() for r in good)+2
    best=(0,None)
    for th in thetas:
        for th2 in range(0,int(maxc)+1,max(1,int(maxc)//60)):
            tot=0.0
            for deg,Mx,cs in good:
                if deg>=th or Mx>=th2 or deg+1>=th: continue
                tot+=len(cs)-np.searchsorted(cs,th2)
            d=tot/T/Ga
            if d*n>best[0]: best=(d*n,(int(th),th2))
    return best
out=[]
for mode in ('giant','spw'):
    for m in (1000,2000):
        wa=0.5 if mode=='giant' else 0.3
        b=run(m,4,wa,0.5,mode,300 if m==1000 else 200)
        out.append(f"{mode} m={m} q=4 wa={wa}{' rho=0.5' if mode=='spw' else ''}: max over (theta, theta2) grid of n * discrepancy = {b[0]:.2f} at {b[1]}")
        print(out[-1],flush=True)
open('experiments/s41/r1193_out.txt','w').write("\n".join(out)+"\n")
