# Round 1535: rigorous bound for the 4-clique parity via a star at a vertex x (K4-STAR).
# E 2^(-rank/2) <= P(E1) + P(E2) + P(E3) + P(E4) + 2^(-t/2), adv <= sqrt(.), see Section 400.
import math, itertools
from scipy.stats import binom
p = math.exp(-2); L1 = -math.log(1 - p)
def bound(w, fr, fc, fm, f1, fc1, ft):
    q = 2 * p
    r = max(1, int(fr * q * w)); c0 = max(1, int(fc * q * w)); m0 = max(1, int(fm * q * w))
    m1 = max(1, int(f1 * m0 * p / 2)); pi1 = (1 - (1 - 2 * p) ** m1) / 2
    c1 = max(1, int(fc1 * c0 * pi1)); t = max(1, int(ft * min(r, c1)))
    if t >= min(r, c1): return 1.0, None
    E1 = binom.cdf(r - 1, w, q) + binom.cdf(c0 - 1, w, q) + binom.cdf(m0 - 1, w, q)
    E2 = r * binom.cdf(m1 - 1, m0, p / 2)
    E3 = r * binom.cdf(c1 - 1, c0, pi1)
    lE4 = r * math.log(2) - (c1 - t) * (r - t) * L1
    E4 = math.exp(lE4) if lE4 < 0 else 1.0
    tot = E1 + E2 + E3 + E4 + 2 ** (-t / 2)
    return min(1.0, tot), (r, c0, m0, m1, round(pi1, 3), c1, t)
def best(n):
    w = (n - 1) // 3; b = (1.0, None)
    for fr in (0.5, 0.7, 0.85):
        for fc in (0.5, 0.7, 0.85):
            for fm in (0.6, 0.8):
                for f1 in (0.3, 0.5, 0.7):
                    for fc1 in (0.5, 0.7, 0.85):
                        for ft in (0.2, 0.35, 0.5):
                            v = bound(w, fr, fc, fm, f1, fc1, ft)
                            if v[0] < b[0]: b = v
    return b
if __name__ == "__main__":
    print("| n - k | w | E 2^(-rank/2) bound | adv bound | parameters (r, c0, m0, m1, pi1, c1, t) |")
    print("|---|---|---|---|---|")
    for n in (500, 1000, 2000, 4000, 8000, 16000):
        v, par = best(n)
        print("| %d | %d | %.3g | %.3g | %s |" % (n, (n - 1) // 3, v, math.sqrt(v), par))
