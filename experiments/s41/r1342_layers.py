# Layer ranges for a fixed planted size k above the clique number: Corollary CS term T_v = p^(-C(v,2)/2) [k]_v / sqrt(v! [n]_v)
# (bound for the layer-v contribution of EVERY Boolean function, times sqrt(W_v) <= 1/2). Find v_c = the largest v such that
# T_v' <= (ln n)^4 / N for all v0 <= v' <= v, compare with c log n / log log n (Lemma RV's range, Section 111) and with omega.
import math
def logT(v,k,n,p): return -math.comb(v,2)/2*math.log(p)+sum(math.log(k-j) for j in range(v))-0.5*(math.lgamma(v+1)+sum(math.log(n-j) for j in range(v)))
for p in [0.5,0.6]:
    for n in [10**4,10**6,10**9,10**12]:
        N=n*(n-1)/2; L=math.log(n)/math.log(1/p)
        t=3
        while math.lgamma(n+1)-math.lgamma(t+1)-math.lgamma(n-t+1)+math.comb(t,2)*math.log(p) > -math.log(n): t+=1   # E #K_t <= 1/n
        for k in [t, int(math.ceil(1.1*t))]:
            thr=math.log((math.log(n))**8/N)
            v=5; vc=None; vmin=None; best=1e9
            while v<=k:
                lt=logT(v,k,n,p)
                if lt<best: best=lt; vmin=v
                if lt>thr and vc is None: vc=v-1
                v+=1
            if vc is None: vc=k
            print(f"p={p} n={n:.0e} t(n,p)={t} k={k}: T_v decreasing up to v={vmin}; CS covers layers 5..{vc} (T_v <= ln^8 n / N); "
                  f"log_(1/p) n = {L:.1f}; RV range c log n/log log n ~ {math.log(n)/math.log(math.log(n)):.1f}; uncovered layers {vc+1}..{k}")
