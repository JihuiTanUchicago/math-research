#!/usr/bin/env python3
"""Audit run 134: independent exact checks for proofs/C1458_PROOF_CLAUDE.md (R679, R680) and
Sections 505, 506 of MILESTONE_B_FILTERS_CLAUDE.md (R681 identity, R682 (i), (ii)).
Standard library only.  python3 audits/scripts/audit_c1458_r679_r682.py   (about 1 minute)

Reusable: bias(T, X, Y, Z) exact Fraction for a trilinear form T[a][b][c] on coordinate lists;
symT(monos, N) symmetric trilinear form of a cubic; pbias(poly, N, p, ones) p-biased bias with
a set of coordinates fixed to 1."""
import random, itertools, math
from fractions import Fraction as F
random.seed(134)

def rank(rows):
    rows = [r for r in rows if r]; rk = 0
    while rows:
        p = rows.pop(); rk += 1; lb = p & -p
        rows = [r ^ p if r & lb else r for r in rows]; rows = [r for r in rows if r]
    return rk

def bias(T, X, Y, Z):
    """E_x 2^(-rank M_x[Z, Y]), x in F2^X; exact."""
    tot = F(0)
    for xm in range(1 << len(X)):
        xs = [X[i] for i in range(len(X)) if xm >> i & 1]
        rows = []
        for c in Z:
            r = 0
            for j, b in enumerate(Y):
                v = 0
                for a in xs: v ^= T[a][b][c]
                r |= v << j
            rows.append(r)
        tot += F(1, 1 << rank(rows))
    return tot / (1 << len(X))

def bias_direct(T, X, Y, Z):
    s = 0
    for xm in range(1 << len(X)):
        for ym in range(1 << len(Y)):
            for zm in range(1 << len(Z)):
                v = 0
                for i, a in enumerate(X):
                    if xm >> i & 1:
                        for j, b in enumerate(Y):
                            if ym >> j & 1:
                                for l, c in enumerate(Z):
                                    if zm >> l & 1: v ^= T[a][b][c]
                s += 1 - 2 * v
    return F(s, 1 << (len(X) + len(Y) + len(Z)))

def randT(N, d): return [[[1 if random.random() < d else 0 for _ in range(N)] for _ in range(N)] for _ in range(N)]
def diagT(N): return [[[1 if a == b == c else 0 for c in range(N)] for b in range(N)] for a in range(N)]
def subsets(N): return [[i for i in range(N) if m >> i & 1] for m in range(1 << N)]
def w(S, N, q): return q ** len(S) * (1 - q) ** (N - len(S))
EPS = 1e-12
fails = 0
def check(name, ok, n):
    global fails
    print("%-58s cases %6d  failures %d" % (name, n, n - ok)); fails += n - ok

# T0: the two expressions of the bias agree
ok = n = 0
for _ in range(20):
    N = 3; T = randT(N, random.choice([.2, .5, .8]))
    X, Y, Z = [random.choice(subsets(N)) for _ in range(3)]
    n += 1; ok += bias(T, X, Y, Z) == bias_direct(T, X, Y, Z)
check("T0 bias = E(-1)^T = E_x 2^(-rank M_x[Z,Y])", ok, n)

forms = []
for N in (3, 4):
    for d in (.1, .3, .5, .8, 1.0):
        for _ in range(6 if N == 3 else 4): forms.append((N, randT(N, d)))
    forms.append((N, diagT(N)))
    # adversarial: rank-one, single slice, matrix-multiplication-like
    forms.append((N, [[[1 if a == 0 else 0 for c in range(N)] for b in range(N)] for a in range(N)]))
    forms.append((N, [[[1 if b == c else 0 for c in range(N)] for b in range(N)] for a in range(N)]))
    forms.append((N, [[[1 if (a + b + c) % N == 0 else 0 for c in range(N)] for b in range(N)] for a in range(N)]))

# T1: ONE-MODE LEMMA in each of the three modes, also with the two other modes already restricted
ok = n = 0
for N, T in forms:
    full = list(range(N))
    for q1 in (.05, 1/3., .7, 1.0):
        a = math.log2(1 / (1 - q1 / 2))
        for mode in range(3):
            o1, o2 = random.choice(subsets(N)), random.choice(subsets(N))
            for A, B in ((full, full), (o1, o2)):
                dom = [A, B]; dom.insert(mode, full)
                lhs = 0.0
                for W in subsets(N):
                    d2 = list(dom); d2[mode] = W
                    lhs += w(W, N, q1) * float(bias(T, *d2))
                n += 1; ok += lhs <= float(bias(T, *dom)) ** a + EPS
