# Numerical checks for HARD02 section 5: products in Lambda X / (U), X = A + B + C + <z>, U = L2A + L2B + L2C
import random,itertools
dA=dB=dC=3; n=dA+dB+dC+1; blk=[0]*dA+[1]*dB+[2]*dC+[3]   # block of each variable; z is the last variable
rnd=random.Random(326)
def inU(m):   # monomial lies in the ideal (U) iff it has two variables from the same block A, B or C
    cnt=[0,0,0,0]
    for i in range(n):
        if m>>i&1: cnt[blk[i]]+=1
    return max(cnt[:3])>=2
def mul(P,Q):
    R=set()
    for a in P:
        for b in Q:
            if a&b==0 and not inU(a|b): R^={a|b}
    return R
Z=1<<(n-1); var=lambda b:[1<<i for i in range(n) if blk[i]==b]
def rvec(b): return {v for v in var(b) if rnd.random()<0.5}
def rmat(b1,b2): return {x|y for x in var(b1) for y in var(b2) if rnd.random()<0.4}
ok1=0; ok2=0; N=200; k=2
for _ in range(N):
    # (i) product formula
    F={'AB':rmat(0,1),'AC':rmat(0,2),'BC':rmat(1,2),'A':rvec(0),'B':rvec(1),'C':rvec(2)}
    G={'AB':rmat(0,1),'AC':rmat(0,2),'BC':rmat(1,2),'A':rvec(0),'B':rvec(1),'C':rvec(2)}
    full=lambda H: H['AB']^H['AC']^H['BC']^mul({Z},H['A']^H['B']^H['C'])
    lhs=mul(full(F),full(G))
    inner=mul(F['A'],G['BC'])^mul(G['A'],F['BC'])^mul(F['B'],G['AC'])^mul(G['B'],F['AC'])^mul(F['C'],G['AB'])^mul(G['C'],F['AB'])
    ok1+= lhs==mul({Z},inner)
    # (ii) cover -> k products
    a=[rvec(0) for _ in range(2*k)]; b=[rvec(1) for _ in range(2*k)]; c=[rvec(2) for _ in range(2*k)]
    MBC=[rmat(1,2) for _ in range(2*k)]; MAC=[rmat(0,2) for _ in range(2*k)]; MAB=[rmat(0,1) for _ in range(2*k)]
    T=set()
    for j in range(2*k): T^=mul(a[j],MBC[j])^mul(b[j],MAC[j])^mul(c[j],MAB[j])
    S=set()
    for i in range(k):
        Fi=MAB[2*i+1]^MAC[2*i+1]^MBC[2*i+1]^mul({Z},a[2*i]^b[2*i]^c[2*i])
        Gi=MAB[2*i]^MAC[2*i]^MBC[2*i]^mul({Z},a[2*i+1]^b[2*i+1]^c[2*i+1])
        S^=mul(Fi,Gi)
    ok2+= S==mul({Z},T)
print('HARD02 section 5: product formula in the quotient ring holds in',ok1,'of',N,'| cover-to-products construction gives z T in',ok2,'of',N,'(k = 2, dim A = dim B = dim C = 3)')
