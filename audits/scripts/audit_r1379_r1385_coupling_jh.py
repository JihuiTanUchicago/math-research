#!/usr/bin/env python3
"""Audit run 99: MILESTONE_B_FILTERS_CLAUDE.md Sections 240 to 246 (rounds 1379 to 1385; R421 to R428).
Standard library + numpy only (no mpmath).  Run: python3 audits/scripts/audit_r1379_r1385_coupling_jh.py   (about 3.5 min)
V1 RA table (R421) with Decimal;  V2 matched-law flip table (R427) with Decimal;  V3 the 1.294 instance and tribes;
V4 COUP / WCOUP / GCOUP identities and bounds by brute force (random couplings, all orders);
V5 JH (R428): constants g(l), the envelope, exact enumeration on n = 6 of HARRIS + Janson, the mediant claim."""
import sys, math, itertools, random
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
import numpy as np
sys.dont_write_bytecode = True
getcontext().prec = 260
random.seed(99); rng = np.random.default_rng(99)
C2 = lambda j: j * (j - 1) // 2

def hyp(j, x, k, n):                       # exact P[|S cap K| = j], |S| = x, K uniform k-set of [n]
    return F(math.comb(x, j) * math.comb(n - x, k - j), math.comb(n, k))
def fd(fr): return D(fr.numerator) / D(fr.denominator)
def pthr(n, k): return D(n) ** (D(-2) / D(k - 1))
def rho(x, k, n):
    p = pthr(n, k)
    return sum(fd(hyp(j, x, k, n)) * (p ** (-C2(j)) - 1) for j in range(2, min(x, k) + 1))

print("V1  R421 rho(x) = sum_(j>=2) hyp(j; x, k, n) (p^(-C(j,2)) - 1) at p = n^(-2/(k-1))")
for n, k, xs in [(60, 6, [3, 4, 5, 6]), (120, 6, [3, 4, 5, 6]), (2 ** 64, 44, [3, 4, 11, 22, 33, 43, 44]),
                 (2 ** 64, 1967, [3, 4, 491, 983, 1475, 1966, 1967]), (2 ** 256, 177, [3, 4, 44, 88, 132, 176, 177])]:
    p = pthr(n, k)
    row = []
    for x in xs:
        r = rho(x, k, n); lead = D(C2(x)) * (D(k) / D(n)) ** 2 * (1 / p - 1)
        row.append(f"x={x}: {r:.2E} (j=2 heuristic {lead:.1E})")
    print(f"    n={'2^%d' % (n.bit_length() - 1) if n > 10 ** 6 else n} k={k}: " + "; ".join(row))

print("V2  R427 matched law Y = thin(X) u K_k, keep prob (p - d)/p, d = C(k,2)(1-p)/N; single x-clique, exact")
for n, k, x in [(60, 6, 3), (120, 6, 3), (10 ** 6, 12, 3), (10 ** 6, 12, 4), (2 ** 64, 44, 3), (2 ** 64, 44, 4)]:
    p = pthr(n, k); N = D(math.comb(n, 2)); pi = D(C2(k)) / N
    q = p ** C2(x)
    out = []
    for name, d in (("d*", pi * (1 - p)), ("exact match", pi * (1 - p) / (1 - pi))):
        pp = p - d
        PY = sum(fd(hyp(j, x, k, n)) * pp ** (C2(x) - C2(j)) for j in range(0, x + 1))
        p10 = q * (1 - sum(fd(hyp(j, x, k, n)) * (pp / p) ** (C2(x) - C2(j)) for j in range(0, x + 1)))
        adv = PY - q; flip = 2 * p10 + adv
        out.append(f"[{name}] adv={adv:.2E} P[flip]={flip:.2E} ratio={flip / abs(adv):.2E}")
    print(f"    n={n if n <= 10 ** 6 else '2^64'} k={k} x={x}: dominated adv={q * rho(x, k, n):.2E}; " + "; ".join(out))

# ---------------------------------------------------------------- multilinear tools (as in run 98)
tn, tw = np.polynomial.legendre.leggauss(40); tn = (tn + 1) / 2; tw = tw / 2
def weights(x):
    w = np.ones(1)
    for xj in x: w = np.concatenate([w * (1 - xj), w * xj])
    return w
def Rt(Rv, x): return float(weights(x) @ Rv)
def d1(Rv, x, i):
    x1 = np.array(x, float); x0 = x1.copy(); x1[i] = 1; x0[i] = 0
    return Rt(Rv, x1) - Rt(Rv, x0)
