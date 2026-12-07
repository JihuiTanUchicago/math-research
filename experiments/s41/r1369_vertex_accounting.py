# Thread A (C1317), vertex-level accounting at threshold density p = n^(-2/(k-1)), dominated law Y = G(n,p) + K_k.
# Plucking: classical Erdos-Rado sunflowers of vertex sets (|A| = l): a family of more than L = l! (r-1)^l l-sets contains an
# r-sunflower; with disjoint petals the null-side pluck error is P[K_B present, no K_(A_i)] <= (1 - p^(C(l,2)))^r <= exp(-r p^C(l,2)),
# so r = ln(1/beta) p^(-C(l,2)) + 1 gives error <= beta (rigorous: petal edge sets are disjoint and independent of K_B's edges).
# Budget (QSF-ACC, R410, in vertex form): S [2 L beta + L^2 q_Y(l)] <= target/2, beta = target/(8 S L).
# Approximator advantage: union bound L max_x Delta(x) and the independent-term Harris bound max_x g(x)/e (R402) for comparison.
import mpmath as mp, math
mp.mp.dps=50
def lgam(x): return mp.loggamma(x)
def lbinom(a,b):  # stable for huge a, small b
    a=mp.mpf(a)
    return mp.fsum(mp.log(a-i) for i in range(int(b)))-lgam(b+1)
def lPY(x,n,k,lp):   # ln P_Y[K_x on a fixed x-set]
    terms=[lbinom(k,j)+lbinom(n-k,x-j)-lbinom(n,x)+(math.comb(x,2)-math.comb(j,2))*lp for j in sorted(set([0,1,2,min(x,k)//2,min(x,k)-1,min(x,k)])) if 0<=j<=min(x,k) and x-j<=n-k]   # dominant terms only
    return mp.log(mp.fsum(mp.exp(t-max(terms)) for t in terms))+max(terms)
def lDelta(x,n,k,lp):  # ln (P_Y - P_X)[K_x]
    a=lPY(x,n,k,lp); b=math.comb(x,2)*lp
    return a+mp.log(-mp.expm1(b-a)) if a>b else mp.mpf(-1e9)
def run(n,k,C=0.5):
    ln=mp.log(n); lp=-2*ln/(k-1); target=ln**(-C); lS=ln*ln
    best=None
    grid=sorted(set([2,3,4,6,8,12,16,24,32,48,64,96,128]+[int(f*float(ln)) for f in (0.5,1,2)]))
    for l in grid:
        if l>=k: continue
        lr=mp.mpf(0); lL=mp.mpf(0)
        for _ in range(50):
            l1b=lS+lL+mp.log(8)-mp.log(target)          # ln(1/beta)
            lr=mp.log(l1b)-math.comb(l,2)*lp           # ln r
            lL=lgam(l+1)+l*lr
        lq=max(lPY(x,n,k,lp) for x in sorted(set([l+1,l+2,(3*l)//2,2*l])) if x<=n)
        lSmax=mp.log(target)-mp.log(4)-2*lL-lq
        ladv=lL+max(lDelta(x,n,k,lp) for x in sorted(set([2,3,l//2 if l>=4 else 2,l])))
        lharris=max(lDelta(x,n,k,lp)-math.comb(x,2)*lp for x in sorted(set([2,3,l]))) - 1   # g(x)/e, g = Delta/p^C(x,2)
        row=(l,lL,lq,lSmax,ladv,lharris)
        if best is None or lSmax>best[3]: best=row
    return best,lS
print("regime n k : best l, ln L, ln q_Y, ln S_max (need ln S = (ln n)^2), ln adv(A~) union bound, ln Harris-indep bound; target ln = ln((ln n)^-1/2)")
for e in [64,256,1024]:
    n=mp.mpf(2)**e; ln=mp.log(n)
    for name,k in [("ln n",int(ln)),("(ln n)^2",int(ln*ln)),("n^(1/4)",int(mp.power(n,0.25)))]:
        (l,lL,lq,lSmax,ladv,lh),lS=run(n,k)
        print(f"{name:9s} n=2^{e} k={mp.nstr(k,4)}: l={l} lnL={mp.nstr(lL,5)} lnq={mp.nstr(lq,5)} lnSmax={mp.nstr(lSmax,5)} (need {mp.nstr(lS,5)}) ln adv_union={mp.nstr(ladv,5)} ln harris={mp.nstr(lh,4)} ln target={mp.nstr(-0.5*mp.log(ln),3)}")
