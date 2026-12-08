# Round 1438: per-gate contribution bound in Lemma CUT refined by cores:
# contribution(g) <= min( m (k/n)^c-type = m [k]_c/[n]_c  (family covered by m sunflowers with cores >= c),
#                          (1 + D) N*                         (weakly overlapping family) ).
# Report log10 of [n]_c/[k]_c (the S-bound from cores of size c, m = 1) as a power of n, for c = 1, 2, 3, sqrt k, k/4.
from mpmath import mp, mpf, log, sqrt
mp.dps=40
def lff(x,a):
    r=mpf(0)
    for i in range(a): r+=log(mpf(x)-i)
    return r
print("bits k | exponent x in S >= n^x from cores of size c (m = 1): c=1, 2, 3, sqrt(k), k/4 | from spread part (s = k/4)")
for bits in (64,256,1024):
    n=mpf(2)**bits; k=int(round(float(log(n)))); M=k*(k-1)//2
    lp=-(lff(n,k)-lff(k,k))/M; s=k//4
    cs=[1,2,3,int(round(float(sqrt(k)))),k//4]
    ex=[round(float((lff(n,c)-lff(k,c))/log(n)),2) for c in cs]
    spread=max((lff(k,u)-lff(n,u)-lp*(u*(u-1)//2)) for u in range(s,2*s+1))
    print(bits,k,cs,ex,"|",round(float(-spread/log(n)),2))