def phi_exact(Rv, q, a):
    return np.array([sum(w * ((q[i] + a[i]) * d1(Rv, t * (q + a), i) - q[i] * d1(Rv, t * q, i)) for t, w in zip(tn, tw))
                     for i in range(len(q))])
print("V3  Section 240 (1): R = x2 OR (x0 AND x1), q = 0.98, signal on x2 only")
idx = np.arange(8); Rv = (((idx >> 2) & 1) | ((idx & 1) & ((idx >> 1) & 1))).astype(float)
q = np.full(3, 0.98); a = np.array([0, 0, 1e-5])
ph = phi_exact(Rv, q, a); qinf = sum(q[i] * d1(Rv, q, i) for i in range(3)); m = max(a / q)
print(f"    phi/max(a/q) = {ph / m}; sum q Inf = {qinf:.4f}; ratio = {abs(ph).sum() / (m * max(1, qinf)):.4f}")
print("    tribes (run 98 counterexample to C1322'), m tribes of width w, signal on the leaves of half of the tribes; exact, J = m w <= 12")
print("    (m = 2, w = 3 is a DNF with 2 terms of size 3 on 6 inputs: inside the search space of r1379_mixed_search.py):")
for mm, w, q0 in [(2, 2, 0.99), (2, 3, 0.99), (2, 4, 0.995), (4, 3, 0.9), (3, 4, 0.95)]:
    J = mm * w; idx = np.arange(2 ** J); R = np.zeros(2 ** J, bool)
    for T in range(mm):
        t = np.ones(2 ** J, bool)
        for b in range(w): t &= ((idx >> (T * w + b)) & 1).astype(bool)
        R |= t
    q = np.full(J, q0); a = np.zeros(J); a[: (mm // 2) * w] = 1e-5 * q0
    ph = phi_exact(R.astype(float), q, a); qinf = sum(q[i] * d1(R.astype(float), q, i) for i in range(J))
    print(f"      m={mm} w={w} q={q0}: ratio sum|phi| / (max(a/q) max(1, sum q Inf)) = {abs(ph).sum() / (1e-5 * max(1, qinf)):.3f}  (sum q Inf = {qinf:.3f})")

# ---------------------------------------------------------------- V4
print("V4  COUP / WCOUP / GCOUP: J = 4 gates, random monotone R, random couplings of two laws on {0,1}^4 (exact)")
J = 4; ST = list(itertools.product((0, 1), repeat=J)); perms = list(itertools.permutations(range(J)))
def rand_monotone():
    terms = [random.sample(range(J), random.randint(1, 3)) for _ in range(random.randint(1, 3))]
    return {g: int(any(all(g[i] for i in t) for t in terms)) for g in ST}
def u_table(R):
    U = {}
    for g in ST:
        u = [0.0] * J
        for i in range(J):
            if not g[i]: continue
            oth = [j for j in range(J) if j != i]
            for r in range(J):
                for S in itertools.combinations(oth, r):
                    h1 = tuple(1 if j == i else (g[j] if j in S else 0) for j in range(J))
                    h0 = tuple(0 if j == i else (g[j] if j in S else 0) for j in range(J))
                    u[i] += math.factorial(r) * math.factorial(J - 1 - r) / math.factorial(J) * (R[h1] - R[h0])
        U[g] = u
    return U
def shapley(R, PX, PY):
    def v(T): return sum((PY[g] - PX[g]) * R[tuple(g[j] if j in T else 0 for j in range(J))] for g in ST)
    phi = [0.0] * J
    for o in perms:
        T = set(); prev = v(T)
        for i in o:
            T.add(i); cur = v(T); phi[i] += (cur - prev) / len(perms); prev = cur
    return phi
worst = dict(ident=0, eff=0, shap=0, coup=-9, wcoup=-9, gcoup=-9, orneg=-9, w2c=-9, compl=0)
ncompl = 0
for trial in range(400):
    R = rand_monotone() if trial % 4 else {g: int(all(g)) for g in ST} if trial % 8 else {g: int((g[0] and g[1]) or (g[0] and g[1] and g[2])) for g in ST}
    U = u_table(R); zero = (0,) * J
    for g in ST:
        worst["ident"] = max(worst["ident"], abs(sum(U[g]) - (R[g] - R[zero])), -min(U[g]))
    mono = trial % 2 == 0
    pairs = [(x, y) for x in ST for y in ST if (not mono) or all(a <= b for a, b in zip(x, y))]
    sel = random.sample(pairs, 12); wts = [random.random() for _ in sel]; s = sum(wts); wts = [w / s for w in wts]
    PX = {g: 0.0 for g in ST}; PY = {g: 0.0 for g in ST}
    for (x, y), w in zip(sel, wts): PX[x] += w; PY[y] += w
    phi = shapley(R, PX, PY)
    rep = [sum(w * (U[y][i] - U[x][i]) for (x, y), w in zip(sel, wts)) for i in range(J)]
    worst["shap"] = max(worst["shap"], max(abs(a - b) for a, b in zip(phi, rep)))
    total = sum(w * (R[y] - R[x]) for (x, y), w in zip(sel, wts))
    worst["eff"] = max(worst["eff"], abs(sum(phi) - total))
    pflip = sum(w for (x, y), w in zip(sel, wts) if x != y)
    sabs = sum(abs(t) for t in phi)
    worst["gcoup"] = max(worst["gcoup"], sabs - 2 * pflip)
    if mono:
        extra = sum(w * sum(max(U[x][i] - U[y][i], 0) for i in range(J)) for (x, y), w in zip(sel, wts))
        worst["wcoup"] = max(worst["wcoup"], sabs - (total + 2 * extra))
        worst["w2c"] = max(worst["w2c"], (total + 2 * extra) - 2 * pflip,
                           extra - sum(w * (R[x] - R[zero]) for (x, y), w in zip(sel, wts) if x != y))
        superm = all(R[tuple(max(a, b) for a, b in zip(g, h))] + R[tuple(min(a, b) for a, b in zip(g, h))] >= R[g] + R[h] for g in ST for h in ST)
        if superm: ncompl += 1; worst["compl"] = max(worst["compl"], extra)
    # OR remainder, sharper bound on negative parts (monotone couplings only)
    if mono:
        Ror = {g: int(any(g)) for g in ST}; phio = shapley(Ror, PX, PY)
        worst["orneg"] = max(worst["orneg"], sum(max(-t, 0) for t in phio) - sum(w for (x, y), w in zip(sel, wts) if sum(y) > sum(x) >= 1))
print("    max |sum_i u_i - (R(g) - R(0))| and negative u:", f"{worst['ident']:.1e}", "| max |phi' - E[u(Y) - u(X)]|:", f"{worst['shap']:.1e}", "| efficiency:", f"{worst['eff']:.1e}")
print(f"    max (sum|phi'| - 2 P[flip]) over all couplings (GCOUP, must be <= 0): {worst['gcoup']:.3e}")
print(f"    monotone couplings: max (sum|phi'| - total - 2 extra) = {worst['wcoup']:.3e}; max (WCOUP - COUP, extra - E[(R(gX)-R(0)) 1 flip]) = {worst['w2c']:.3e}")
print(f"    supermodular (complement) remainders met: {ncompl}, max extra term = {worst['compl']:.1e}; OR: max (sum phi^- - P[N_Y > N_X >= 1]) = {worst['orneg']:.3e}")

# ---------------------------------------------------------------- V5
print("V5  JH (R428)")
def g_fun(x, k, n, p): return sum(math.comb(x, a) * p ** (-C2(a)) * math.perm(k, a) / math.perm(n, a) for a in range(2, x + 1))
p60 = 60 ** (-2 / 5)
print(f"    n=60 k=6 p={p60:.4f}: g(3)={g_fun(3, 6, 60, p60):.4f} g(4)={g_fun(4, 6, 60, p60):.4f}; g/e = {g_fun(3, 6, 60, p60) / math.e:.4f}, {g_fun(4, 6, 60, p60) / math.e:.4f}; rho(3)={float(rho(3, 6, 60)):.4f} rho(4)={float(rho(4, 6, 60)):.4f}")
def jh_min(mu, Dl): return mu * min(1, math.exp(-mu + Dl / 2), math.exp(-mu * mu / (2 * Dl)) if Dl >= mu else 9e99)
for mu, Dl, g, quoted in [(0.99, 0.025, 0.2104, 0.0783), (2.99, 0.234, 0.2104, 0.0355), (0.93, 0.201, 0.2104, 0.0853), (2.51, 1.433, 0.2104, 0.0880),
                          (0.60, 0.326, 0.2104, 0.0813), (0.85, 0.642, 0.2104, 0.1052), (0.98, 0.154, g_fun(4, 6, 60, p60), 0.4565)]:
    print(f"      mu={mu} Delta={Dl}: g mu min(..) = {g * jh_min(mu, Dl):.4f} (table {quoted})")
wa = wb = -9; big = 0
for _ in range(200000):
    Dl = math.exp(random.uniform(-6, 6)); mu = math.exp(random.uniform(-6, 7))
    v = jh_min(mu, Dl)
    wa = max(wa, v / max(math.exp(Dl / 2 - 1), math.sqrt(Dl / math.e)))
    wb = max(wb, v / (math.exp(Dl / 2 - 1) if Dl <= 1 else math.sqrt(Dl / math.e)))
print(f"    envelope: sup of mu min(...) / max(e^(Delta/2-1), sqrt(Delta/e)) = {wa:.4f}; / refined [e^(Delta/2-1) if Delta<=1 else sqrt(Delta/e)] = {wb:.4f} (both must be <= 1)")
print(f"    at Delta = 40: author's envelope {max(math.exp(19), math.sqrt(40 / math.e)):.3e}, refined {math.sqrt(40 / math.e):.3f}")

n = 6; verts = range(n); E = list(itertools.combinations(verts, 2)); eidx = {e: i for i, e in enumerate(E)}
G = np.arange(2 ** len(E), dtype=np.int64); pop = np.zeros(len(G), np.int64)
for i in range(len(E)): pop += (G >> i) & 1
def cmask(S): return sum(1 << eidx[e] for e in itertools.combinations(sorted(S), 2))
def probs(fam, k, p):
    wt = p ** pop * (1 - p) ** (len(E) - pop)
    def ind(Gs):
        r = np.zeros(len(Gs), bool)
        for t in fam: r |= (Gs & t) == t
        return r
    PX = float(wt @ ind(G)); Ks = list(itertools.combinations(verts, k))
    PY = sum(float(wt @ ind(G | cmask(K))) for K in Ks) / len(Ks)
    return PX, PY
tri = list(itertools.combinations(verts, 3)); bad_h = bad_j = bad_j2 = 0; ntest = 0; worst_h = 0; worst_m = -9; worst_md = -9; ex = None
for trial in range(300):
    k = random.choice([3, 4]); p = random.choice([0.15, 0.3, 0.5]); l = random.choice([3, 3, 4])
    pool = list(itertools.combinations(verts, l)); sets = random.sample(pool, random.randint(1, min(8, len(pool))))
    fam = [cmask(S) for S in sets]
    PX, PY = probs(fam, k, p); adv = PY - PX
    mu = len(sets) * p ** C2(l)
    Dl = sum(p ** (2 * C2(l) - C2(len(set(a) & set(b)))) for a in sets for b in sets if a != b and len(set(a) & set(b)) >= 2)
    g = g_fun(l, k, n, p); P0 = 1 - PX
    ntest += 1
    if adv > g * mu * P0 + 1e-12: bad_h += 1
    worst_h = max(worst_h, adv / (g * mu * P0))
    if P0 > math.exp(-mu + Dl / 2) + 1e-12: bad_j += 1
    if Dl >= mu and P0 > math.exp(-mu * mu / (2 * Dl)) + 1e-12: bad_j2 += 1
    rhos = [float(rho(l, k, n)) for _ in sets]
    # relative advantage of the OR against the single-term value at the SAME p (rho depends on p: recompute)
    r1 = sum(float(hyp(j, l, k, n)) * (p ** (-C2(j)) - 1) for j in range(2, min(l, k) + 1))
    disjoint = all(len(set(a) & set(b)) <= 1 for a in sets for b in sets if a != b)
    val = adv / PX - r1
    if disjoint: worst_md = max(worst_md, val)
    elif val > worst_m: worst_m = val; ex = (sets, k, p, adv / PX, r1)
print(f"    exact enumeration n = 6 ({ntest} random families of l-cliques, l in {{3,4}}, k in {{3,4}}, p in {{0.15,0.3,0.5}}):")
print(f"      HARRIS adv <= g mu P[A(N)=0] violated: {bad_h} (max adv / bound = {worst_h:.3f}); Janson e^(-mu+Delta/2) violated: {bad_j}; e^(-mu^2/(2 Delta)) violated: {bad_j2}")
print(f"      mediant: max (a/q of the OR - rho(l)) over edge-disjoint families = {worst_md:.3e} (claim: <= 0); over overlapping families = {worst_m:.3e}")
if worst_m > 1e-12: print(f"      overlapping example: sets={ex[0]} k={ex[1]} p={ex[2]}: a/q(OR)={ex[3]:.4f} > rho={ex[4]:.4f}")
