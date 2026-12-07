# Round 1253: high-missing-set mass of an OR of L clique indicators (Lemma CID, R314).
# N * H_{>=v0} <= N * L * sum_{v >= v0} max_{x >= v} C(x, v) a^v p'^(C(x,2) - C(v,2)),  a = kappa/n.
# Reports the least v0 with N * L * (that sum) <= 1, for L = N^c, kappa = t(n,p) (milestone scale) and kappa = 3 t.
import mpmath as mp
mp.mp.dps = 40
def tcrit(n, p):
    t = 2
    while mp.binomial(n, t) * mp.mpf(p)**(t*(t-1)//2) > mp.mpf(1)/n: t += 1
    return t
def f(v, a, pp, xmax):
    return max(mp.binomial(x, v) * a**v * mp.mpf(pp)**(x*(x-1)//2 - v*(v-1)//2) for x in range(v, xmax+1))
for pp in [0.5, 0.25]:
    for e in [4, 6, 9, 12]:
        n = 10**e; N = mp.mpf(n)*(n-1)/2; t = tcrit(n, pp)
        for kfac in [1, 3]:
            kappa = kfac*t; a = mp.mpf(kappa)/n
            for c in [1, 2]:
                L = N**c; xmax = 6*t
                vals = [f(v, a, pp, xmax) for v in range(2, xmax+1)]
                v0 = None
                for i in range(len(vals)):
                    if N*L*sum(vals[i:]) <= 1: v0 = i + 2; break
                print(f"p'={pp} n=1e{e} t={t} kappa={kappa} L=N^{c}: least v0 with N*L*H<=1: {v0}  (ln n/lnln n = {mp.nstr(mp.log(n)/mp.log(mp.log(n)),3)})", flush=True)
