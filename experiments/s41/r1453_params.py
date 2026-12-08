# Round 1453: seed length of the planted slice PRG and its brute-force attack cost (parameter check of R495 (iii)).
from mpmath import mp, log, binomial, e
mp.dps=120
for n in [10**3,10**6,10**12,10**24]:
    k=int(mp.nint(log(n))); M=binomial(n,2); m=int(mp.nint(e**-2*M)); K2=k*(k-1)//2
    s=log(binomial(n,k),2)+log(binomial(M-K2,m-K2),2)
    attack=k*log(n,2)            # log2 of n^k: exhaustive k-set search
    print(f"n=1e{len(str(n))-1}: seed s={float(s):.3e} bits (= {float(s/M):.3f} M), log2 attack <= {float(attack):.0f} = {float(attack/log(s,2)**2):.3f} (log2 s)^2, s^0.01 = {float(s**0.01):.1f}, s^0.1 = {float(s**0.1):.1f}")
