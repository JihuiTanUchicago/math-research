#!/usr/bin/env python3
"""Audit run 162: WRITEUP_LOWDEG_PLANTED_CLAUDE.md Sections 10 to 12.
Independent small checks (standard library only, about 10 s).
E1 constants; E2 two-sided comparison Lambda_(1/2) <= Lambda_rho <= Lambda_(1/2)^kappa;
E3 WEIGHT-AVERAGE on all subspaces of F2^4; E4 EXP-MOMENT identity with 'live' = 'ad in S';
E5 hub example for the rank-weight corollary; E6 row block is 0 when ad is outside S;
E7 r3 changes by at most 2 per fixed coordinate (identity P = (x_w + 1) dP/dx_w + P_(w=1));
E8 arithmetic of CODEGREE-INDUCED and TRACE-CUBIC."""
import itertools, math, random
random.seed(162)

def rank_rows(rows):
    rows = list(rows); r = 0
    while rows:
        p = rows.pop()
        if p:
            r += 1; low = p & -p
            rows = [x ^ p if x & low else x for x in rows]
    return r

def rank_mat(M):
    return rank_rows([sum(b << j for j, b in enumerate(row)) for row in M])

# E1 constants
p = math.exp(-2); q = 2 * p
qp = p / (1 - p)
k1 = math.log2(1 / (1 - qp * qp / 2)) / 2
lam2 = 1 - q * q + q * q * 2 ** -0.5
print("E1 q' = %.4f, 1 - q'^2/2 = %.5f, kappa1 = %.5f (text 0.00889)" % (qp, 1 - qp * qp / 2, k1))
print("   lambda2 = %.5f, t = ln 2/ln(1/lambda2) = %.2f; q^3/4 = %.5f; log2(2(1-p)) = %.4f" %
      (lam2, math.log(2) / math.log(1 / lam2), q ** 3 / 4, math.log2(2 * (1 - p))))

# E2 comparison of direction functionals, exact
worst_lo = worst_hi = -1e9
for trial in range(30):
    nD = random.randint(2, 6); nT = random.randint(2, 5)
    dens = random.choice([0.2, 0.5, 0.8])
    # slices C_g: nT x nT alternating matrices
    C = []
    for g in range(nD):
        M = [[0] * nT for _ in range(nT)]
        for i in range(nT):
            for j in range(i + 1, nT):
                if random.random() < dens:
                    M[i][j] = M[j][i] = 1
        C.append(M)
    for rho in (0.05, p, 0.3, 0.45):
        lam = 1 - 2 * rho
        # Lambda_rho by the rank definition
        L_rank = 0.0
        for u in itertools.product((0, 1), repeat=nD):
            M = [[sum(u[g] * C[g][i][j] for g in range(nD)) % 2 for j in range(nT)] for i in range(nT)]
            w = sum(u)
            L_rank += rho ** w * (1 - rho) ** (nD - w) * 2.0 ** (-rank_mat(M))
        # Lambda_rho by the weight formula, and Lambda_(1/2)
        L_w = 0.0; L_half = 0.0
        for x in itertools.product((0, 1), repeat=nT):
            for y in itertools.product((0, 1), repeat=nT):
                wt = sum(sum(x[i] * C[g][i][j] * y[j] for i in range(nT) for j in range(nT)) % 2 for g in range(nD))
                L_w += lam ** wt; L_half += (wt == 0)
        L_w /= 4 ** nT; L_half /= 4 ** nT
        assert abs(L_w - L_rank) < 1e-12
        kappa = math.log2(1 / (1 - rho))
        worst_lo = max(worst_lo, L_half - L_w); worst_hi = max(worst_hi, L_w - L_half ** kappa)
print("E2 identity rank form = weight form: OK on 120 cases; max(Lambda_1/2 - Lambda_rho) = %.2e, max(Lambda_rho - Lambda_1/2^kappa) = %.2e (both must be <= 0)" % (worst_lo, worst_hi))

