# Round 1251: necessary condition on kappa from the clique-number test g = CLIQUE_t.
# t(n,p) = least t with E#K_t(G(n,p)) = C(n,t) p^C(t,2) <= 1/n (random graph has a t-clique with prob <= 1/n).
# Planted (binomial, a = kappa/n): K is a clique of size Bin(n,a), so Pr_planted[CLIQUE_t] >= Pr[Bin(n,a) >= t].
# (SPR) at scale tau/N needs N * Pr[Bin(n,a) >= t] <= tau; report kappa_max(n,p) = largest kappa with N Pr[Bin >= t] <= 1,
# and the ratios kappa_max/ln n, kappa_max/t.
import mpmath as mp
mp.mp.dps = 50
def tcrit(n, p):
    t = 2
    while mp.binomial(n, t) * mp.mpf(p)**(t*(t-1)//2) > mp.mpf(1)/n: t += 1
    return t
def tailbin(n, a, t):
    return mp.betainc(t, n - t + 1, 0, a, regularized=True)
for p in [0.5, 0.25]:
    for e in [3, 4, 6, 9, 12]:
        n = 10**e; N = mp.mpf(n)*(n-1)/2; t = tcrit(n, p)
        lo, hi = mp.mpf('0.01'), mp.mpf(t)
        for _ in range(80):
            mid = (lo+hi)/2
            if N*tailbin(n, mid/n, t) <= 1: lo = mid
            else: hi = mid
        print(f"p={p} n=1e{e}: t={t}, kappa_max={mp.nstr(lo,5)}, kappa_max/ln n={mp.nstr(lo/mp.log(n),4)}, kappa_max/t={mp.nstr(lo/t,4)}", flush=True)
