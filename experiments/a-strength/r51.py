# Round 51: dual instance. Z(Omega,Q) = det(Omega) * top coefficient of
#   F' = Q(x) + Theta_S(x') + sum_i x_i x'_i   on the doubled support of Q.
# Family: Theta = Omega^-1 with a banded S-block, Q = consecutive disjoint 4-blocks on S.
import random, itertools
src=open('r48b.py').read().split("rng=random.Random(11)")[0]; exec(src)
exec(open('r50.py').read().split("rng=random.Random(5)")[0])   # det2, inv2, mat, brute
rng=random.Random(3)
def tree(vs):
    if len(vs)==1: return vs[0]
    h=len(vs)//2; return (tree(vs[:h]),tree(vs[h:]))
def maxcut(F,N,parts):
    best=0
    def rec(t):
        nonlocal best
        if isinstance(t,int): return 1<<t
        m=rec(t[0])|rec(t[1]); best=max(best,len(cut_basis(F,m).piv)); return m
    rec(parts[0]); rec(parts[1]); return best
for nS,nR in [(8,6),(12,6),(12,8)]:
    N=nS+nR
    while True:
        Th=[[0]*N for _ in range(N)]
        for i in range(N):
            for j in range(i+1,N):
                if i<nS and j<nS: v=1 if j-i<=2 and rng.random()<0.8 else 0     # banded on S
                else: v=int(rng.random()<0.5)
                Th[i][j]=Th[j][i]=v
        Om=inv2(Th)
        if Om is not None: break
    OmF={(1<<i)|(1<<j) for i in range(N) for j in range(i+1,N) if Om[i][j]}
    Q={0b1111<<(4*t) for t in range(nS//4)}
    Zp=brute(OmF|Q,N) if N<=18 else None
    # dual on doubled variables: x_i -> 2i, x'_i -> 2i+1
    Fd=set()
    for m in Q: Fd.add(sum(1<<(2*i) for i in range(nS) if (m>>i)&1))
    for i in range(nS):
        Fd.add((1<<(2*i))|(1<<(2*i+1)))
        for j in range(i+1,nS):
            if Th[i][j]: Fd.add((1<<(2*i+1))|(1<<(2*j+1)))
    maxrho[0]=0
    B,phi=solve(Fd,(1<<(2*nS))-1,tree(list(range(2*nS))))
    primal_cut=maxcut(OmF|Q,N,tree(list(range(N))))
    print('|S|',nS,'|R|',nR,' Z primal brute:',Zp,' Z dual (Theorem H):',phi[0],
          ' dual max cut rank',maxrho[0],' primal max cut rank (natural tree)',primal_cut,flush=True)
