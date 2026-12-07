# Global count of local structures: g = [#K4(W) >= theta], n = 40, p = 1/2, K ~ Bin(n, kappa/n), kappa = 4.
# f(U) = [Phi(U) >= theta - #K4(W)], Phi(U) = number of 4-sets whose missing pairs are nonempty, lie in E(K), and have all vertices in U.
# Signed vs absolute U-expansion tail, v0 = 5, 6 (monomials of size <= 4: R344 predicts order ceil(v0/4) - 1 at fixed smooth weights).
import numpy as np, itertools, math, sys
n=40; kappa=4.0; S=int(sys.argv[1]) if len(sys.argv)>1 else 3000
def k4count(A):
    c=0
    for i in range(n):
        Ni=np.nonzero(A[i,i+1:])[0]+i+1
        for j in Ni:
            C=Ni[A[j,Ni] & (Ni>j)]
            if len(C)>1:
                sub=A[np.ix_(C,C)]; c+=int(sub.sum()//2)
    return c
def trunc_tail(fv,k,v0):
    t=fv[max(fv,key=len)]
    for U,val in fv.items():
        j=len(U)
        if j<v0 and val: t-=val*(-1)**(v0-1-j)*math.comb(k-j-1,v0-1-j)
    return float(t)
rng=np.random.default_rng(1297)
cnt=[]
for s in range(200):
    A=np.triu(rng.random((n,n))<0.5,1); A=A|A.T; cnt.append(k4count(A))
theta=int(np.median(cnt))+1
res={5:[],6:[]}
for s in range(S):
    A=np.triu(rng.random((n,n))<0.5,1); A=A|A.T
    K=sorted(np.nonzero(rng.random(n)<kappa/n)[0].tolist()); k=len(K); Ks=set(K)
    if k<5:
        for v in res: res[v].append(0.0)
        continue
    c0=k4count(A); r=theta-c0
    if r<=0:
        for v in res: res[v].append(0.0)
        continue
    outside=[x for x in range(n) if x not in Ks]
    mons=[]
    for q in range(2,5):
        for Kq in itertools.combinations(K,q):
            M=[e for e in itertools.combinations(Kq,2) if not A[e]]
            if not M: continue
            cand=[c for c in outside if all(A[c,x] for x in Kq)]
            need=4-q
            if need==0: mons.append(frozenset(Kq))
            elif need==1: mons+= [frozenset(Kq)]*len(cand)
            else:
                m2=sum(1 for c,d in itertools.combinations(cand,2) if A[c,d])
                mons+=[frozenset(Kq)]*m2
    fv={}
    for j in range(k+1):
        for U in itertools.combinations(K,j):
            Uf=frozenset(U); fv[Uf]=int(sum(1 for m in mons if m<=Uf)>=r)
    for v in res: res[v].append(trunc_tail(fv,k,v) if k>=v else 0.0)
N=n*(n-1)//2
for v,a in res.items():
    a=np.array(a); print(f"K4-count threshold n={n} theta={theta} v0={v} S={S}: Pr[tail!=0]={np.mean(a!=0):.4g} N*E[tail]={N*a.mean():.4g} (se {N*a.std()/np.sqrt(S):.3g}) N*E|tail|={N*np.abs(a).mean():.4g}")
