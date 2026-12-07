# Audit run 98 (second AI audit): MILESTONE_B_FILTERS_CLAUDE.md Sections 232 to 239 (rounds 1371 to 1378, R413 to R420).
# Standard library + numpy only. Run: python3 audits/scripts/audit_r1371_r1378_differential.py   (about 1 to 2 minutes)
#   V1  RANDF (R413): the kernel criterion for EVERY b = 0..l-1 (the author scans a subset of b and needs mpmath),
#       with an explicit Chernoff + union bound, on the author's rows and on whole ranges of l.
#   V2  SHF (R417) and OWEN (R418): Shapley charge by brute force over all orders against the closed forms, for
#       arbitrary (correlated, signed) pairs of laws on the gate values.
#   V3  TL (R415): first-order charge of the first gate of an OR of J equal independent gates is a (1-q)^(J-2) (1 - J q).
#   V4  PIS (R420), F215 numbers, and the bound  sum_(i != j) q_i Int_0^1 t |d_ij R~(t q)| dt <= 2  (auditor's lemma).
#   V5  C1322' (Section 239): tribes counterexample (read-once), exact charges for product laws.
#   V6  RO (R419): rows d = 2, 4 with all leaves signal, by brute force over 2^J states.
import sys, math, itertools
sys.dont_write_bytecode = True
import numpy as np

rng = np.random.default_rng(98)

# ---------------------------------------------------------------- V1
def randf_check(log2n, k, l):
    ln = log2n * math.log(2.0)
    Lam = 2 * ln / (k - 1)
    lS = ln * ln
    ltarget = -0.5 * math.log(ln)
    lm = 0.0
    for _ in range(80):
        l1b = lS + lm + math.log(8) - ltarget          # ln(1/beta)
        lm = math.log(l1b / 2) + math.comb(l, 2) * Lam
    lCnl = sum(math.log(2.0) * log2n - math.log(i + 1) for i in range(l))   # upper bound on ln C(n,l), n huge
    worst, wb = -1e300, None
    lpi = 0.0
    lClb = 0.0
    for b in range(0, l):
        e = math.comb(l, 2) - math.comb(b, 2)
        x = e * Lam
        lw = (-x + 1e-12) if x > 40 else math.log(-math.log1p(-math.exp(-x)))   # ln(-ln(1 - p^e)), upper bound
        if b == 0:
            ld = lm
        else:
            lpi += math.log(l - b + 1) - ln + 1e-15          # ln pi_b <= sum ln((l-i)/n) + tiny
            lClb += math.log(l - b + 1) - math.log(b)
            lmu = lm + lpi
            lpairs = lm + lClb + ln                          # union over (member, b-subset), failure 1/n per b
            ls = max(0.0, lmu + 2.0)                         # s >= e^2 mu and s >= 1
            while lpairs + math.exp(min(ls, 700)) * (1 + lmu - ls) > 0:
                ls += 0.05
                if ls > 700: break
            ld = np.logaddexp(0.0, ls)                       # d_B <= 1 + s
        val = ld + lw - math.log(l1b)
        if val > worst: worst, wb = val, b
    return lm, lm / (math.comb(l, 2) * Lam), worst, wb, lm < lCnl - 1

print("V1  RANDF: worst over ALL kernels b = 0..l-1 of ln(d_B w_b / ln(1/beta)) (< 0: no robust kernel); fits: ln m < ln C(n,l) - 1")
for name, e, k, ls in [("(ln n)^2", 64, 1967, (295, 590)), ("(ln n)^3", 64, 87300, (1967, 3935)),
                       ("n^(1/4)", 64, 65536, (1705, 3410)), ("(ln n)^2", 256, 31486, (2363, 4727))]:
    for l in ls:
        lm, c, worst, wb, fits = randf_check(e, k, l)
        print(f"    {name:9s} n=2^{e} k={k} l={l}: ln|F|={lm:.1f} c={c:.4f} worst={worst:.3f} (b={wb}) fits={fits}")
