# Round 1440: per-gate contribution when the accepted family is a union of N sunflowers with cores of size c
# (core events weakly overlapping, petals R*-spread so that each piece completes with prob q >= 1/2 given its core):
# sum_i kappa_i P[g off] <= N [k]_c/[n]_c exp(-N p^C(c,2) q) <= N*_c/(e q), maximised over N.
# Report log_n of 1/N*_c (the resulting S exponent) for c = 0..4 and c = sqrt k.
from mpmath import mp, mpf, log, sqrt
mp.dps=40
def lff(x,a):
    r=mpf(0)
    for i in range(a): r+=log(mpf(x)-i)
    return r
print("bits k | S exponent x (S >= n^x) from anchored cut gates with core size c: c = 1, 2, 3, 4, sqrt k")
for bits in (64,256,1024):
    n=mpf(2)**bits; k=int(round(float(log(n)))); M=k*(k-1)//2
    lp=-(lff(n,k)-lff(k,k))/M
    cs=[1,2,3,4,int(round(float(sqrt(k))))]
    xs=[round(float(-(lff(k,c)-lff(n,c)-lp*(c*(c-1)//2))/log(n)),2) for c in cs]
    print(bits,k,cs,xs)
