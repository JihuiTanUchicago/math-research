# Audit run 97, Section 231 (R412, F211): where does the clique-family counterexample stop at the term size C1320 needs,
# l = floor(sqrt(k ln n))?  Exact criterion max_b ln M_b < 0 (beta = 1e-6), fast recurrences; python3, a few seconds.
import math
def clqf_ok(ln_n, k, l, beta=1e-6):
    lp = -2 * ln_n / (k - 1); tgt = math.log((1 - beta) / 2); cl2 = l * (l - 1) / 2
    def lC(a): return math.fsum(math.log((a - i) / (i + 1)) for i in range(l))
    lo, hi = float(l), math.exp(min(ln_n, 600.0))   # 600: lo * hi must not overflow
    for _ in range(200):
        mid = math.sqrt(lo * hi) if hi / lo > 4 else (lo + hi) / 2
        if lC(mid) + cl2 * lp <= tgt: lo = mid
        else: hi = mid
    u = math.floor(lo)
    if u < l: return None
    cur = lC(u); best = -math.inf           # cur = ln C(u-b, l-b)
    for b in range(l):
        best = max(best, cur + (cl2 - b * (b - 1) / 2) * lp)
        cur += math.log((l - b) / (u - b))
    return best < 0, best, u
print("n | largest k with a valid counterexample at l = floor(sqrt(k ln n)) | as a power of ln n | (ln n)^2 | (ln n)^3 | (ln n)^3/(ln l)^2")
for e in (64, 256, 1024):
    ln_n = e * math.log(2); lo, hi = ln_n**2 / 4, ln_n**3
    for _ in range(40):
        mid = math.sqrt(lo * hi); l = int(math.sqrt(mid * ln_n)); r = clqf_ok(ln_n, int(mid), l)
        if r and r[0]: lo = mid
        else: hi = mid
        if hi / lo < 1.01: break
    l = int(math.sqrt(lo * ln_n))
    print(f"2^{e} | {lo:.4g} | (ln n)^{math.log(lo) / math.log(ln_n):.2f} | {ln_n**2:.4g} | {ln_n**3:.4g} | {ln_n**3 / math.log(l)**2:.4g}")
print("k = (ln n)^2.5, n = 2^64 (k = 13100): l | valid counterexample | max_b ln M_b | u")
ln_n = 64 * math.log(2)
for l in (762, 1000, 1500, 1900, 2100, 3000, 6000):
    ok, lM, u = clqf_ok(ln_n, 13100, l); print(f"   {l} | {ok} | {lM:+.2f} | {u}")
