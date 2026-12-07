# Lemma VSPEC check (exhaustive, n = 7, N = 21 edges, p = 1/2 and p = 0.6):
#   E_{W, K : |K| = k} Tail_{v0}(U -> m(W + E(U))) = sum_{v = v0}^{k} c_v [k]_v / [n]_v,
#   c_v = sum_{S : |V(S)| = v} m-hat(S) ((1-p)/p)^(|S|/2)   (p-biased Fourier-Walsh coefficients),
# and the Cauchy-Schwarz bound |c_v| <= sqrt(C(n, v) W_v) p^(-C(v,2)/2), W_v = sum_{|V(S)| = v} m-hat(S)^2.
import numpy as np, itertools, math, random
n=7; E=list(itertools.combinations(range(n),2)); Ne=len(E); idx={e:i for i,e in enumerate(E)}
rng=random.Random(1340)
def monotone_random(kind):
    if kind=="dnf":
        terms=[rng.sample(range(Ne),rng.randint(2,5)) for _ in range(12)]
        masks=[sum(1<<b for b in t) for t in terms]
        X=np.arange(1<<Ne,dtype=np.int64); f=np.zeros(1<<Ne,dtype=np.float64)
        for mk in masks: f=np.maximum(f,((X&mk)==mk).astype(float))
        return f
    if kind=="thr":
        w=np.array([rng.random() for _ in range(Ne)]); X=np.arange(1<<Ne,dtype=np.int64)
        bits=((X[:,None]>>np.arange(Ne))&1).astype(float); s=bits@w
        return (s>=np.median(s)).astype(float)
    if kind=="tri":   # [number of triangles >= median]
        X=np.arange(1<<Ne,dtype=np.int64); bits=((X[:,None]>>np.arange(Ne))&1)
        t=np.zeros(1<<Ne)
        for a,b,c in itertools.combinations(range(n),3): t+=bits[:,idx[(a,b)]]*bits[:,idx[(a,c)]]*bits[:,idx[(b,c)]]
        return (t>=np.median(t)).astype(float)
def pbiased_fourier(f,p):
    # m-hat(S) = E[f chi_S], chi_e = (x_e - p)/sqrt(p q); transform coordinate by coordinate on weighted vectors
    q=1-p; g=f.reshape([2]*Ne)   # axis j corresponds to bit Ne-1-j
    for ax in range(Ne):
        a0=np.take(g,0,axis=ax); a1=np.take(g,1,axis=ax)
        c0=q*a0+p*a1; c1=math.sqrt(p*q)*(a1-a0)   # E[f], E[f chi]
        g=np.stack([c0,c1],axis=ax)
    return g.reshape(-1)   # same bit layout as f
def vspan(mask):
    vs=set()
    for b in range(Ne):
        if mask>>b&1: vs.update(E[b])
    return len(vs)
span=np.array([vspan(s) for s in range(1<<Ne)]); size=np.array([bin(s).count('1') for s in range(1<<Ne)])
def direct(f,p,k,v0):
    # E over W (p-biased) and K uniform k-set of Tail_{v0}; via a-bar(i) = average over i-sets U of E_W f(W + E(U)), then NEWTON (R377)
    X=np.arange(1<<Ne,dtype=np.int64); cnt=np.array([bin(x).count('1') for x in range(1<<Ne)])
    wts=p**cnt*(1-p)**(Ne-cnt)
    abar=[]
    for i in range(n+1):
        vals=[]
        for U in itertools.combinations(range(n),i):
            mk=sum(1<<idx[e] for e in itertools.combinations(U,2))
            vals.append(float(np.dot(wts,f[X|mk])))
        abar.append(np.mean(vals))
    P=lambda x: sum(abar[j]*math.prod((x-l)/(j-l) for l in range(v0) if l!=j) for j in range(v0))
    return abar[k]-P(k)
for kind in ["dnf","thr","tri"]:
    f=monotone_random(kind)
    for p in [0.5,0.6]:
        fh=pbiased_fourier(f,p); r=math.sqrt((1-p)/p)
        c=[float(np.sum(fh[span==v]*r**size[span==v])) for v in range(n+1)]
        W=[float(np.sum(fh[span==v]**2)) for v in range(n+1)]
        for v0,k in [(3,5),(4,6),(4,7),(5,7)]:
            d=direct(f,p,k,v0); formula=sum(c[v]*math.perm(k,v)/math.perm(n,v) for v in range(v0,k+1))
            cs=sum(math.sqrt(math.comb(n,v)*W[v])*p**(-math.comb(v,2)/2)*math.perm(k,v)/math.perm(n,v) for v in range(v0,k+1))
            print(f"{kind} p={p} v0={v0} k={k}: direct={d:+.6e} VSPEC={formula:+.6e} |diff|={abs(d-formula):.1e}  CS bound={cs:.3e}")

# Asymptotic size of the Cauchy-Schwarz terms T_v = p^(-C(v,2)/2) [k]_v / sqrt(v! [n]_v) (with W_v <= 1/4 dropped):
# log T_v is convex in v; T_v decreases geometrically iff p^(-v/2) (k - v) / sqrt((v+1)(n - v)) < 1, i.e. up to v of about log_{1/p} n.
def logT(v,k,n,p): return -math.comb(v,2)/2*math.log(p)+sum(math.log(k-j) for j in range(v))-0.5*(math.lgamma(v+1)+sum(math.log(n-j) for j in range(v)))
for n_ in [10**4,10**6,10**9]:
    for p in [0.5,0.6]:
        L=math.log(n_)/math.log(1/p)
        for kf in [0.5,0.9,1.0,1.5,2.0,2.2]:
            k_=int(kf*L); v0=4
            if k_<v0: continue
            vals=[logT(v,k_,n_,p) for v in range(v0,k_+1)]
            print(f"n={n_:.0e} p={p} k={k_} (= {kf} log_(1/p) n): max_v log10 T_v = {max(vals)/math.log(10):.1f} at v={v0+vals.index(max(vals))}; log10 T_v0 = {vals[0]/math.log(10):.1f}; log10(1/N) = {-math.log10(n_*n_/2):.1f}")
