# Splitting test for C1291 in the regime |K| << n: g = F_loc OR F_glob with F_loc = DNF of L = 40 four-clique terms on random 4-sets
# of [n], F_glob = [edge count >= N/2 + 1]. n = 100, K ~ Bin(n, 6/n), v0 = 5. Tails of OR, loc, glob and AND (identity
# tail(OR) = tail(loc) + tail(glob) - tail(AND) is exact by linearity of the Moebius transform).
import numpy as np, itertools, math, random
rng=random.Random(1296); n=100; N=n*(n-1)//2; v0=5; kappa=6.0
terms=[tuple(sorted(rng.sample(range(n),4))) for _ in range(40)]
tp=[list(itertools.combinations(t,2)) for t in terms]
def tail_of(f,K,k):
    fv={}
    for j in range(k+1):
        for U in itertools.combinations(K,j): fv[frozenset(U)]=f(frozenset(U))
    if k<v0: return 0.0
    t=fv[frozenset(K)]
    for U,val in fv.items():
        j=len(U)
        if j<v0 and val: t-=val*(-1)**(v0-1-j)*math.comb(k-j-1,v0-1-j)
    return float(t)
nr=np.random.default_rng(1296); S=20000
R={'OR':[],'loc':[],'glob':[],'AND':[],'glob|loc0=0':[],'remainder':[]}; locrep=0
for s in range(S):
    A=np.triu(nr.random((n,n))<0.5,1); A=A|A.T; E=int(A.sum()//2); th=N//2+1
    K=sorted(np.nonzero(nr.random(n)<kappa/n)[0].tolist()); k=len(K); Ks=set(K)
    miss=[[e for e in t if not A[e]] for t in tp]
    loc0=any(len(m)==0 for m in miss)
    rel=[frozenset(v for e in m for v in e) for m in miss if m and all(e[0] in Ks and e[1] in Ks for e in m)]
    if rel and not loc0: locrep+=1
    if k<v0:
        for key in R: R[key].append(0.0)
        continue
    nonconst = bool(rel) and not loc0
    floc=lambda U: int(loc0 or any(r<=U for r in rel))
    fglob=lambda U: int(E+sum(1 for x,y in itertools.combinations(sorted(U),2) if not A[x,y])>=th)
    R['loc'].append(tail_of(floc,K,k)); R['glob'].append(tail_of(fglob,K,k))
    R['AND'].append(tail_of(lambda U: floc(U)&fglob(U),K,k)); R['OR'].append(tail_of(lambda U: floc(U)|fglob(U),K,k))
    g0=(0.0 if loc0 else R['glob'][-1]); R['glob|loc0=0'].append(g0); R['remainder'].append(R['OR'][-1]-g0)
    if R['remainder'][-1]!=0 and not nonconst: print('VIOLATION: remainder nonzero with constant local part')
print(f"Pr[local part has a repair inside K (and is 0 at W)] = {locrep/S:.4g}")
for key,v in R.items():
    a=np.array(v); print(f"{key}: N*E[tail]={N*a.mean():.4g} (se {N*a.std()/np.sqrt(S):.3g}) N*E|tail|={N*np.abs(a).mean():.4g} Pr[tail!=0]={np.mean(a!=0):.4g}")
