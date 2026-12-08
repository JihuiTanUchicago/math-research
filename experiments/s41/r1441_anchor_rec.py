# Round 1441: anchor recursion if each anchoring step (fix a pair inside the remaining clique, pass to the common
# neighbourhood) multiplied size by the number of pairs needed to cover the remaining k'-sets of the neighbourhood:
# T(k) >= prod over steps of C(n_j,2)/C(k_j,2), n_(j+1) = n_j p^2 (common neighbourhood), k_(j+1) = k_j - 2,
# stopped when n_j p^2 < k_j. Report log_n of the product (the exponent the recursion would give).
from mpmath import mp, mpf, log, exp
mp.dps=40
def run(bits):
    n=mpf(2)**bits; k=int(round(float(log(n)))); M=k*(k-1)//2
    lp=-(sum(log(n-i) for i in range(k))-sum(log(i+1) for i in range(k)))/M; p=exp(lp)
    nj,kj,tot,steps=n,k,0.0,0
    while kj>=2 and nj>kj:
        tot+=log(nj*(nj-1)/2)-log(kj*(kj-1)/2); steps+=1
        nj*=p*p; kj-=2
    return k,float(p),steps,float(tot/log(n))
print("bits k p steps exponent x (T >= n^x)")
for b in (64,256,1024):
    k,p,s,x=run(b); print(b,k,round(p,3),s,round(x,2))
