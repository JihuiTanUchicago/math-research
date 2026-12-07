# Audit run 97: MILESTONE_B_FILTERS_CLAUDE.md Sections 228 to 231 (rounds 1367 to 1370; R409 to R412, F208 to F211).
# Python 3 with numpy only (mpmath is absent; author scripts r1368 to r1370 cannot be run and are reimplemented where used).
# Usage: python3 audits/scripts/audit_r1367_r1370_moments_accounting.py     (about 5 minutes; V6b is the slow part)
import math, itertools, sys
sys.dont_write_bytecode = True
import numpy as np
sys.path.insert(0, "experiments/s41")
from r1367_moments import moments, law, null_sd
C = math.comb

# ---------- V1: variance of the triangle count of G(n,p), exhaustive on 5 and 6 vertices
def tri_var_exhaustive(n, p=0.5):
    pairs = list(itertools.combinations(range(n), 2)); idx = {e: i for i, e in enumerate(pairs)}
    tris = [(idx[(a, b)], idx[(a, c)], idx[(b, c)]) for a, b, c in itertools.combinations(range(n), 3)]
    m = len(pairs); g = np.arange(1 << m, dtype=np.int64)
    t = np.zeros(1 << m, dtype=np.int64)
    for (x, y, z) in tris: t += ((g >> x) & 1) * ((g >> y) & 1) * ((g >> z) & 1)
    return t.var()     # p = 1/2: uniform
print("V1  n | exact Var(#triangles), p = 1/2 | author C(n,3)(p^3-p^6)+C(n,2)C(n-2,2)(p^5-p^6) | with factor 2 on the second term")
for n in (5, 6):
    p = 0.5; a1 = C(n, 3) * (p**3 - p**6); a2 = C(n, 2) * C(n - 2, 2) * (p**5 - p**6)
    print(f"    {n} | {tri_var_exhaustive(n):.6f} | {a1 + a2:.6f} | {a1 + 2 * a2:.6f}")

# ---------- V2: the null value of sum of squared codegrees used by r1367_moments.py
def null_cod2(n, p): m = (n - 2) * p * p; return C(n, 2) * (m * m + (n - 2) * p * p * (1 - p * p))
def cod2_exhaustive(n, p=0.5):
    pairs = list(itertools.combinations(range(n), 2)); idx = {e: i for i, e in enumerate(pairs)}
    m = len(pairs); g = np.arange(1 << m, dtype=np.int64); tot = np.zeros(1 << m)
    for x, y in pairs:
        c = np.zeros(1 << m, dtype=np.int64)
        for z in range(n):
            if z in (x, y): continue
            c += ((g >> idx[tuple(sorted((x, z)))]) & 1) * ((g >> idx[tuple(sorted((y, z)))]) & 1)
        tot += c * c
    return tot.mean()
print("V2a n | exhaustive E sum codeg^2 under G(n,1/2) | closed form | author's null moments(n,k=3,p,p,inside=p)['cod2']")
for n in (5, 6):
    print(f"    {n} | {cod2_exhaustive(n):.4f} | {null_cod2(n, 0.5):.4f} | {moments(n, 3, 0.5, 0.5, inside=0.5)['cod2']:.4f}")
print("V2b n k | author's cod2 shift | corrected shift (Yc - true null) | author's implied null sd | corrected shift in sd | triangle shift, author's sd, corrected sd")
for n, k, sd_author in ((200, 12, 20126 / 0.0146), (400, 14, 64269 / 0.0057), (800, 15, None)):
    p = 0.5; r = (k - 1) * (1 - p) / ((n - k) * p); s = k * (n - k) * p * r / (2 * C(n - k, 2) * (1 - p))
    a, b = law(n, k, p, r, s); Y = moments(n, k, a, b); X = moments(n, k, p, p, inside=p)
    dt = Y['tri'] - X['tri']; vt = C(n, 3) * (p**3 - p**6) + 2 * C(n, 2) * C(n - 2, 2) * (p**5 - p**6)
    dc_a = Y['cod2'] - X['cod2']; dc = Y['cod2'] - null_cod2(n, p)
    sds = f"{sd_author:.3g} | {dc / sd_author:+.4f}" if sd_author else "- | -"
    print(f"    {n} {k} | {dc_a:+.0f} | {dc:+.0f} | {sds} | {dt:+.1f}, {dt / null_sd(n, p)['tri']:+.4f}, {dt / math.sqrt(vt):+.4f}")

