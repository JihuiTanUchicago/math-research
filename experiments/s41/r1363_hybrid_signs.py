# Signs of monotone advantages under the hybrid law Y_d = G(n, p - d) + K_k versus X = G(n, p), d = d*/2.
# (A) exact: threshold of the edge count inside a fixed vertex set H, |H| = h (hypergeometric |K cap H|, binomial edges);
# (B) first-order prediction for ANY monotone mu: E_Y mu - E_X mu = (d mu/dp) (d* - d)(1 + O(k/n)) >= 0 (every pair lies in E(K)
#     with probability C(k,2)/N); negative advantages can only come from second-order (concentration) terms.
import mpmath as mp, math
mp.mp.dps=50
def edge_adv(n,k,p,d,h):
    M=h*(h-1)//2; Nn=n*(n-1)//2
    mean0=M*p; sd=math.sqrt(M*p*(1-p)); theta=mean0   # threshold at the null mean (normal approximation, local)
    # Y: M - C(j,2) pairs at density p - d, C(j,2) pairs forced present, j = |K cap H|
    adv=mp.mpf(0)
    for j in range(0,k+1):
        w=mp.binomial(h,j)*mp.binomial(n-h,k-j)/mp.binomial(n,k)
        if w<1e-40: continue
        mY=(M-math.comb(j,2))*(p-d)+math.comb(j,2); sY=math.sqrt((M-math.comb(j,2))*(p-d)*(1-p+d))
        adv+=w*(mp.ncdf((mY-theta)/sY)-mp.mpf(1)/2)
    return adv
for n in [200,800,10**4]:
    k=int(2*math.log2(n))+2; p=0.5; Nn=n*(n-1)/2; dstar=math.comb(k,2)*(1-p)/Nn
    for frac in [0.5,1.0,1.5]:
        d=frac*dstar
        res=[f"h={h}: {mp.nstr(edge_adv(n,k,p,d,h),3)}" for h in [n//4,n//2,n]]
        print(f"n={n} k={k} d={frac} d*: edge-count-in-H advantages "+", ".join(res))

# (C) nonlinear vertex statistics (degrees treated as independent; exact binomial tails):
#     f_min(theta) = P[min degree >= theta] (AND over vertices), f_cnt(theta) = E[#{v: deg v >= theta}]/n.
from scipy.stats import binom
print("\n(C) most negative vertex statistics at d = d*/2")
for n in [200,400,800]:
    k=int(2*math.log2(n))+2; p=0.5; Nn=n*(n-1)/2; dstar=math.comb(k,2)*(1-p)/Nn; d=dstar/2
    best_min=(0,None); best_cnt=(0,None)
    for th in range(int(0.3*n),int(0.7*n)):
        qx=binom.sf(th-1,n-1,p); qy0=binom.sf(th-1,n-1,p-d); qyk=binom.sf(th-1-(k-1),n-k,p-d)
        amin=math.exp((n-k)*math.log(max(qy0,1e-300))+k*math.log(max(qyk,1e-300)))-math.exp(n*math.log(max(qx,1e-300)))
        acnt=((n-k)*qy0+k*qyk)/n-qx
        if amin<best_min[0]: best_min=(amin,th)
        if acnt<best_cnt[0]: best_cnt=(acnt,th)
    pred=-(n-1)*d   # degree shift of non-clique vertices
    print(f"n={n} k={k} shift={(n-1)*d:.4f}: min adv(min-degree) = {best_min[0]:.3e} at theta={best_min[1]}; min adv(count) = {best_cnt[0]:.3e} at theta={best_cnt[1]}")