check("T1 one-mode lemma, 3 modes, other modes full/restricted", ok, n)

# T2: MONOTONICITY and factor 2 for one coordinate in one mode
ok = n = 0
for N, T in forms:
    for _ in range(12):
        dom = [random.choice(subsets(N)) for _ in range(3)]
        mode = random.randrange(3)
        if not dom[mode]: continue
        i = random.choice(dom[mode]); d2 = list(dom); d2[mode] = [j for j in dom[mode] if j != i]
        b0, b1 = bias(T, *dom), bias(T, *d2)
        n += 1; ok += (b0 <= b1 <= 2 * b0)
check("T2 bias <= bias after removal <= 2 bias", ok, n)

# T3: Theorem, exact E_S over all S; and step (i) with independent X1, Y1, Z1 (N = 3 only for (i))
ok = n = ok2 = n2 = 0; worst = 0.0
cache = {}
for N, T in forms + [(5, randT(5, .5)), (5, diagT(5)), (5, randT(5, .15))]:
    full = list(range(N)); b = float(bias(T, full, full, full))
    bs = {tuple(S): float(bias(T, S, S, S)) for S in subsets(N)}
    for q in (.1, .5, 1.0):
        al = math.log2(1 / (1 - q / 6))
        lhs = sum(w(S, N, q) * bs[tuple(S)] for S in subsets(N))
        n += 1; ok += lhs <= b ** (al ** 3) + EPS
        if b < 1: worst = max(worst, 0 if lhs >= 1 else math.log(lhs) / math.log(b) / al ** 3)
        if N == 3:
            l2 = 0.0
            for X1 in subsets(N):
                for Y1 in subsets(N):
                    for Z1 in subsets(N):
                        l2 += w(X1, N, q/3) * w(Y1, N, q/3) * w(Z1, N, q/3) * float(bias(T, X1, Y1, Z1))
            n2 += 1; ok2 += (lhs <= l2 + EPS and l2 <= b ** (al ** 3) + EPS)
check("T3 theorem E_S bias_S <= bias^(alpha^3)", ok, n)
check("T3b E_S bias_S <= E bias(X1,Y1,Z1) <= bias^(a^3), N = 3", ok2, n2)
# coupling constants
ok = n = 0
for i in range(1, 1001):
    q = i / 1000.; p0 = 1 - (1 - q / 3) ** 3
    n += 1; ok += (p0 <= q + 1e-15 and abs(p0 + (1 - p0) * (q - p0) / (1 - p0) - q) < 1e-12 if p0 < 1 else True)
    ok -= 0 if math.log2(1 / (1 - q / 6)) >= q / (6 * math.log(2)) else 1
check("T3c coupling: p0 <= q, marginal q, alpha >= q/(6 ln 2)", ok, n)

# cubics
def symT(monos, N):
    T = [[[0] * N for _ in range(N)] for _ in range(N)]
    for m in monos:
        if len(m) == 3:
            for a, b, c in itertools.permutations(m): T[a][b][c] = 1
    return T
def randcubic(N, d3, d2):
    ms = [m for m in itertools.combinations(range(N), 3) if random.random() < d3]
    ms += [m for m in itertools.combinations(range(N), 2) if random.random() < d2]
    ms += [(i,) for i in range(N) if random.random() < .3]
    return ms
def pbias(monos, N, p, ones=()):
    tot = 0.0
    free = [i for i in range(N) if i not in ones]; om = sum(1 << i for i in ones)
    for fm in range(1 << len(free)):
        x = om; k = 0
        for j, i in enumerate(free):
            if fm >> j & 1: x |= 1 << i; k += 1
        v = 0
        for m in monos:
            if all(x >> i & 1 for i in m): v ^= 1
        tot += (1 - 2 * v) * p ** k * (1 - p) ** (len(free) - k)
    return tot

