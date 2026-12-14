#!/usr/bin/env python3
"""Second AI audit, run 217: write-up Sections 17 and 18 (WRITEUP_LOWDEG_PLANTED_CLAUDE.md).
New code, standard library only. Trilinear forms over F2 on a common coordinate set [N]:
T(x,y,z) = sum t[i][j][g] x_i y_j z_g; restriction to S keeps indices in S in all three modes.
B(S) = E(-1)^T over x,y,z in F2^S;  a(S) = -log2 B(S).
"""
import itertools, math, random
from fractions import Fraction
random.seed(217)

def rank_rows(rows):
    rows = list(rows); r = 0
    while rows:
        p = rows.pop()
        if p:
            r += 1; lb = p & -p
            rows = [x ^ p if x & lb else x for x in rows]
    return r

def par(x): return bin(x).count("1") & 1

def bias_direct(t, S):
    """B(S) by direct enumeration of x, y, z in F2^S (Fraction)."""
    S = list(S); n = len(S); tot = 0
    for x in range(1 << n):
        for y in range(1 << n):
            # linear form in z: coefficient of z_g
            ok = True
            for g in range(n):
                c = 0
                for i in range(n):
                    if x >> i & 1:
                        for j in range(n):
                            if y >> j & 1: c ^= t[S[i]][S[j]][S[g]]
                if c: ok = False; break
            tot += ok
    return Fraction(tot, 4 ** n)

def bias_pencil(t, S):
    """E_z 2^(-rank (sum_g z_g M_g)[S,S])."""
    S = list(S); n = len(S); tot = Fraction(0)
    for z in range(1 << n):
        rows = []
        for i in range(n):
            r = 0
            for j in range(n):
                c = 0
                for g in range(n):
                    if z >> g & 1: c ^= t[S[i]][S[j]][S[g]]
                r |= c << j
            rows.append(r)
        tot += Fraction(1, 2 ** rank_rows(rows))
    return tot / 2 ** n

def rand_form(N, dens):
    return [[[int(random.random() < dens) for _ in range(N)] for _ in range(N)] for _ in range(N)]

def subsets(N):
    for m in range(1 << N):
        yield tuple(i for i in range(N) if m >> i & 1)

# ---------------- T1: pencil formula (17.3, R661) -------------------------------------------------
def T1():
    cases = fail = 0
    for N, reps in ((3, 60), (4, 12)):
        for _ in range(reps):
            t = rand_form(N, random.choice([0.15, 0.3, 0.5]))
            for S in subsets(N):
                cases += 1
                if bias_direct(t, S) != bias_pencil(t, S): fail += 1
    print("T1 pencil formula, all S: cases", cases, "fail", fail)

# ---------------- T2: single slices (17.3, R656 (ii), R659) ---------------------------------------
def f(r): return -math.log2(0.5 + 2.0 ** (-r - 1))

def sub_rank(M, n, S):
    return rank_rows([sum(((M[i] >> j) & 1) << b for b, j in enumerate(S)) for i in S])

