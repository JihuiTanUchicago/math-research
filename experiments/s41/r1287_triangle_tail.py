# (A) Triangle-count threshold g = [#triangles(W) >= theta], W ~ G(n, 1/2), K ~ Bin(n, kappa/n).
#   f(U) = [Phi(U) >= r], r = theta - #tri(W), Phi(U) = sum over triangles whose missing pairs M lie in E(K) of [V(M) inside U].
#   Signed vs absolute U-expansion tail (truncated Moebius formula), Monte Carlo.
# (B) Lemma GEO-Phi check: for random Phi = sum_T c_T [T inside U] (|T| <= t), Tail_{v0}((lam^Phi - 1)/(lam - 1)) = O((lam-1)^(ceil(v0/t)-1)):
#   fitted exponent from lam - 1 = 1e-3, 1e-4.
import numpy as np, itertools, math, sys, random
rng=np.random.default_rng(1287)
def trunc_tail(fvals, k, v0):
    # fvals: dict frozenset->value on subsets of K (|K| = k); tail = f(K) - sum_{|U'|<v0} f(U') (-1)^(v0-1-|U'|) C(k-|U'|-1, v0-1-|U'|)
    if k<v0: return 0.0
    Kset=max(fvals,key=len)
    t=fvals[Kset]
    for U,val in fvals.items():
        j=len(U)
        if j<v0 and val: t-=val*(-1)**(v0-1-j)*math.comb(k-j-1,v0-1-j)
    return t
n=int(sys.argv[1]) if len(sys.argv)>1 else 40; S=int(sys.argv[2]) if len(sys.argv)>2 else 4000; kappa=4.0
tri=[]
for s in range(300):
    A=np.triu(rng.random((n,n))<0.5,1); A=(A|A.T).astype(np.int64); tri.append(np.trace(A@A@A)//6)
theta=int(np.median(tri))+1
for v0 in [4,5,6]:
    T=[]
    rng2=np.random.default_rng(10+v0)
    for s in range(S):
        A=np.triu(rng2.random((n,n))<0.5,1); A=A|A.T; Ai=A.astype(np.int64); t0=np.trace(Ai@Ai@Ai)//6
        K=list(np.nonzero(rng2.random(n)<kappa/n)[0]); k=len(K); Ks=set(K)
        r=theta-t0
        if k<v0 or r<=0: T.append(0.0); continue
        sets=[]
        for a,b in itertools.combinations(K,2):
            if A[a,b]: continue
            for c in range(n):
                if c==a or c==b: continue
                ok=True; M={(a,b)}
                for e in [(a,c),(b,c)]:
                    if not A[e]:
                        if e[0] in Ks and e[1] in Ks: M.add(tuple(sorted(e)))
                        else: ok=False
                if ok and min(M)==(a,b) or (ok and (a,b)==min(tuple(sorted(x)) for x in M)):
                    sets.append(frozenset(v for e in M for v in e))
        sets=list(set([(s_,i) for i,s_ in enumerate(sets)]))
        fv={}
        for j in range(k+1):
            for U in itertools.combinations(K,j):
                Uf=frozenset(U); phi=sum(1 for s_,_ in sets if s_<=Uf); fv[Uf]=int(phi>=r)
        T.append(float(trunc_tail(fv,k,v0)))
    T=np.array(T); N=n*(n-1)//2
    print(f"(A) n={n} theta={theta} v0={v0} S={S}: Pr[tail!=0]={np.mean(T!=0):.4g} N*E[tail]={N*T.mean():.4g} (se {N*T.std()/np.sqrt(S):.3g}) N*E|tail|={N*np.abs(T).mean():.4g}")
# (B)
pr=random.Random(1287)
for t in [2,3]:
  for v0 in [4,5,6,7]:
    k=8; K=list(range(k)); subs=[frozenset(U) for j in range(k+1) for U in itertools.combinations(K,j)]
    mons=[frozenset(pr.sample(K,pr.randint(2,t))) for _ in range(12)]; c=[pr.randint(1,3) for _ in mons]
    vals=[]
    for eps in [1e-3,1e-4]:
        lam=1+eps
        fv={U:(lam**sum(ci for m,ci in zip(mons,c) if m<=U)-1)/eps for U in subs}
        tail=0.0
        for U in subs:
            if len(U)>=v0:
                tail+=sum((-1)**(len(U)-len(V))*fv[frozenset(V)] for j in range(len(U)+1) for V in itertools.combinations(sorted(U),j))
        vals.append(abs(tail))
    ex=math.log10(vals[0]/vals[1]) if vals[1]>0 else float('nan')
    print(f"(B) t={t} v0={v0}: fitted exponent {ex:.3f}, predicted lower bound ceil(v0/t)-1 = {math.ceil(v0/t)-1}")