# T4: null and planted chains; rho_3 form
ok = n = okp = np_ = okr = nr = 0
for N in (4, 5):
    for _ in range(10 if N == 4 else 5):
        P = randcubic(N, random.choice([.3, .6, 1.0]), .4); T = symT(P, N); full = list(range(N))
        bT = float(bias(T, full, full, full)); bs = {tuple(S): float(bias(T, S, S, S)) for S in subsets(N)}
        for p in (.1, .3, .5):
            q = 2 * p; al = math.log2(1 / (1 - q / 6))
            mid = sum(w(S, N, q) * bs[tuple(S)] for S in subsets(N))
            n += 1; ok += (pbias(P, N, p) ** 4 <= mid + EPS and mid <= bT ** (al ** 3) + EPS)
            # rho_3 = E_(S,h) 2^(-rank M_h[S,S]/2); rho_3^2 <= E_S bias_S <= bias^(alpha^3)
            rho = 0.0
            for S in subsets(N):
                e = 0.0
                for hm in range(1 << len(S)):
                    hs = [S[i] for i in range(len(S)) if hm >> i & 1]
                    rows = []
                    for c in S:
                        r = 0
                        for j, b in enumerate(S):
                            v = 0
                            for a in hs: v ^= T[a][b][c]
                            r |= v << j
                        rows.append(r)
                    e += 2 ** (-rank(rows) / 2.)
                rho += w(S, N, q) * e / (1 << len(S))
            nr += 1; okr += (pbias(P, N, p) ** 2 <= rho + EPS and rho * rho <= mid + EPS)
            for E in ([0], [1, 3], [0, 1, 2]):
                U = [i for i in full if i not in E]
                midp = sum(w(S, N, q) * bs[tuple(i for i in S if i not in E)] for S in subsets(N))
                bU = float(bias(T, U, U, U))
                np_ += 1
                okp += (pbias(P, N, p, E) ** 4 <= midp + EPS and midp <= bU ** (al ** 3) + EPS
                        and bU <= 2 ** (3 * len(E)) * bT + EPS)
check("T4 null: |bias_p P|^4 <= E_S bias_S <= bias(T)^(alpha^3)", ok, n)
check("T4b |bias_p P|^2 <= rho_3, rho_3^2 <= E_S bias_S", okr, nr)
check("T4c planted (coordinates E set to 1), loss 3|E|", okp, np_)

# T5: U3^8 = bias(T) for cubics (R681 identity), N = 4
ok = n = 0
for _ in range(6):
    N = 4; P = randcubic(N, .6, .5); T = symT(P, N); full = list(range(N))
    val = [0] * (1 << N)
    for x in range(1 << N):
        v = 0
        for m in P:
            if all(x >> i & 1 for i in m): v ^= 1
        val[x] = v
    s = 0
    for x in range(16):
        for h1 in range(16):
            for h2 in range(16):
                for h3 in range(16):
                    v = 0
                    for e in range(8):
                        y = x ^ (h1 if e & 1 else 0) ^ (h2 if e & 2 else 0) ^ (h3 if e & 4 else 0)
                        v ^= val[y]
                    s += 1 - 2 * v
    n += 1; ok += F(s, 16 ** 4) == bias(T, full, full, full)
check("T5 U3^8 = bias(T) = 2^(-arank T), cubics N = 4", ok, n)

# T6: R682 on the edges of K_4 (N = 6): (i) reduction, (ii) one-mode removal with vertex-product K1
edges = list(itertools.combinations(range(4), 2)); N = 6; full = list(range(N))
def EK(K): return [i for i, (u, v) in enumerate(edges) if u in K and v in K]
ok = n = ok2 = n2 = 0
for _ in range(8):
    T = randT(N, random.choice([.15, .4, .7])); bT = float(bias(T, full, full, full))
    bsub = {}
    def b3(U):
        U = tuple(U)
        if U not in bsub: bsub[U] = float(bias(T, list(U), list(U), list(U)))
        return bsub[U]
    for k in (2, 3):
        Ks = list(itertools.combinations(range(4), k))
        for q in (.4, 1.0):
            al = math.log2(1 / (1 - q / 6)); lhs = 0.0; rhs = 0.0
            for K in Ks:
                E = EK(K); U = [i for i in full if i not in E]; rhs += b3(U) / len(Ks)
                # S - E(K) is q-random on U
                lhs += sum(w(S, len(U), q) * b3([U[i] for i in S]) for S in subsets(len(U))) / len(Ks)
            n += 1; ok += lhs <= rhs ** (al ** 3) + EPS
    for rho in (.1, .3, .5, .8):
        lhs = 0.0
        for Km in range(16):
            K = [v for v in range(4) if Km >> v & 1]; E = EK(K); U = [i for i in full if i not in E]
            lhs += rho ** len(K) * (1 - rho) ** (4 - len(K)) * float(bias(T, full, full, U))
        n2 += 1; ok2 += (lhs <= bT ** .5 + 2 * rho * rho + EPS)
check("T6 R682 (i): E_(K,S) <= (E_K bias(T; U_K^3))^(alpha^3)", ok, n)
check("T6b R682 (ii): E_K1 bias(N,N,U_K1) <= bias^(1/2) + 2 rho^2", ok2, n2)
print("total failures:", fails)