def T2():
    # (a) closed form B(S) = 1/2 + 2^(-rank M[S,S]-1), c outside the support: exhaustive 2x2 M, sample 3x3
    cases = fail = 0
    for n in (2, 3):
        allM = list(itertools.product(range(1 << n), repeat=n))
        for M in (allM if n == 2 else random.sample(allM, 40)):
            N = n + 1; c = n
            t = [[[0] * N for _ in range(N)] for _ in range(N)]
            for i in range(n):
                for j in range(n):
                    t[i][j][c] = M[i] >> j & 1
            for S in subsets(N):
                cases += 1
                r = sub_rank(M, n, [v for v in S if v < n])
                want = Fraction(1, 2) + Fraction(1, 2 ** (r + 1)) if c in S else Fraction(1)
                if bias_direct(t, S) != want: fail += 1
    print("T2a single-slice closed form: cases", cases, "fail", fail)
    # (b) coloop facts and C1478 for ALL n x n matrices, n = 3 (512) and n = 4 (65536), c outside and inside.
    for n in (3, 4):
        worst = 0.0; viol = 0; cnt = 0; badd = 0; badcount = 0
        for M in itertools.product(range(1 << n), repeat=n):
            full = list(range(n)); r = rank_rows(M)
            if r == 0: continue
            cnt += 1
            rv = [sub_rank(M, n, [u for u in full if u != v]) for v in full]
            d = [r - x for x in rv]
            if max(d) > 2 or min(d) < 0: badd += 1
            a2 = sum(1 for x in d if x == 2); b1 = sum(1 for x in d if x == 1)
            if a2 > r or a2 + b1 > 2 * r - a2: badcount += 1
            # c outside: loss = f(r) (delete c) + sum_v (f(r) - f(r_v))
            loss = f(r) + sum(f(r) - f(x) for x in rv)
            ratio = loss / f(r); worst = max(worst, ratio)
            if ratio > 3 + 1e-12: viol += 1
            # c inside, c = v0: deleting v0 kills the form
            for c in full:
                loss = f(r) + sum(f(r) - f(rv[v]) for v in full if v != c)
                if loss / f(r) > 3 + 1e-12: viol += 1
        print("T2b n = %d: nonzero M %d, d_v outside [0,2]: %d, coloop counts violated: %d, C1478 violations: %d, max ratio %.6f"
              % (n, cnt, badd, badcount, viol, worst))
    # (c) endpoint inequalities for r = 1..400
    bad = 0; eq = []
    for r in range(1, 401):
        g1 = f(r) - f(max(r - 1, 0)); g2 = f(r) - f(max(r - 2, 0))
        if r * g1 > f(r) + 1e-13 or r * g2 > 2 * f(r) + 1e-13: bad += 1
        if abs(r * g1 - f(r)) < 1e-13: eq.append(("g1", r))
        if abs(r * g2 - 2 * f(r)) < 1e-13: eq.append(("g2", r))
    print("T2c endpoint inequalities r = 1..400: violations", bad, "equality at", eq)

# ---------------- T3: (I2), W-form, supermultiplicativity (17.3, R662, R663, R665) ----------------
def pi_table(Ms, n):
    """pi(A) = P_{x,y}(x^T M_g y = 0 for g in A) for all A subset [k], exact."""
    k = len(Ms); cnt = [0] * (1 << k)
    for x in range(1 << n):
        rows = [0] * k
        for g in range(k):
            v = 0
            for i in range(n):
                if x >> i & 1: v ^= Ms[g][i]
            rows[g] = v
        for y in range(1 << n):
            w = 0
            for g in range(k):
                w |= par(rows[g] & y) << g
            cnt[w] += 1
    pi = []
    for A in range(1 << k):
        pi.append(Fraction(sum(c for w, c in enumerate(cnt) if w & A == 0), 4 ** n))
    return pi

def T3():
    for k, n, reps in ((2, 2, None), (2, 3, 400), (3, 3, 400), (4, 3, 200), (3, 4, 100)):
        if reps is None:
            fams = list(itertools.product(itertools.product(range(1 << n), repeat=n), repeat=k))
        else:
            fams = [tuple(tuple(random.getrandbits(n) & random.getrandbits(n) if random.random() < .5 else random.getrandbits(n)
                                for _ in range(n)) for _ in range(k)) for _ in range(reps)]
        i2 = sm = lsm = idf = 0; mx = Fraction(0); full = (1 << k) - 1
        for Ms in fams:
            pi = pi_table(Ms, n)
            lhs = Fraction(1)
            for g in range(k): lhs *= pi[full ^ (1 << g)]
            rhs = pi[full] ** (k - 1)
            if lhs > rhs: i2 += 1
            mx = max(mx, lhs / rhs)
            # identity of R663 (i): p(z) = 2^(-rank M_z)/sum; p(0) = 1/(2^k pi(full)); P_p(z_g = 0) = pi(full-g)/(2 pi(full))
            wts = {}
            for z in range(1 << k):
                rows = [0] * n
                for g in range(k):
                    if z >> g & 1: rows = [a ^ b for a, b in zip(rows, Ms[g])]
                wts[z] = Fraction(1, 2 ** rank_rows(rows))
            tot = sum(wts.values())
            if wts[0] / tot != 1 / (2 ** k * pi[full]): idf += 1
            for g in range(k):
                if sum(w for z, w in wts.items() if not z >> g & 1) / tot != pi[full ^ (1 << g)] / (2 * pi[full]): idf += 1
            for A in range(1 << k):
                for B in range(1 << k):
                    if A & B == 0:
                        if pi[A | B] < pi[A] * pi[B]: sm += 1
                    elif pi[A | B] * pi[A & B] < pi[A] * pi[B]: lsm += 1
        print("T3 k = %d, n = %d, families %d: (I2) violations %d (max ratio %s), identity failures %d, disjoint supermult. violations %d, overlapping log-supermod. violations %d"
              % (k, n, len(fams), i2, float(mx), idf, sm, lsm))

