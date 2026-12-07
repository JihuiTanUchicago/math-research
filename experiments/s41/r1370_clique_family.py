# Counterexample family for C1320: F = all l-subsets of a vertex set U, |U| = u maximal with C(u,l) p^C(l,2) <= (1-beta)/2.
# F contains no beta-robust clique-sunflower: for every kernel B (|B| = b < l), by Markov
#   P[exists A in F, A > B, K_A present | K_B present] <= C(u-b, l-b) p^(C(l,2) - C(b,2)) =: M_b,
# so it suffices that max_b M_b < 1 - beta. Then the plucking threshold is L >= |F| = C(u,l) ~ p^(-C(l,2)) (1-beta)/2,
# i.e. ln L >= C(l,2) ln(1/p) - O(1): exponent constant c = 1 in ln L <= c l^2 ln(1/p)/2 (C1320 asks c < 1/2).
import mpmath as mp, math, sys
mp.mp.dps=420
def lC(a,b): return mp.loggamma(a+1)-mp.loggamma(b+1)-mp.loggamma(a-b+1)
def check(n,k,l,beta=mp.mpf('1e-6')):
    lp=-2*mp.log(n)/(k-1)    # ln p
    target=mp.log((1-beta)/2)
    lo,hi=mp.mpf(l),mp.mpf(n)
    for _ in range(400):     # largest real u with ln C(u,l) + C(l,2) ln p <= target (geometric bisection)
        mid=mp.sqrt(lo*hi) if hi/lo>4 else (lo+hi)/2
        if lC(mid,l)+math.comb(l,2)*lp<=target: lo=mid
        else: hi=mid
    u=min(mp.floor(lo),n)
    if u<l: return None
    lMb=max(lC(u-b,l-b)+(math.comb(l,2)-math.comb(b,2))*lp for b in range(0,l))
    lF=lC(u,l)
    return u, lF, lMb, lF/(math.comb(l,2)*(-lp))
if __name__=="__main__":
    print("n, k, l: u, ln|F|, max_b ln M_b (<0 means no robust clique-sunflower), ratio ln|F| / (C(l,2) ln(1/p))  [c = ratio]")
    for e in [64,256,1024]:
        n=mp.mpf(2)**e; ln=mp.log(n)
        for name,k in [("ln n",int(ln)),("(ln n)^1.5",int(ln**1.5)),("(ln n)^2",int(ln*ln)),("(ln n)^3",int(ln**3)),("n^(1/4)",int(mp.power(n,0.25)))]:
            ls=sorted(set([3,int(mp.sqrt(k)),int(mp.sqrt(k*ln)),min(int(2*mp.sqrt(k*ln)),k-1),k-2]))
            for l in ls:
                if l<3 or l>=k or l>3000: continue
                r=check(n,k,l)
                if r is None: print(f"{name:9s} n=2^{e} l={l}: u<l"); continue
                u,lF,lMb,ratio=r
                print(f"{name:9s} n=2^{e} k={mp.nstr(k,4)} l={l}: u={mp.nstr(u,4)} (n={mp.nstr(n,3)}) ln|F|={mp.nstr(lF,6)} max ln M_b={mp.nstr(lMb,4)} c={mp.nstr(ratio,5)}")