for name, e, k, lrange in [("ln n", 64, 44, range(3, 44)), ("(ln n)^1.5", 64, 295, range(3, 295)),
                           ("(ln n)^2", 64, 1967, range(3, 700)), ("(ln n)^2.5", 64, 13100, range(3, 3000, 37)),
                           ("(ln n)^3", 64, 87300, range(3, 5000, 61)), ("(ln n)^2", 256, 31486, range(3, 5000, 61))]:
    bad, nofit, wmax = [], [], -1e300
    for l in lrange:
        lm, c, worst, wb, fits = randf_check(e, k, l)
        if not fits: nofit.append(l)
        elif worst >= 0: bad.append((l, wb, round(worst, 2)))
        if fits: wmax = max(wmax, worst)
    print(f"    range {name:10s} n=2^{e} k={k}, l in [{lrange[0]}, {lrange[-1]}] ({len(lrange)} values): "
          f"criterion fails at {bad[:6] if bad else 'no l'}; family does not fit for l = {nofit if len(nofit) < 8 else (nofit[0], '...', nofit[-1])}; max worst = {wmax:.3f}")

# ---------------------------------------------------------------- generic multilinear tools
tn, tw = np.polynomial.legendre.leggauss(40); tn = (tn + 1) / 2; tw = tw / 2
def weights(x):
    w = np.ones(1)
    for xj in x: w = np.concatenate([w * (1 - xj), w * xj])     # bit j = (index >> j) & 1
    return w
def Rt(Rv, x): return float(weights(x) @ Rv)
def d1(Rv, x, i):
    x1 = np.array(x, float); x0 = x1.copy(); x1[i] = 1; x0[i] = 0
    return Rt(Rv, x1) - Rt(Rv, x0)
def d2(Rv, x, i, j):
    x1 = np.array(x, float); x0 = x1.copy(); x1[j] = 1; x0[j] = 0
    return d1(Rv, x1, i) - d1(Rv, x0, i)
def random_monotone(J, terms):
    idx = np.arange(2 ** J); Rv = np.zeros(2 ** J, bool)
    for _ in range(terms):
        size = rng.integers(1, min(J, 4) + 1)
        mask = sum(1 << int(v) for v in rng.choice(J, size, replace=False))
        Rv |= (idx & mask) == mask
    return Rv.astype(float)
def phi_exact(Rv, q, a):
    J = len(q)
    return np.array([sum(w * ((q[i] + a[i]) * d1(Rv, t * (q + a), i) - q[i] * d1(Rv, t * q, i)) for t, w in zip(tn, tw))
                     for i in range(J)])

# ---------------------------------------------------------------- V2
print("V2  Shapley by all orders against closed forms (random correlated signed 'law differences' on {0,1}^J, J = 4)")
J = 4
states = list(itertools.product((0, 1), repeat=J))
def shapley_orders(val, D):        # val(replaced_set, g) -> circuit value with gates in replaced_set replaced
    phi = np.zeros(J); cnt = 0
    for order in itertools.permutations(range(J)):
        cnt += 1; rep = set()
        for i in order:
            before = sum(D[s] * val(rep, g) for s, g in enumerate(states))
            rep = rep | {i}
            after = sum(D[s] * val(rep, g) for s, g in enumerate(states))
            phi[i] += before - after
    return phi / cnt
errs = [0.0, 0.0, 0.0]
for trial in range(5):
    PX = rng.random(16); PX /= PX.sum(); PY = rng.random(16); PY /= PY.sum(); D = PY - PX
    # OR shape, approximators 0
    ph = shapley_orders(lambda rep, g: float(any(g[j] for j in range(J) if j not in rep)), D)
    cf = np.array([sum(D[s] * (g[i] / sum(g) if sum(g) else 0.0) for s, g in enumerate(states)) for i in range(J)])
    errs[0] = max(errs[0], np.abs(ph - cf).max())
    # AND shape, approximators 1
    ph = shapley_orders(lambda rep, g: float(all(g[j] for j in range(J) if j not in rep)), D)
    cf = np.array([-sum(D[s] * ((1 - g[i]) / (1 + sum(1 - g[j] for j in range(J) if j != i))) for s, g in enumerate(states))
                   for i in range(J)])
    errs[1] = max(errs[1], np.abs(ph - cf).max())
    # general monotone remainder, approximators 0 (OWEN)
    Rv = random_monotone(J, 3)
    def val(rep, g):
        return Rv[sum((g[j] if j not in rep else 0) << j for j in range(J))]
    ph = shapley_orders(val, D)
    cf = np.zeros(J)
    for i in range(J):
        for s, g in enumerate(states):
            if g[i]:
                x = np.array(g, float)
                cf[i] += D[s] * sum(w * d1(Rv, t * x, i) for t, w in zip(tn, tw))
    errs[2] = max(errs[2], np.abs(ph - cf).max())
