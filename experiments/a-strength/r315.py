# check of the gauge identity: sum Hm_jk F'_j F'_k = sum Hm_jk F_j F_k + y * J(l),  F'_j = F_j + y * iota_{l_j} E_j
import random,itertools
def mul(P,Q):
    R=set()
    for a in P:
        for b in Q:
            if a&b==0: R^={a|b}
    return R
def contr(P,l,n):     # iota_l P for a covector l (bitmask over variables)
    R=set()
    for m in P:
        for i in range(n):
            if m>>i&1 and l>>i&1: R^={m^(1<<i)}
    return R
rnd=random.Random(315); n=8; m=4; q2=[(1<<i)|(1<<j) for i in range(n) for j in range(i+1,n)]
ok=0; trials=300
for _ in range(trials):
    G=[set(rnd.sample(q2,rnd.randint(2,8))) for _ in range(m)]
    E=[set(rnd.sample(q2,rnd.randint(1,5))) for _ in range(m)]
    F=[G[j]^E[j] for j in range(m)]
    Hm=[[0]*m for _ in range(m)]
    for j in range(m):
        for k in range(j+1,m): Hm[j][k]=Hm[k][j]=rnd.randint(0,1)
    l=[rnd.randrange(1<<n) for _ in range(m)]; yv=rnd.randrange(1,1<<n); y={1<<i for i in range(n) if yv>>i&1}
    a=[contr(E[j],l[j],n) for j in range(m)]
    F2=[F[j]^mul(y,a[j]) for j in range(m)]
    def quart(Fs):
        Q=set()
        for j in range(m):
            for k in range(j+1,m):
                if Hm[j][k]: Q^=mul(Fs[j],Fs[k])
        return Q
    J=set()
    for i in range(m):
        for j in range(m):
            if Hm[i][j]: J^=mul(F[i],a[j])
    ok+= quart(F2)==(quart(F)^mul(y,J))
print('gauge identity holds in',ok,'of',trials,'random instances (n = 8, m = 4, y an arbitrary vector)')
