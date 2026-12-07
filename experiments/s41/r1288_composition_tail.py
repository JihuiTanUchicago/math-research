# Compositions of smooth thresholds: g = [maxdeg >= d] AND/OR [#triangles >= theta], W ~ G(n,1/2), K ~ Bin(n, kappa/n).
# Signed vs absolute U-expansion tail (truncated Moebius formula), Monte Carlo. Also (B): algebraic order check for AND of two
# count thresholds with geometric weights: fitted exponent vs predicted ceil(v0/t) - 2.
import numpy as np, itertools, math, sys, random
def trunc_tail(fv,k,v0):
    if k<v0: return 0.0
    Kset=max(fv,key=len); t=fv[Kset]
    for U,val in fv.items():
        j=len(U)
        if j<v0 and val: t-=val*(-1)**(v0-1-j)*math.comb(k-j-1,v0-1-j)
    return t
n=int(sys.argv[1]) if len(sys.argv)>1 else 40; S=int(sys.argv[2]) if len(sys.argv)>2 else 3000; kappa=4.0
rng=np.random.default_rng(1288)
tri=[];md=[]
for s in range(300):
    A=np.triu(rng.random((n,n))<0.5,1); A=A|A.T; Ai=A.astype(np.int64); tri.append(np.trace(Ai@Ai@Ai)//6); md.append(A.sum(1).max())
theta=int(np.median(tri))+1; d=int(np.median(md))+1
for mode in ['AND','OR']:
  for v0 in [4,5]:
    T=[]; r2=np.random.default_rng(100+v0+(0 if mode=='AND' else 50))
    for s in range(S):
        A=np.triu(r2.random((n,n))<0.5,1); A=A|A.T; Ai=A.astype(np.int64); t0=np.trace(Ai@Ai@Ai)//6; deg=A.sum(1)
        K=list(np.nonzero(r2.random(n)<kappa/n)[0]); k=len(K); Ks=set(K)
        g1=deg.max()>=d; g2=t0>=theta
        if k<v0 or (mode=='AND' and g1 and g2) or (mode=='OR' and (g1 or g2)): T.append(0.0); continue
        sets=[]
        for a,b in itertools.combinations(K,2):
            if A[a,b]: continue
            for c in range(n):
                if c==a or c==b: continue
                ok=True; M={(a,b)}
                for e in [tuple(sorted((a,c))),tuple(sorted((b,c)))]:
                    if not A[e]:
                        if e[0] in Ks and e[1] in Ks: M.add(e)
                        else: ok=False
                if ok and (a,b)==min(M): sets.append(frozenset(v for e in M for v in e))
        fv={}
        for j in range(k+1):
            for U in itertools.combinations(K,j):
                Uf=frozenset(U)
                phi=sum(1 for s_ in sets if s_<=Uf); h2=(t0+phi)>=theta
                dd={}
                for x,y in itertools.combinations(U,2):
                    if not A[x,y]: dd[x]=dd.get(x,0)+1; dd[y]=dd.get(y,0)+1
                h1=g1 or any(deg[x]+c>=d for x,c in dd.items())
                fv[Uf]=int((h1 and h2) if mode=='AND' else (h1 or h2))
        T.append(float(trunc_tail(fv,k,v0)))
    T=np.array(T); N=n*(n-1)//2
    print(f"(A) {mode} n={n} d={d} theta={theta} v0={v0} S={S}: Pr[tail!=0]={np.mean(T!=0):.4g} N*E[tail]={N*T.mean():.4g} (se {N*T.std()/np.sqrt(S):.3g}) N*E|tail|={N*np.abs(T).mean():.4g}")
pr=random.Random(1288)
for t in [2]:
  for v0 in [4,5,6,7]:
    k=8; K=list(range(k)); subs=[frozenset(U) for j in range(k+1) for U in itertools.combinations(K,j)]
    m1=[frozenset(pr.sample(K,2)) for _ in range(10)]; m2=[frozenset(pr.sample(K,2)) for _ in range(10)]
    vals=[]
    for eps in [1e-3,1e-4]:
        lam=1+eps
        fv={U:((lam**sum(1 for m in m1 if m<=U)-1)/eps)*((lam**sum(1 for m in m2 if m<=U)-1)/eps) for U in subs}
        tail=0.0
        for U in subs:
            if len(U)>=v0: tail+=sum((-1)**(len(U)-len(V))*fv[frozenset(V)] for j in range(len(U)+1) for V in itertools.combinations(sorted(U),j))
        vals.append(abs(tail))
    print(f"(B) AND t=2 v0={v0}: fitted exponent {math.log10(vals[0]/vals[1]):.3f}, predicted ceil(v0/t)-2 = {math.ceil(v0/2)-2}")
