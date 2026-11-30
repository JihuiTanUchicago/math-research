# Round 48 checks on the pasted "Bogolyubov" round.
# (a) k=1 case of the assumed injection theorem: for a quadric F of rank 2t, is the
#     kernel of G -> F*G on quadrics exactly <F>?
# (b) common elimination tau(W) <= 2 Rmax(W): key step rank(G|ker F) <= rank(G)/2 when
#     F has maximal rank in the space; brute-force over small spaces.
import itertools, random
def kernel_dim(F,N):
    quads=[(1<<i)|(1<<j) for i,j in itertools.combinations(range(N),2)]
    idx={}
    rows=[]
    for q in quads:
        v=0
        for m in F:
            if m&q==0:
                mm=m|q
                if mm not in idx: idx[mm]=len(idx)
                v^=1<<idx[mm]
        rows.append(v)
    piv={}; rk=0
    for r in rows:
        while r:
            h=r.bit_length()-1
            if h in piv: r^=piv[h]
            else: piv[h]=r; rk+=1; break
    return len(quads)-rk
for t in range(1,8):
    N=2*t; F={(1<<(2*i))|(1<<(2*i+1)) for i in range(t)}
    print('rank',2*t,'N',N,'kernel dim of F*:',kernel_dim(F,N), ' with 2 extra variables:',kernel_dim(F,N+2))
# (b)
def rank_alt(M,n):
    rows=[sum(M[i][j]<<j for j in range(n)) for i in range(n)]
    piv={}; rk=0
    for r in rows:
        while r:
            h=r.bit_length()-1
            if h in piv: r^=piv[h]
            else: piv[h]=r; rk+=1; break
    return rk
def kerbasis(M,n):
    # nullspace of n x n matrix over F2
    rows=[(sum(M[i][j]<<j for j in range(n)),1<<i) for i in range(n)]
    piv={}; ker=[]
    for r,c in rows:
        while r:
            h=r.bit_length()-1
            if h in piv: r^=piv[h][0]; c^=piv[h][1]
            else: piv[h]=(r,c); break
        if r==0: ker.append(c)
    return ker
rng=random.Random(4); viol=0; tot=0
def randalt(n,p):
    M=[[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1,n):
            if rng.random()<p: M[i][j]=M[j][i]=1
    return M
for trial in range(4000):
    n=rng.choice([6,7,8]); d=rng.choice([2,3])
    gens=[randalt(n,rng.choice([0.15,0.3,0.5])) for _ in range(d)]
    elems=[]
    for c in range(1,1<<d):
        M=[[0]*n for _ in range(n)]
        for k in range(d):
            if (c>>k)&1: M=[[a^b for a,b in zip(r1,r2)] for r1,r2 in zip(M,gens[k])]
        elems.append(M)
    rks=[rank_alt(M,n) for M in elems]; rho=max(rks); F=elems[rks.index(rho)]
    K=kerbasis(F,n)
    for G,rg in zip(elems,rks):
        # restrict G to K
        kv=[[ (c>>i)&1 for i in range(n)] for c in K]
        m=len(kv)
        H=[[sum(kv[a][i]*G[i][j]*kv[b][j] for i in range(n) for j in range(n))&1 for b in range(m)] for a in range(m)]
        h=rank_alt(H,m) if m else 0
        tot+=1
        if 2*h>rg: viol+=1
print('step rank(G|kerF) <= rank(G)/2: violations',viol,'/',tot)
