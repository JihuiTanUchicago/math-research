# CID (R314) on the top window with fixed-size weights: window mass of an OR of L clique indicators <= L sum_{v > v_c} B_v [k]_v/[n]_v,
# B_v = max_{x >= v} C(x, v) p^(C(x,2) - C(v,2)) (term sizes arbitrary). Largest L with N * bound <= (ln n)^8 (polylog), compared with
# (a) sunflower approximator term counts at l = C log n: L_sf = (l log l)^l (ALWZ/Rao scale), (b) CLIQUE_t: L = C(n, t).
import math
def logB(v,p,xmax):
    return max(math.lgamma(x+1)-math.lgamma(v+1)-math.lgamma(x-v+1)+(math.comb(x,2)-math.comb(v,2))*math.log(p) for x in range(v,xmax+1))
for p in [0.5]:
    for n,t,vc in [(10**4,23,18),(10**6,35,30),(10**9,54,48),(10**12,73,67)]:
        N=n*(n-1)/2; k=t
        terms=[logB(v,p,6*t)+sum(math.log(k-j)-math.log(n-j) for j in range(v)) for v in range(vc+1,k+1)]
        m=max(terms); logS=m+math.log(sum(math.exp(x-m) for x in terms))
        logLmax=8*math.log(math.log(n))-math.log(N)-logS
        l=2*math.log(n)/math.log(1/p); logLsf=l*math.log(l*math.log(l))
        logLcl=math.lgamma(n+1)-math.lgamma(t+1)-math.lgamma(n-t+1)
        print(f"n={n:.0e} k=t={t} v_c={vc}: log10 L_max(window CID) = {logLmax/math.log(10):.1f};  sunflower log10 L at l = 2 log_(1/p) n = {logLsf/math.log(10):.1f};  CLIQUE_t log10 C(n,t) = {logLcl/math.log(10):.1f}")
