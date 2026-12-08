# Round 1432: N* = [k]_l/([n]_l p^C(l,2)) (expected number of a leaf's terms inside a random k-set per unit mu)
# and the pair ratio Q = E[C(N(K),2)]/(E[N(K)] mu) for a leaf whose terms pairwise share at most l-1 vertices,
# bounded by sum_(j=1..l-1) C(l,j) C(n,l-j) [k]_(l-j)... reported as log10.
from mpmath import mp, mpf, log, binomial
mp.dps=50
def lff(x,a):
    s=mpf(0)
    for i in range(a): s+=log(mpf(x)-i)
    return s
for bits in (64,256):
    n=mpf(2)**bits; k=int(round(float(log(n)))); M=k*(k-1)//2
    lp=-(lff(n,k)-lff(k,k))/M
    for l in (3,4,k//2):
        lN=lff(k,l)-lff(n,l)-lp*(l*(l-1)//2)
        print(f"n=2^{bits} k={k} l={l}: log10 N* = {float(lN/log(10)):.2f}; leaf needs log10 mu >= {float(-lN/log(10)):.2f} for E[N(K)] >= 1")