# E3 WEIGHT-AVERAGE: all subspaces of F2^4
def span(gens):
    V = {0}
    for g in gens:
        V |= {v ^ g for v in V}
    return frozenset(V)
subs = set()
for t in range(0, 5):
    for gens in itertools.combinations(range(1, 16), t):
        subs.add(span(gens))
worst = 0
for V in subs:
    t = int(math.log2(len(V)))
    for lam in (0.0, 0.3, 0.7, 0.98, 1.0):
        lhs = sum(lam ** bin(v).count("1") for v in V) / len(V)
        worst = max(worst, lhs / ((1 + lam) / 2) ** t)
print("E3 WEIGHT-AVERAGE on all %d subspaces of F2^4: largest ratio %.6f (must be <= 1)" % (len(subs), worst))

# E4 EXP-MOMENT for the CYCLE-FLAT matrix, m = 2, exact over the A x D bits of U and all (x, y)
def cycle_flat_instance(m, pp, qq):
    A = range(m)
    GL = [[int(random.random() < pp) for b in A] for a in A]
    GR = [[int(random.random() < pp) for d in A] for c in A]
    S = {key: {(i, j): int(random.random() < qq) for i in A for j in A} for key in ("AC", "BD", "AD", "BC")}
    V = {key: {(i, j): S[key][(i, j)] * random.randint(0, 1) for i in A for j in A} for key in ("AD", "BC")}
    UBC = {(i, j): S["BC"][(i, j)] * random.randint(0, 1) for i in A for j in A}
    return GL, GR, S, V, UBC

def build_F(m, GL, GR, S, V, UBC, UAD):
    rows = [(a, c) for a in range(m) for c in range(m)]
    cols = [(b, d) for b in range(m) for d in range(m)]
    F = [[S["AC"][(a, c)] * S["BD"][(b, d)] * GL[a][b] * GR[c][d] *
          ((UAD[(a, d)] * V["BC"][(b, c)] + V["AD"][(a, d)] * UBC[(b, c)]) % 2)
          for (b, d) in cols] for (a, c) in rows]
    return F, rows, cols

bad_eq = 0; n_inst = 0; dead_viol = 0
m = 2
for trial in range(12):
    GL, GR, S, V, UBC = cycle_flat_instance(m, 0.7, 0.8)
    SAD = [e for e in S["AD"] if S["AD"][e]]
    zero = {e: 0 for e in S["AD"]}
    F0, rows, cols = build_F(m, GL, GR, S, V, UBC, zero)
    W = {}
    for e in SAD:
        one = dict(zero); one[e] = 1
        F1, _, _ = build_F(m, GL, GR, S, V, UBC, one)
        W[e] = [[F1[i][j] ^ F0[i][j] for j in range(len(cols))] for i in range(len(rows))]
    lhs = 0.0
    for bits in itertools.product((0, 1), repeat=len(SAD)):
        U = dict(zero)
        for e, b in zip(SAD, bits):
            U[e] = b
        F, _, _ = build_F(m, GL, GR, S, V, UBC, U)
        lhs += 2.0 ** (-rank_mat(F))
    lhs /= 2 ** len(SAD)
    nr = len(rows)
    rhs_all = 0.0      # indicator over all ad in S
    rhs_r608 = None
    for x in itertools.product((0, 1), repeat=nr):
        for y in itertools.product((0, 1), repeat=nr):
            def form(M):
                return sum(x[i] * M[i][j] * y[j] for i in range(nr) for j in range(nr)) % 2
            if all(form(W[e]) == 0 for e in SAD):
                rhs_all += (-1) ** form(F0)
    rhs_all /= 4 ** nr
    n_inst += 1
    if abs(lhs - rhs_all) > 1e-12:
        bad_eq += 1
    # E6: for ad outside S the block (a, d) of F is 0 for every U (U, V vanish there)
    for (a, d) in S["AD"]:
        if not S["AD"][(a, d)]:
            for i, (a1, c) in enumerate(rows):
                for j, (b, d1) in enumerate(cols):
                    if a1 == a and d1 == d and F0[i][j]:
                        dead_viol += 1
