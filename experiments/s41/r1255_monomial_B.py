# Round 1255: B'_v = sup_m C(m, v) p'^((m - v)/2) (high missing-set constant for arbitrary monomials, Lemma DNFH, R316)
# versus the closed bound max(1, (p'^(-1/2) * 2/ln(1/p'))^v) / sqrt(2 pi v) (Stirling); and the least v_0 with
# N * L * sum_{v >= v_0} B'_v (kappa/n)^v <= 1 for L = N, N^2, kappa = 3 t(n, p').
import mpmath as mp
mp.mp.dps = 40
def Bp(v, pp):
    return max(mp.binomial(m, v) * mp.mpf(pp)**(mp.mpf(m - v)/2) for m in range(v, 60*v + 200))
def tcrit(n, p):
    t = 2
    while mp.binomial(n, t) * mp.mpf(p)**(t*(t-1)//2) > mp.mpf(1)/n: t += 1
    return t
for pp in [0.5, 0.25]:
    Cp = mp.mpf(pp)**-0.5 * 2/mp.log(1/mp.mpf(pp))
    for v in [3, 5, 10, 20, 40]:
        print(f"p'={pp} v={v}: B'_v={mp.nstr(Bp(v,pp),6)}  Stirling bound={mp.nstr(max(1, Cp**v/mp.sqrt(2*mp.pi*v)),6)}  C_p={mp.nstr(Cp,4)}", flush=True)
    for e in [6, 12]:
        n = 10**e; N = mp.mpf(n)*(n-1)/2; kappa = 3*tcrit(n, pp)
        vals = [Bp(v, pp)*(mp.mpf(kappa)/n)**v for v in range(2, 80)]
        for c in [1, 2]:
            L = N**c
            v0 = next(i+2 for i in range(len(vals)) if N*L*sum(vals[i:]) <= 1)
            print(f"p'={pp} n=1e{e} kappa={kappa} L=N^{c}: least v0 = {v0}", flush=True)