print(f"    max |orders - closed form|: OR shape {errs[0]:.1e}, AND shape (approximators 1) {errs[1]:.1e}, OWEN (random monotone R) {errs[2]:.1e}")
# AND remainder with approximators 0 (Owen setting): charges are total/J, no negative charge; with approximators 1 they can be negative
q = np.array([0.5, 0.5, 0.7, 0.7]); a = np.array([0.05, 0.05, 0.0, 0.0])
Rand = np.zeros(16); Rand[15] = 1.0
print("    AND of 4 independent gates, q = (.5,.5,.7,.7), a = (.05,.05,0,0): approximators 0:", np.round(phi_exact(Rand, q, a), 5),
      "; approximators 1 (OR of complements):", np.round(-phi_exact((np.arange(16) > 0).astype(float), 1 - q, -a), 5))

# ---------------------------------------------------------------- V3
print("V3  OR of J equal independent gates, first gate of a fixed order: Delta_1 = (q+a)(1-q-a)^(J-1) - q(1-q)^(J-1)")
for Jg, q0, a0 in [(4, 0.25, 0.06), (4, 0.25, 0.02), (4, 0.15, 0.06), (4, 0.40, 0.06)]:
    ex = (q0 + a0) * (1 - q0 - a0) ** (Jg - 1) - q0 * (1 - q0) ** (Jg - 1)
    fo = a0 * (1 - q0) ** (Jg - 2) * (1 - Jg * q0)
    print(f"    J={Jg} q={q0} a={a0}: exact {ex:+.4f}, first order a (1-q)^(J-2) (1 - J q) = {fo:+.4f}")

# ---------------------------------------------------------------- V4
print("V4  PIS identity, F215 (flat OR, one signal leaf a = 0.01, q = 1/2), and S_j = sum_(i != j) q_i Int t |d_ij R~(tq)| dt <= 2")
for Jf in (4, 8, 12):
    Rv = (np.arange(2 ** Jf) > 0).astype(float); q = np.full(Jf, 0.5); a = np.zeros(Jf); a[0] = 0.01
    ph = phi_exact(Rv, q, a); inf0 = d1(Rv, q, 0)
    Ib = np.array([sum(w * d1(Rv, t * q, i) for t, w in zip(tn, tw)) for i in range(Jf)])
    print(f"    J={Jf}: sum|phi|={np.abs(ph).sum():.3e}, ratio to a Inf = {np.abs(ph).sum() / (0.01 * inf0):.1f}, sum q Ibar = {q @ Ib:.4f}")
Jf = 16; qq, aa = 0.5, 0.01
ps = aa * (1 - (1 - qq) ** Jf) / (Jf * qq)
pn = sum(w * (qq * ((1 - t * (qq + aa)) * (1 - t * qq) ** (Jf - 2) - (1 - t * qq) ** (Jf - 1))) for t, w in zip(tn, tw))
print(f"    J=16 (closed form): sum|phi|={ps + (Jf - 1) * abs(pn):.3e}, ratio = {(ps + (Jf - 1) * abs(pn)) / (aa * (1 - qq) ** (Jf - 1)):.1f}")
smax = 0.0
for trial in range(60):
    Jr = 6; Rv = random_monotone(Jr, int(rng.integers(1, 7))); q = rng.random(Jr) * 0.98 + 0.01
    for j in range(Jr):
        Sj = sum(q[i] * sum(w * t * abs(d2(Rv, t * q, i, j)) for t, w in zip(tn, tw)) for i in range(Jr) if i != j)
        smax = max(smax, Sj)
print(f"    60 random monotone R on 6 inputs, random q: max_j S_j = {smax:.4f} (bound 2)")

# ---------------------------------------------------------------- V5
print("V5  tribes (OR of m ANDs of width w, read-once), leaves q; half of the tribes have every leaf at q (1 + delta):")
def tribes_phi(m, w, q, delta, npts=4000):
    ms = m // 2; mn = m - ms; qs = q * (1 + delta)
    x, wt = np.polynomial.legendre.leggauss(60)
    edges = 1 - np.geomspace(1e-9, 1.0, 80)[::-1]; edges[0] = 0.0; edges = np.append(edges, 1.0)   # refine near t = 1
    T = np.concatenate([(lo + hi) / 2 + (hi - lo) / 2 * x for lo, hi in zip(edges[:-1], edges[1:])])
    Wt = np.concatenate([(hi - lo) / 2 * wt for lo, hi in zip(edges[:-1], edges[1:])])
    us, un = (T * qs) ** w, (T * q) ** w
    null = q * (T * q) ** (w - 1) * (1 - un) ** (m - 1)
    phi_s = Wt @ (qs * (T * qs) ** (w - 1) * (1 - us) ** (ms - 1) * (1 - un) ** mn - null)
    phi_n = Wt @ (q * (T * q) ** (w - 1) * (1 - us) ** ms * (1 - un) ** (mn - 1) - null)
    total = (1 - (1 - qs ** w) ** ms * (1 - q ** w) ** mn) - (1 - (1 - q ** w) ** m)
    qinf = m * w * q ** w * (1 - q ** w) ** (m - 1)          # sum_j q_j Inf_j(R; q)
    return phi_s, phi_n, ms * w, mn * w, total, qinf
