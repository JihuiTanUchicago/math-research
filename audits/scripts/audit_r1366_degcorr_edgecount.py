# Audit run 96, second part: Section 227 (round 1366, Lemma DC1, R408).
#   U1  means of the degree-corrected law Yc (clique degree, non-clique degree, edge count): exact rational check.
#   U2  E[#K_k] under G(n, 1/2) for the quoted (n, k).
#   U3  EXACT edge-count advantage of Yc: given K the edge count is C(k,2) + Bin(k(n-k), p(1-r)) + Bin(C(n-k,2), p + (1-p)s),
#       independent of K. max over theta of |P[e(Yc) >= theta] - P[e(X) >= theta]|, against the Monte Carlo entries of the table.
#   U4  split-sample control of the selection bias (theta chosen on one half of the samples, advantage measured on the other half),
#       min degree and max degree, n = 200. Usage: python3 audit_r1366_degcorr_edgecount.py [M]   (default M = 20000)
import math, sys
from fractions import Fraction as Fr
import numpy as np
from scipy.stats import binom
from scipy.signal import fftconvolve
def omega_t(n):
    k = 2
    while math.comb(n, k + 1) * 0.5 ** math.comb(k + 1, 2) >= 1: k += 1
    return k
print("U1/U2 n k | clique deg mean - (n-1)p | non-clique deg mean - (n-1)p | edge mean - Np | E #K_k")
for n in [100, 200, 400, 800]:
    k = omega_t(n) + 1; p = Fr(1, 2); r = Fr(k - 1) * (1 - p) / ((n - k) * p); s = k * (n - k) * p * r / (2 * math.comb(n - k, 2) * (1 - p))
    dc = (k - 1) + (n - k) * p * (1 - r) - (n - 1) * p
    dn = k * p * (1 - r) + (n - k - 1) * (p + (1 - p) * s) - (n - 1) * p
    de = math.comb(k, 2) + k * (n - k) * p * (1 - r) + math.comb(n - k, 2) * (p + (1 - p) * s) - math.comb(n, 2) * p
    print("   ", n, k, "|", dc, "|", dn, "|", de, "| %.3g" % (math.comb(n, k) * 0.5 ** math.comb(k, 2)))
print("U3  n k | exact max |adv| of the edge count under Yc (sign) | Monte Carlo entry of the table")
mc = {200: "-0.0024 +- 0.0008", 400: "+0.0031 +- 0.0011", 800: "-0.0074 +- 0.0019"}
for n in [200, 400, 800]:
    k = omega_t(n) + 1; p = 0.5; r = (k - 1) * (1 - p) / ((n - k) * p); s = k * (n - k) * p * r / (2 * math.comb(n - k, 2) * (1 - p)); N = math.comb(n, 2)
    a = binom.pmf(np.arange(k * (n - k) + 1), k * (n - k), p * (1 - r)); b = binom.pmf(np.arange(math.comb(n - k, 2) + 1), math.comb(n - k, 2), p + (1 - p) * s)
    y = np.zeros(N + 1); c = fftconvolve(a, b); y[math.comb(k, 2):] = c[:N + 1 - math.comb(k, 2)]
    x = binom.pmf(np.arange(N + 1), N, p)
    dif = np.cumsum((y - x)[::-1])[::-1]   # P[e(Yc) >= th] - P[e(X) >= th]
    i = int(np.argmax(np.abs(dif)))
    print("    %d %d | %.2e (%s, theta - mean = %+.1f sd) | %s" % (n, k, abs(dif[i]), "+" if dif[i] > 0 else "-", (i - N * p) / math.sqrt(N * p * (1 - p)), mc[n]))
M = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
n = 200; k = omega_t(n) + 1; p = 0.5; r = (k - 1) * (1 - p) / ((n - k) * p); s = k * (n - k) * p * r / (2 * math.comb(n - k, 2) * (1 - p))
rng = np.random.default_rng(96); iu = np.triu_indices(n, 1); Nn = len(iu[0]); res = {"mindeg": ([], []), "maxdeg": ([], []), "edges": ([], [])}
for it in range(M):
    u = rng.random(Nn); v = rng.random(Nn); K = rng.choice(n, k, replace=False); inK = np.zeros(n, bool); inK[K] = True
    ci = inK[iu[0]].astype(int) + inK[iu[1]].astype(int)
    xe = u < p; ye = np.where(ci == 2, True, np.where(ci == 1, xe & (v >= r), xe | (v < s)))
    for e, j in ((xe, 0), (ye, 1)):
        deg = np.bincount(iu[0], weights=e, minlength=n) + np.bincount(iu[1], weights=e, minlength=n)
        res["mindeg"][j].append(deg.min()); res["maxdeg"][j].append(deg.max()); res["edges"][j].append(e.sum())
print("U4  n = %d, k = %d, M = %d, coupled; 'full' = max over theta on all samples (author's estimator); 'split' = theta from the first half, advantage on the second half" % (n, k, M))
for nm, (x, y) in res.items():
    x = np.array(x); y = np.array(y); h = M // 2
    def est(xx, yy, th): d = (yy >= th).astype(float) - (xx >= th).astype(float); return d.mean(), d.std() / math.sqrt(len(d))
    ths = np.unique(np.concatenate([x, y]))
    full = max((est(x, y, th) + (th,) for th in ths), key=lambda t: abs(t[0]))
    th1 = max((est(x[:h], y[:h], th) + (th,) for th in ths), key=lambda t: abs(t[0]))[2]
    sp = est(x[h:], y[h:], th1)
    print("    %-7s full %+.4f +- %.4f | split %+.4f +- %.4f" % (nm, full[0], full[1], sp[0], sp[1]))
# U5  independent-degree model of the min and max degree under Yc: clique vertex (k-1) + Bin(n-k, p(1-r)); other vertex
#     Bin(k, p(1-r)) + Bin(n-k-1, p + (1-p)s). Most extreme advantage over theta, against the split-sample Monte Carlo of U4.
print("U5  n k | model min-degree adv | model max-degree adv | k^2 ln n / n^2")
for n in [200, 400, 800, 3200, 12800]:
    k = omega_t(n) + 1; p = 0.5; r = (k - 1) * (1 - p) / ((n - k) * p); s = k * (n - k) * p * r / (2 * math.comb(n - k, 2) * (1 - p))
    cl = np.zeros(n); cl[k - 1:] = binom.pmf(np.arange(n - k + 1), n - k, p * (1 - r))
    ot = np.convolve(binom.pmf(np.arange(k + 1), k, p * (1 - r)), binom.pmf(np.arange(n - k), n - k - 1, p + (1 - p) * s))
    nu = binom.pmf(np.arange(n), n - 1, p)
    sf = lambda pm: np.cumsum(pm[::-1])[::-1]          # P[deg >= th]
    cdf = lambda pm: np.cumsum(pm)                     # P[deg <= th]
    with np.errstate(divide="ignore"):
        mn = np.exp(k * np.log(sf(cl)) + (n - k) * np.log(sf(ot))) - np.exp(n * np.log(sf(nu)))
        mx = -(np.exp(k * np.log(cdf(cl)) + (n - k) * np.log(cdf(ot))) - np.exp(n * np.log(cdf(nu))))   # P[max >= th+1] difference
    mn = mn[np.isfinite(mn)]; mx = mx[np.isfinite(mx)]
    print("    %d %d | %+.2e | %+.2e | %.2e" % (n, k, mn[np.argmax(np.abs(mn))], mx[np.argmax(np.abs(mx))], k * k * math.log(n) / n ** 2))