# ---------------- T4: 18.2 recursion against the closed bound --------------------------------------
def H(t): return 0.0 if t <= 0 or t >= 1 else -t * math.log2(t) - (1 - t) * math.log2(1 - t)

def log2H(u):
    """log2 H(2^u), stable for very negative u."""
    if u > -40: return math.log2(H(2.0 ** u))
    return u + math.log2(math.log2(math.e) - u)

def T4():
    """All quantities in log2 (the recursion leaves the double range at s = 11)."""
    worst = 0.0; rows = []
    for s in range(6, 25):
        d = s - 4; d0 = s * (s - 1) // 2 - 2
        for q in (1.0, 0.5, 0.1, 0.01):
            a_s = g = 0.5
            lx = math.log2(min(q * a_s / 6, g / 8))             # log2 x_(d-1)
            for j in range(d - 2, 0, -1):                        # x_j from x_(j+1)
                ltarget = lx - 1 - (2 * j + 3) * math.log2(d0)
                lo, hi = -1e7, math.log2(g / 2)                  # u = log2(3 c_j), 3 c_j <= g/2
                if log2H(hi) <= ltarget: lo = hi
                else:
                    for _ in range(200):
                        mid = (lo + hi) / 2
                        if log2H(mid) <= ltarget: lo = mid
                        else: hi = mid
                lx = min(math.log2(q) + lo - math.log2(3) - 1, math.log2(g / 8))
            bound = 4 * (s - 5) ** 2 * math.log2(d0) + 2 * (s - 5) * math.log2(1 / q) + 8 * (s - 5) * math.log2(s) + 4
            ratio = -lx / bound; worst = max(worst, ratio)
            if q == 1.0 and s in (6, 7, 8, 10, 12, 14, 16, 20, 24):
                rows.append((s, round(-lx, 1), round(bound, 1), round(-lx / (s * s * math.log2(s)), 3)))
    print("T4 recursion vs bound, s = 6..24, q in {1, 1/2, 1/10, 1/100}: max ratio log2(1/x_1)/bound = %.4f" % worst)
    print("   (s, log2(1/x_1), bound, log2(1/x_1)/(s^2 log2 s)) at q = 1:", rows)

# ---------------- T5: slice rank facts of 18.3 ------------------------------------------------------
def subspaces(n):
    """All subspaces of F2^n as sorted tuples of a reduced basis; returns list of (basis, codim)."""
    seen = {}
    vecs = range(1, 1 << n)
    for k in range(n + 1):
        for B in itertools.combinations(vecs, k):
            if rank_rows(B) < k: continue
            span = {0}
            for b in B: span |= {v ^ b for v in span}
            key = frozenset(span)
            if key not in seen: seen[key] = (B, n - k)
    return list(seen.values())

def srk(t, S, SUB):
    """exact slice rank of T restricted to S: min over X, Y of codim X + codim Y + rank{T(x,y,.)}."""
    S = list(S); n = len(S)
    if n == 0: return 0
    best = n
    for X, cx in SUB[n]:
        if cx >= best: continue
        # for each basis x of X: matrix rows_j = functional of z (bitmask over g)
        fx = []
        for x in X:
            fx.append([sum((sum(t[S[i]][S[j]][S[g]] for i in range(n) if x >> i & 1) & 1) << g for g in range(n)) for j in range(n)])
        for Y, cy in SUB[n]:
            if cx + cy >= best: continue
            fun = []
            for m in fx:
                for y in Y:
                    v = 0
                    for j in range(n):
                        if y >> j & 1: v ^= m[j]
                    fun.append(v)
            best = min(best, cx + cy + rank_rows(fun))
    return best