# ---------- V3: the degree-variance statistic D = sum_v deg^2 - 4 E^2 / n (edge-orthogonal part of sum deg^2)
print("V3  n k | shift of sum deg^2 | exact shift of D | Monte Carlo null sd of sum deg^2 and of D | shift of D in its null sd")
rng = np.random.default_rng(97)
for n, k in ((200, 12), (400, 14)):
    p = 0.5; r = (k - 1) * (1 - p) / ((n - k) * p); s = k * (n - k) * p * r / (2 * C(n - k, 2) * (1 - p))
    a, b = law(n, k, p, r, s); Y = moments(n, k, a, b); X = moments(n, k, p, p, inside=p)
    varE_Y = k * (n - k) * a * (1 - a) + C(n - k, 2) * b * (1 - b); varE_X = C(n, 2) * p * (1 - p)
    dD = (Y['deg2'] - X['deg2']) - 4 * (varE_Y - varE_X) / n      # edge means are equal
    M = 3000; d2 = np.empty(M); D = np.empty(M)
    for i in range(M):
        U = np.triu(rng.random((n, n)) < p, 1); A = U | U.T; deg = A.sum(1).astype(float)
        d2[i] = (deg**2).sum(); D[i] = d2[i] - deg.sum()**2 / n
    print(f"    {n} {k} | {Y['deg2'] - X['deg2']:+.1f} | {dD:+.1f} | {d2.std():.0f}, {D.std():.0f} | {dD / D.std():+.4f}  (against sum deg^2: {(Y['deg2'] - X['deg2']) / d2.std():+.4f})")

# ---------- V4: Lemma QSF-ACC, the AND-gate step. Exact example on n = 6, k = 3, p = 1/2.
# m = x_12 AND x_34 (one AND gate, inputs are the clique indicators K_{12}, K_{34}); l = 4, approximator A~ = [K_{1234}].
def PY_event(n, k, p, edges_needed):   # P_Y[all edges of the list present], Y = G(n,p) + K_k on a uniform k-set
    tot = 0.0; cnt = 0
    for K in itertools.combinations(range(n), k):
        Ks = set(K); free = sum(1 for (x, y) in edges_needed if not (x in Ks and y in Ks)); tot += p**free; cnt += 1
    return tot / cnt
n, k, p = 6, 3, 0.5
E2 = [(0, 1), (2, 3)]; K4 = list(itertools.combinations(range(4), 2))
adv_m = PY_event(n, k, p, E2) - p**2; adv_A = PY_event(n, k, p, K4) - p**6
qY = max(PY_event(n, k, p, list(itertools.combinations(range(x), 2))) for x in (5, 6))
print("V4  n = 6, k = 3, p = 1/2, m = [K_12] AND [K_34], l = 4, A~ = [K_1234], no pluck (S = 1, L = 1, beta = 0):")
print(f"    adv(m) = {adv_m:.6f}; adv(A~) = {adv_A:.6f}; q_Y(4) = {qY:.6f}; stated bound adv(A~) + q_Y = {adv_A + qY:.6f}")
print(f"    true false-negative charge of the gate under Y: P_Y[K_12, K_34, not K_1234] = {PY_event(n, k, p, E2) - PY_event(n, k, p, K4):.6f}")
print("    closure charge of two disjoint edges at threshold density, p^2 (1 - p^4) (null part), and S allowed by target (ln n)^(-1/2):")
for name, ln_n, k in (("k = ln n, n = 2^64", 64 * math.log(2), 44), ("k = (ln n)^2, n = 2^64", 64 * math.log(2), 1967), ("k = (ln n)^3, n = 2^64", 64 * math.log(2), 87300), ("k = (ln n)^2, n = 2^1024", 1024 * math.log(2), 503791)):
    p = math.exp(-2 * ln_n / (k - 1)); ch = p * p * (1 - p**4)
    print(f"      {name}: p = {p:.5f}, charge = {ch:.3e}, S <= {ln_n**-0.5 / ch:.1f}")

# ---------- V5: OBST exponent and OBST-V at l = 2
print("V5a exponent 2c C(l,2) - C(l+1,2) | l((2c-1) l - (2c+1))/2 | author's l((2c-1/2) l - (2c+1/2))/2")
for c in (1, 2):
    for l in (3, 5): print(f"    c={c} l={l}: {2 * c * C(l, 2) - C(l + 1, 2)} | {l * ((2 * c - 1) * l - (2 * c + 1)) / 2} | {l * ((2 * c - 0.5) * l - (2 * c + 0.5)) / 2}")
print("V5b OBST-V at l = 2, S = 2: S ln(1/beta)^2 p against target (beta = target/(8 S L), L = ln(1/beta)/p)")
for n, k in ((10**6, 3), (10**9, 3), (2.0**64, 5)):
    p = n ** (-2 / (k - 1)); target = math.log(n) ** -0.5; S = 2; l1b = 5.0
    for _ in range(50): l1b = math.log(8 * S * (l1b / p) / target)
    print(f"    n={n:.3g} k={k}: p={p:.3g}, S ln(1/beta)^2 p = {S * l1b**2 * p:.3g}, target = {target:.3g}")