print("E4 EXP-MOMENT with the indicator over all ad in S: equality in %d of %d instances (m = 2, all u, all x, y)" % (n_inst - bad_eq, n_inst))
print("E6 blocks (a, d) with ad outside S: nonzero entries found: %d (must be 0)" % dead_viol)

# E5 hub example: pivots a_1..a_mm and hub h, monomials x_(a_i) x_h y_i. When h is in S no pivot survives.
for mm in (10, 100, 1000):
    gamma = 1.0
    lam = (1 + (1 - q * q / 2) ** gamma) / 2
    # exact E lam^{|A2(S)|}: with prob q hub in S -> A2 empty (value 1); else Bin(mm, q)
    val = q + (1 - q) * (1 - q * (1 - lam)) ** mm
    EA2 = (1 - q) * q * mm
    print("E5 hub example m = %4d: E lambda^|A2| = %.4f >= q = %.4f, while exp(-gamma q^2 E|A2|/4) = %.3e" %
          (mm, val, q, math.exp(-gamma * q * q * EA2 / 4)))

# E7 identity P = (x_w + 1) dP/dx_w + P_(w = 1) on random cubics (polynomials as sets of frozensets)
def add(Pa, Pb):
    return Pa ^ Pb
def mul_var(Pa, w):
    out = set()
    for mono in Pa:
        out ^= {mono | {w}}
    return out
ok = 0
for trial in range(200):
    n = 7
    monos = [frozenset(c) for d in range(0, 4) for c in itertools.combinations(range(n), d)]
    P = {mm_ for mm_ in monos if random.random() < 0.3}
    w = random.randrange(n)
    dP = set()
    for mono in P:
        if w in mono:
            dP ^= {mono - {w}}
    P1 = set()
    for mono in P:
        P1 ^= {mono - {w}}
    rhs = add(add(mul_var(dP, w), dP), P1)
    ok += (rhs == P)
print("E7 P = (x_w + 1) dP/dx_w + P_(w=1): %d of 200 random polynomials of degree <= 3" % ok)

# E8 arithmetic
for (mm, D2) in ((100, 1), (10 ** 4, 7), (10 ** 6, 50)):
    rho = 1 / (3 * math.sqrt(mm * D2))
    X2 = 3 * mm * (D2 - 1); X3 = 1.5 * mm * mm * D2
    lower = rho * mm - rho ** 2 * X2 - rho ** 3 * X3
    claim = (5 / 18) * math.sqrt(mm / D2) - 1 / 3
    assert lower >= claim - 1e-9
print("E8 CODEGREE-INDUCED: rho m - rho^2 X2 - rho^3 X3 >= (5/18) sqrt(m/D2) - 1/3 at the extreme X2, X3: OK")
r = 40; L = r * math.ceil(r / q); N = 3 * L
print("   TRACE-CUBIC: r = 40, L = r ceil(r/q) = %d, N = %d, (qN/3)^(1/2) = %.1f; last term 3 (2^r - 1)(1-q)^(L/r) = %.2e vs 3 (2/e)^r = %.2e" %
      (L, N, math.sqrt(q * N / 3), 3 * (2 ** r - 1) * (1 - q) ** (L // r), 3 * (2 / math.e) ** r))
c = 0.1
print("   CODE-CUBIC: rate bound c log2(1/(1-q))/4 at c = 0.1: %.5f (null term needs /2: %.5f); bound is void above c log2(1/(1-q)) = %.5f" %
      (c * math.log2(1 / (1 - q)) / 4, c * math.log2(1 / (1 - q)) / 2, c * math.log2(1 / (1 - q))))
