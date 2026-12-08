# Round 1452: seed length of the planted slice sampler versus output entropy of the null slice (PRG stretch).
from mpmath import mp, log, binomial, e
mp.dps=120
for n in [10**3,10**6,10**12,10**24]:
    k=int(mp.nint(log(n))); M=binomial(n,2); m=int(mp.nint(e**-2*M)); K2=k*(k-1)//2
    out=log(binomial(M,m),2); seed=log(binomial(n,k),2)+log(binomial(M-K2,m-K2),2)
    st=out-seed
    print(f"n=1e{len(str(n))-1} k={k}: output bits={float(out):.4e}, stretch = {float(st):8.2f} bits = {float(st/log(n,2)):.3f} log2 n; k*log2(k)={float(k*log(k,2)):.1f}; seed-entropy of K: log2 C(n,k)={float(log(binomial(n,k),2)):.1f}")