print("V5c OBST-V constant when q is near 1: ln(1/beta)/(-ln(1-q)) - 1 against ln(1/beta)/q, ln(1/beta) = 2000")
for q in (0.01, 0.5, 0.9, 0.9986): print(f"    q={q}: {2000 / -math.log(1 - q) - 1:.1f} against {2000 / q:.1f}")

# ---------- V6: CLQF table (reimplementation with exact log binomials) and the window between OBST-V and CLQF
def lC(a, b):   # ln C(a, b), a real or integer >= b, b integer
    if b < 0 or a < b: return -math.inf
    return math.fsum(math.log((a - i) / (i + 1)) for i in range(int(b)))
def clqf(ln_n, k, l, beta=1e-6):
    lp = -2 * ln_n / (k - 1); tgt = math.log((1 - beta) / 2); lo, hi = float(l), math.exp(min(ln_n, 700.0))
    for _ in range(300):
        mid = math.sqrt(lo * hi) if hi / lo > 4 else (lo + hi) / 2
        if lC(mid, l) + C(l, 2) * lp <= tgt: lo = mid
        else: hi = mid
    u = math.floor(lo)
    if u < l: return None
    lM = max(lC(u - b, l - b) + (C(l, 2) - C(b, 2)) * lp for b in range(l))
    return u, lM, lC(u, l) / (C(l, 2) * -lp)
print("V6a k n l | u | max_b ln M_b | c      (author: 466, -0.70, 0.978 / 8.4e4, -0.69, 0.9997 / 68, +2.44 / 305, +12.1)")
L64 = 64 * math.log(2)
for k, l in ((44, 6), (1967, 295), (1967, 44), (87300, 295)):
    u, lM, c = clqf(L64, k, l); print(f"    {k} 2^64 {l} | {u:.4g} | {lM:+.2f} | {c:.4f}")
print("V6b window of term sizes covered by neither OBST-V (disjoint family fits) nor CLQF (max_b ln M_b < 0); sqrt(k ln n) for comparison")
for name, ln_n, k in (("k = ln n", L64, 44), ("k = (ln n)^1.5", L64, 295), ("k = (ln n)^2", L64, 1967), ("k = (ln n)^2.5", L64, 13100), ("k = (ln n)^2, n = 2^256", 256 * math.log(2), 31486)):
    Lam = 2 * ln_n / (k - 1); l1b = ln_n**2     # ln(1/beta) at S = n^(ln n), lower estimate
    unc = []
    for l in range(3, min(k, 1500)):
        obstv = C(l, 2) * Lam <= ln_n - math.log(l * l1b)
        if obstv: continue
        r = clqf(ln_n, k, l)
        if r is None or r[1] >= 0: unc.append(l)
    rng_txt = f"{unc[0]} to {unc[-1]} ({len(unc)} values)" if unc else "none"
    print(f"    {name}: uncovered l = {rng_txt}; sqrt(k) = {math.sqrt(k):.0f}, sqrt(k ln n) = {math.sqrt(k * ln_n):.0f} (scan l < {min(k, 1500)})")

# ---------- V7: Computation 2 of Section 231, u = 11, l = 5, p = 1/2
u, l, p, M = 11, 5, 0.5, 200000
pairs = list(itertools.combinations(range(u), 2)); idx = {e: i for i, e in enumerate(pairs)}
G = rng.random((M, len(pairs))) < p
print("V7  u = 11, l = 5, p = 1/2, M = 200000: b | P[some A > B with K_A | K_B] | Markov | author 0.212, 0.111, 0.105, 0.156, 0.361")
for b in range(l):
    Gb = G.copy()
    for e in itertools.combinations(range(b), 2): Gb[:, idx[e]] = True
    hit = np.zeros(M, bool)
    for A in itertools.combinations(range(u), l):
        if set(range(b)) <= set(A): hit |= Gb[:, [idx[e] for e in itertools.combinations(A, 2)]].all(1)
    print(f"    {b} | {hit.mean():.4f} | {C(u - b, l - b) * p**(C(l, 2) - C(b, 2)):.3f}")
print(f"    exact b = 4: {1 - (1 - p**4)**7:.4f}")

# ---------- V8: one row of the table of Section 230 (l = 2, k = ln n, n = 2^64), floats
ln_n = L64; k = 44; lp = -2 * ln_n / (k - 1); lt = -0.5 * math.log(ln_n); lS = ln_n**2; lL = 0.0
for _ in range(60):
    l1b = lS + lL + math.log(8) - lt; lr = math.log(l1b) - lp; lL = math.lgamma(3) + 2 * lr
def lPY(x):
    return math.log(sum(math.exp(lC(k, j) + lC(math.exp(ln_n) - k, x - j) - lC(math.exp(ln_n), x) + (C(x, 2) - C(j, 2)) * lp) for j in range(x + 1)))
print(f"V8  Section 230 table, k = ln n, n = 2^64, l = 2: ln S_max = {lt - math.log(4) - 2 * lL - max(lPY(3), lPY(4)):.1f} (author -37.1)")
