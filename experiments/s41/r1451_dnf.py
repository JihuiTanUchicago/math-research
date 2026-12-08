# Round 1451: greedy approximation of g = [triangle count >= null median] on the slice by width-<=3 mixed-literal DNFs.
import numpy as np, math
rng=np.random.default_rng(1451)
n=40; M=n*(n-1)//2; m=round(math.exp(-2)*M); iu=np.triu_indices(n,1)
eid={}
for i,(a,b) in enumerate(zip(*iu)): eid[(a,b)]=i
def E(a,b): return eid[(min(a,b),max(a,b))]
def sample(N):
    X=np.zeros((N,M),bool)
    for r in range(N): X[r,rng.choice(M,m,replace=False)]=True
    return X
def tri(X):
    out=[]
    for x in X:
        A=np.zeros((n,n),np.int64); A[iu[0][x],iu[1][x]]=1; A=A+A.T; out.append(np.trace(A@A@A)//6)
    return np.array(out)
Xtr=sample(3000); Xte=sample(3000); Ttr=tri(Xtr); Tte=tri(Xte); t=np.median(Ttr)
gtr=Ttr>=t; gte=Tte>=t
pool=[]
for _ in range(4000):
    a,b,c=rng.choice(n,3,replace=False); kind=rng.integers(4)
    if kind==0: lits=[(E(a,b),1),(E(a,c),1),(E(b,c),1)]          # triangle
    elif kind==1: lits=[(E(a,b),1),(E(a,c),1),(E(b,c),0)]        # induced cherry
    elif kind==2: lits=[(E(a,b),1),(E(a,c),1)]                   # cherry
    else: lits=[(E(a,b),0),(E(a,c),0),(E(b,c),0)]                # empty triple
    pool.append(lits)
def ev(X,lits): 
    r=np.ones(len(X),bool)
    for e,s in lits: r&=(X[:,e]==bool(s))
    return r
Ptr=np.array([ev(Xtr,l) for l in pool]); Pte=np.array([ev(Xte,l) for l in pool])
cur=np.zeros(len(Xtr),bool); curte=np.zeros(len(Xte),bool); chosen=[]
best=(np.mean(cur!=gtr),0)
for step in range(400):
    errs=np.mean((cur|Ptr)!=gtr,axis=1); j=int(np.argmin(errs))
    if errs[j]>=np.mean(cur!=gtr): break
    cur|=Ptr[j]; curte|=Pte[j]; chosen.append(j)
print(f"n={n} m={m} t={t} P[g]={gtr.mean():.3f}; greedy width<=3 mixed DNF: {len(chosen)} terms, train err={np.mean(cur!=gtr):.3f}, test err={np.mean(curte!=gte):.3f}")
kinds=[0,0,0,0]
for j in chosen: kinds[[ (1,1,1),(1,1,0),(1,1),(0,0,0)].index(tuple(s for _,s in pool[j]))]+=1
print("terms by kind (triangle, induced cherry, cherry, empty triple):",kinds)
# degree-3 PTF: T itself; degree-2 PTF: best threshold of cherry count sum C(d_v,2) (determined by degrees)
def cher(X):
    d=np.zeros((len(X),n))
    for v in range(n):
        idx=[E(v,u) for u in range(n) if u!=v]; d[:,v]=X[:,idx].sum(1)
    return (d*(d-1)/2).sum(1)
Ctr=cher(Xtr); Cte=cher(Xte)
best=min((np.mean((Ctr>=c)!=gtr),c) for c in np.unique(Ctr))
print(f"degree-2 PTF [cherry count >= c]: train err={best[0]:.3f}, test err={np.mean((Cte>=best[1])!=gte):.3f}; degree-3 PTF [T>=t]: err 0")
