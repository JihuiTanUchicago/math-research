# Round 1227: planted-edge elevation C_n of local monotone statistics (Lemma HYB). C_n = (E[Delta S] / C(k,2)) / (mu'(p) / C(n,2)):
# the shift per planted edge divided by the shift per average edge (equivalent-density-shift approximation). Statistics:
#   S1 edges; S2 max_v e(N(v)) (rooted triangles, max over vertices); S3 max codegree over pairs;
#   S4 max_v #{u in N(v): deg u >= theta1} (degree of degree); S5 max_v #{u in N(v): e(N(u) cap N(v)) >= theta2} (two-level).
# Slack allowed by C1225: Delta n / k^2 (times (log n)^(o(1))).
import numpy as np, math, time
rng=np.random.default_rng(1227); out=[]
p0,Dl=0.5,0.1; pm=p0+Dl/2; h=0.01
def S(A,th1,th2):
    deg=A.sum(1); A2=A@A
    tri_v=(A2*A).sum(1)/2
    cod=A2.copy(); np.fill_diagonal(cod,0)
    high=(deg>=th1).astype(np.float32)
    dd=A@high
    T=A2*A   # T[v,u] = codeg(v,u) on edges = edges in N(u) cap N(v)? (number of common neighbours of adjacent v,u)
    s5=(A*(T>=th2)).sum(1)
    return np.array([deg.sum()/2, tri_v.max(), cod.max(), dd.max(), s5.max()],dtype=np.float64)
names=['edges','max rooted triangles','max codegree','max degree-of-degree','max two-level']
for n in (400,800,1600):
    k=math.ceil(2*math.log(n)/math.log(1/(p0+Dl)))+2
    th1=n*pm+1.0*math.sqrt(n*pm*(1-pm)); th2=n*pm*pm+1.5*math.sqrt(n*pm*pm*(1-pm*pm))
    reps={400:60,800:30,1600:10}[n]; dS=[]; dmu=[]; t0=time.time()
    for r in range(reps):
        U=np.triu(rng.random((n,n)),1); U=U+U.T; np.fill_diagonal(U,2.0)
        A=(U<pm).astype(np.float32); A2=(U<pm+h).astype(np.float32)
        K=rng.choice(n,k,replace=False); B=A.copy(); B[np.ix_(K,K)]=1; np.fill_diagonal(B,0)
        s0=S(A,th1,th2); dS.append(S(B,th1,th2)-s0); dmu.append((S(A2,th1,th2)-s0)/h)
    dS=np.mean(dS,0); dmu=np.mean(dmu,0)
    Cn=(dS/(k*(k-1)/2))/(dmu/(n*(n-1)/2))
    line=f"n={n} k={k} reps={reps} slack Delta n/k^2={Dl*n/k**2:.3f} ({time.time()-t0:.0f}s): "+"; ".join(f"{nm}: C_n={c:.3f} (E dS={a:.3g}, mu'={b:.3g})" for nm,c,a,b in zip(names,Cn,dS,dmu))
    out.append(line); print(line,flush=True)
open('experiments/s41/r1227_out.txt','w').write("\n".join(out)+"\n")
