# Round 1248: exact single-star defect vs the PL1-based bound of Theorem SST (R310).
# g = [all B fixed star pairs present] AND [at least t of the other M-B present], M = n-1.
# defect = (1-a) phi(p') + a phi(q1) - phi(p), a = kappa/n, p = p' + (1-p') a^2, q1 = p' + (1-p') a.
# bound_core = kappa^3 (1-p')^2 phi'(p) sqrt(log(e M/phi'(p))) / (4 p (1-p) sqrt(n)).
# Reports max of N|defect| / bound_core and max of sup_[p',q1] phi' / phi'(p) (window regularity).
import mpmath as mp
mp.mp.dps = 80
def tail(m, t, q):   # Pr[Bin(m,q) >= t]
    if t <= 0: return mp.mpf(1)
    if t > m: return mp.mpf(0)
    return mp.betainc(t, m - t + 1, 0, q, regularized=True)
def run(n, kappa, pp):
    M = n - 1; a = mp.mpf(kappa)/n; N = mp.mpf(n)*(n-1)/2
    p = pp + (1-pp)*a*a; q1 = pp + (1-pp)*a
    worst = (0, None); worstW = (0, None); small = (mp.mpf(0), None, None)
    Bs = [0, 1, 2, 5, 20]
    ts = sorted(set([max(0, int(round(float(pp*(M-b) + z*mp.sqrt(pp*(1-pp)*(M-b)))))) for b in Bs for z in [-6,-4,-3,-2,-1,0,1,2,3,4,6,8,12]] + [M-20, M-b if False else M-25]))
    for B in Bs:
        for t in ts:
            if t > M - B: continue
            phi = lambda q: q**B * tail(M - B, t, q)
            d1 = mp.diff(phi, p)
            if d1 <= 0: continue
            defect = (1-a)*phi(pp) + a*phi(q1) - phi(p)
            core = mp.mpf(kappa)**3*(1-pp)**2*d1*mp.sqrt(mp.log(mp.e*M/d1))/(4*p*(1-p)*mp.sqrt(n))
            r = N*abs(defect)/core
            sw = max(mp.diff(phi, pp + (q1-pp)*k/8) for k in range(9))/d1
            if d1 >= mp.mpf(10)**-30:
                if r > worst[0]: worst = (r, (B, t))
                if sw > worstW[0]: worstW = (sw, (B, t))
            else:
                if N*abs(defect) > small[0]: small = (N*abs(defect), (B, t), d1)
    print(f"n={n} kappa={kappa} p'={float(pp)}: max N|defect|/core = {mp.nstr(worst[0],4)} at (B,t)={worst[1]}; "
          f"max sup phi'/phi'(p) = {mp.nstr(worstW[0],4)} at {worstW[1]} [cases phi'(p) >= 1e-30]; "
          f"phi'(p) < 1e-30: max N|defect| = {mp.nstr(small[0],3)} at {small[1]}", flush=True)
for n in [200, 1000, 3000]:
    for kappa in [10, 30]:
        for pp in [mp.mpf('0.25'), mp.mpf('0.5')]:
            if kappa < n/5: run(n, kappa, pp)
