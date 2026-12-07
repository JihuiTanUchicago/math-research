# Round 1256: Lemma CNFH (R317) numbers: N * H_{>=v0} <= 2 n^2 sum_{v>=v0} (w kappa/n)^v + N L exp(-p' w) with the width cut w.
# For w = n^(1-eps): report the least v0 making the first term <= 1, at kappa = 3 t(n, p'), eps = 1/2 and 1/3, and L = N^2.
import mpmath as mp
mp.mp.dps = 30
def tcrit(n, p):
    t = 2
    while mp.binomial(n, t) * mp.mpf(p)**(t*(t-1)//2) > mp.mpf(1)/n: t += 1
    return t
for pp in [0.5, 0.25]:
    for e in [6, 9, 12, 18, 24]:
        n = mp.mpf(10)**e; N = n*(n-1)/2; kappa = 3*tcrit(int(n), pp)
        out = []
        for eps in [mp.mpf(1)/2, mp.mpf(1)/3]:
            w = n**(1-eps); r = w*kappa/n
            if r >= 1: out.append(f"eps={mp.nstr(eps,2)}: ratio>=1"); continue
            v0 = next(v for v in range(1, 400) if 2*n**2*r**v/(1-r) <= 1)
            wide = N*N**2*mp.e**(-pp*w)
            out.append(f"eps={mp.nstr(eps,2)}: v0={v0}, wide-clause term={mp.nstr(wide,3)}")
        print(f"p'={pp} n=1e{e} kappa={kappa}: " + "; ".join(out), flush=True)