def chat(t, N, q, SUB):
    e = Fraction(0)
    for S in subsets(N):
        e += Fraction(q) ** len(S) * (1 - Fraction(q)) ** (N - len(S)) * Fraction(1, 2 ** srk(t, S, SUB))
    return -math.log2(e) / (float(q) ** 3 * srk(t, range(N), SUB))

def nw(t, N):
    mons = [frozenset((i, j, g)) for i in range(N) for j in range(N) for g in range(N) if t[i][j][g]]
    mons = list(set(mons)); best = 0
    def rec(idx, used, k):
        nonlocal best
        best = max(best, k)
        for a in range(idx, len(mons)):
            if not (mons[a] & used): rec(a + 1, used | mons[a], k + 1)
    rec(0, frozenset(), 0)
    return best

def T5():
    SUB = {n: subspaces(n) for n in range(1, 5)}
    print("T5 subspace counts of F2^n, n = 1..4:", [len(SUB[n]) for n in range(1, 5)], "(expected 2, 5, 16, 67)")
    # known values
    diag = lambda N: [[[int(i == j == g) for g in range(N)] for j in range(N)] for i in range(N)]
    ones = lambda N: [[[1] * N for _ in range(N)] for _ in range(N)]
    print("   srk(diagonal, N = 3, 4) =", srk(diag(3), range(3), SUB), srk(diag(4), range(4), SUB),
          "; srk(all-ones, N = 4) =", srk(ones(4), range(4), SUB), ", nw(all-ones, N = 5) =", nw(ones(5), 5))
    cyc = [[[0] * 3 for _ in range(3)] for _ in range(3)]
    for (i, j, g) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)): cyc[i][j][g] = 1
    print("   cyclic form x0 y1 z2 + x1 y2 z0 + x2 y0 z1: srk =", srk(cyc, range(3), SUB),
          ", srk of proper restrictions:", sorted(set(srk(cyc, S, SUB) for S in subsets(3) if len(S) < 3)),
          ", chat(1/2) = %.4f, chat(1/3) = %.4f" % (chat(cyc, 3, Fraction(1, 2), SUB), chat(cyc, 3, Fraction(1, 3), SUB)))
    # deletion lemma, ark <= srk, greedy lemma; chat minimum over a random sample at N = 3 and N = 4
    for N, reps in ((3, 300), (4, 30)):
        dl = ar = gw = 0; cases = 0; mn = (9.0, None)
        for _ in range(reps):
            t = rand_form(N, random.choice([0.08, 0.15, 0.3, 0.5]))
            sr = {S: srk(t, S, SUB) for S in subsets(N)}
            full = tuple(range(N))
            if sr[full] == 0: continue
            cases += 1
            for S in subsets(N):
                if sr[full] > sr[S] + 3 * (N - len(S)): dl += 1
                if N == 3 or len(S) == N:
                    if bias_pencil(t, S) < Fraction(1, 2 ** sr[S]): ar += 1
                # monotone
                for v in S:
                    if sr[tuple(u for u in S if u != v)] > sr[S]: dl += 1
            if nw(t, N) < math.ceil(sr[full] / 9): gw += 1
            e = sum(Fraction(1, 2) ** N * Fraction(1, 2 ** sr[S]) for S in subsets(N))
            c = -math.log2(e) / (0.125 * sr[full])
            if c < mn[0]: mn = (c, sr[full])
        print("   N = %d, %d nonzero random forms: deletion/monotonicity violations %d, ark <= srk violations %d, greedy violations %d, min chat(1/2) in sample %.4f (srk %s)"
              % (N, cases, dl, ar, gw, mn[0], mn[1]))

if __name__ == "__main__":
    T1(); T2(); T3(); T4(); T5()