# cross-check of the closed form against brute force (m = 6, w = 2, J = 12)
m, w, q0, dl = 6, 2, 0.8, 0.01
Jt = m * w; idx = np.arange(2 ** Jt); Rv = np.zeros(2 ** Jt, bool)
for T_ in range(m): Rv |= (((idx >> (2 * T_)) & 1) & ((idx >> (2 * T_ + 1)) & 1)).astype(bool)
q = np.full(Jt, q0); a = np.zeros(Jt); a[:Jt // 2] = dl * q0
pb = phi_exact(Rv.astype(float), q, a)
ps_, pn_, ns, nn, tot, qinf = tribes_phi(m, w, q0, dl)
print(f"    cross-check m=6 w=2 q=0.8 delta=0.01: brute force phi_signal={pb[0]:.6e} phi_null={pb[-1]:.6e}; closed form {ps_:.6e} {pn_:.6e}")
print("    m  w  q | total | sum|phi| | max(a/q) | sum q Inf(q) | ratio sum|phi| / (max(a/q) max(1, sum q Inf)) | predicted w m/(2(m-1))")
for m, w in [(20, 10), (20, 40), (20, 160), (20, 640), (20, 2560), (40, 640)]:
    q0 = (10.0 / m) ** (1.0 / w); dl = 1e-6 / w
    ps_, pn_, ns, nn, tot, qinf = tribes_phi(m, w, q0, dl)
    sab = ns * abs(ps_) + nn * abs(pn_)
    print(f"    {m} {w} {q0:.5f} | {tot:.3e} | {sab:.3e} | {dl:.2e} | {qinf:.3e} | {sab / (dl * max(1.0, qinf)):.2f} | {w * m / (4 * (m - 1)) * 2:.1f}"
          f"   (check sum phi - total = {ns * ps_ + nn * pn_ - tot:.1e})")

# ---------------------------------------------------------------- V6
print("V6  alternating AND/OR trees (bottom AND), all leaves at q* with a = 0.01: total, sum a W / total, sum a sens / total, max W")
def tree_table(d):
    Jl = 2 ** d; idx = np.arange(2 ** Jl)
    vals = [((idx >> j) & 1).astype(bool) for j in range(Jl)]
    lvl = 0
    while len(vals) > 1:
        vals = [(vals[2 * i] & vals[2 * i + 1]) if lvl % 2 == 0 else (vals[2 * i] | vals[2 * i + 1]) for i in range(len(vals) // 2)]
        lvl += 1
    return vals[0].astype(float)
qstar = (math.sqrt(5) - 1) / 2
for d in (2, 4):
    Jl = 2 ** d; Rv = tree_table(d); q = np.full(Jl, qstar); a = np.full(Jl, 0.01)
    tot = Rt(Rv, q + a) - Rt(Rv, q)
    sens = d1(Rv, q, 0)
    Ib = sum(w * d1(Rv, t * q, 0) for t, w in zip(tn[::2], tw[::2] * 2)) if False else sum(w * d1(Rv, t * q, 0) for t, w in zip(tn, tw))
    inter = sum(q[i] * sum(w * t * abs(d2(Rv, t * q, i, 0)) for t, w in zip(tn, tw)) for i in range(1, Jl))
    W = Ib + inter
    ph = phi_exact(Rv, q, a) if d == 2 else None
    print(f"    d={d}: total={tot:.3e}, sum a W/total={Jl * 0.01 * W / tot:.2f}, sum a sens/total={Jl * 0.01 * sens / tot:.2f}, W={W:.3f}"
          + (f", sum|phi|/total={np.abs(ph).sum() / tot:.2f}" if ph is not None else ""))
