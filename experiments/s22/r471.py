# r471.py (round 471): calibration of the finite-field version of R077 (f(d)=d via Quinlan's theorem):
# over F_q (q=3,5), n=3,4, random W subset S^2V of dim d and random functional lambda on W; brute force the minimum rank of
# xi in S^2V* (symmetric n x n matrices, pairing tr(xi A) with A symmetric) restricting to lambda. Claim: min rank <= d.
import itertools, random
random.seed(4)
def rank_mod(M,q):
    M=[r[:] for r in M]; n=len(M); m=len(M[0]); r=0
    for c in range(m):
        piv=next((i for i in range(r,n) if M[i][c]%q),None)
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]; inv=pow(M[r][c],q-2,q)
        M[r]=[x*inv%q for x in M[r]]
        for i in range(n):
            if i!=r and M[i][c]%q:
                f=M[i][c]; M[i]=[(a-f*b)%q for a,b in zip(M[i],M[r])]
        r+=1
    return r
def sym_from(v,n):
    M=[[0]*n for _ in range(n)]; k=0
    for i in range(n):
        for j in range(i,n): M[i][j]=M[j][i]=v[k]; k+=1
    return M
def pair(X,A,n,q): return sum(X[i][j]*A[i][j] for i in range(n) for j in range(n))%q
for q in (3,5):
  for n in (3,4):
    D=n*(n+1)//2; allxi=[sym_from(v,n) for v in itertools.product(range(q),repeat=D)] if q**D<=60000 else None
    if allxi is None: continue
    ranks=[rank_mod(X,q) for X in allxi]
    worst={}; trials=0
    for d in range(1,D):
      for t in range(40):
        W=[sym_from([random.randrange(q) for _ in range(D)],n) for _ in range(d)]
        lam=[random.randrange(q) for _ in range(d)]
        best=min((ranks[k] for k,X in enumerate(allxi) if all(pair(X,W[i],n,q)==lam[i] for i in range(d))),default=None)
        if best is None: continue   # W dependent and lambda inconsistent
        trials+=1; worst[d]=max(worst.get(d,0),best)
    print('q',q,'n',n,'trials',trials,'max min-rank by d:',dict(sorted(worst.items())),'bound d holds:',all(v<=k for k,v in worst.items()))
