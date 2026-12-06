# Round 1226: advantage of natural monotone statistics between the density mixture G(n, p), p ~ U[p0, p0 + Delta], and
# G(n, p) + planted K_k. For a statistic S concentrated around mu(p) with smooth per-p fluctuations, the best threshold
# test [S >= theta] has advantage ~ E[Delta S] / (Delta mu'(p*)) (equivalent density shift / Delta). We estimate
# E[Delta S] with a paired coupling (same X, plus the clique) and mu'(p) with a coupled finite difference (uniform
# thresholds), at p = p0 + Delta/2, and report n * advantage.
import numpy as np, math, time
rng=np.random.default_rng(1226); out=[]
p0,Dl=0.5,0.1; pm=p0+Dl/2; h=0.01
def stats(Adj,deg,theta):
    d2=float((deg.astype(np.float64)**2).sum())
    tri=float(np.einsum('ij,jk,ki->',Adj,Adj,Adj,optimize=True))/6.0
    return np.array([deg.sum()/2, d2, tri, deg.max(), (deg>=theta).sum()])
names=['edges','sum deg^2','triangles','max degree','#deg>=theta']
for n in (400,800,1600):
    k=math.ceil(2*math.log(n)/math.log(1/(p0+Dl)))+2
    theta=int(n*pm+2.33*math.sqrt(n*pm*(1-pm)))
    reps=40 if n<1600 else 12
    dS=[]; dmu=[]; t0=time.time()
    for r in range(reps):
        U=np.triu(rng.random((n,n)),1); U=U+U.T; np.fill_diagonal(U,2.0)
        A=(U<pm).astype(np.float32); A2=(U<pm+h).astype(np.float32)
        S0=stats(A,A.sum(1),theta); S2=stats(A2,A2.sum(1),theta)
        K=rng.choice(n,k,replace=False); B=A.copy(); B[np.ix_(K,K)]=1; np.fill_diagonal(B,0)
        S1=stats(B,B.sum(1),theta)
        dS.append(S1-S0); dmu.append((S2-S0)/h)
    dS=np.mean(dS,0); dmu=np.mean(dmu,0)
    adv=dS/(Dl*dmu)
    line=f"n={n} k={k} reps={reps} ({time.time()-t0:.0f}s): "+"; ".join(f"{nm}: E dS={a:.4g}, mu'={b:.4g}, n*adv={n*c:.4g}" for nm,a,b,c in zip(names,dS,dmu,adv))
    out.append(line); print(line,flush=True)
open('experiments/s41/r1226_out.txt','w').write("\n".join(out)+"\n")
