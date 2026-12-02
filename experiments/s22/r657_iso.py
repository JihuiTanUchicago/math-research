# Conjecture test: if all a-slices of T are symmetric n x n matrices vanishing on Z x Z (Z = last d coordinates),
# is Q(T) <= n - d ?  (Would give Q(W^{(+)k}) <= k.)  Random F2 instances, SAT.
import random, itertools, sys
exec(open('r572_subrank.py').read().split('tests = {')[0])
rng=random.Random(int(sys.argv[1])); N=int(sys.argv[2]); bad=0; tot=0
for t in range(N):
    n=rng.randint(3,4); d=rng.randint(1,n//2); m=rng.randint(2,4)  # m slices
    cells=[]
    for a in range(m):
        for i in range(n):
            for j in range(i,n):
                if i>=n-d and j>=n-d: continue
                if rng.random()<0.35:
                    cells.append((a,i,j))
                    if i!=j: cells.append((a,j,i))
    if not cells: continue
    tot+=1
    q=n-d
    if subrank_ge([m,n,n],cells,q+1):
        bad+=1; print("COUNTEREXAMPLE n",n,"d",d,"m",m,cells,flush=True)
    if tot%10==0: print('progress',tot,bad,flush=True)
print(f"violations {bad}/{tot}")
