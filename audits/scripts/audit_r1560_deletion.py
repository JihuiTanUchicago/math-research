#!/usr/bin/env python3
"""Second AI audit, run 123, second unit: Section 425 of proofs/MILESTONE_B_FILTERS_CLAUDE.md
(R603 INDUCED-DELETION / CODEGREE-INDUCED / LINEAR-INDUCED; F300 refutation of C1439).
Python 3 standard library only.  Cubics = sets of 3-subsets as bitmasks.

V1  INDUCED-DELETION and its corollaries against exact nu_ind (random cubics and linear cubics, N <= 10)
V2  E 2^(-rank) for uniform alternating matrices of order n <= 6 (exact), times 2^n
V3  arank(P) <= 3R for P = cubic part of sum_(i <= R) L_i Q_i (N = 8), the link from arank to r3
V4  restricted first moment (auditor repair of F300): bound on P(exists P1 with r3 <= B and nu_ind(P + P1) >= t)
"""
import itertools, math, random, sys
from itertools import combinations

random.seed(1560123)
fails = 0


def check(name, ok, info=''):
    global fails
    fails += (not ok)
    print('%-3s %s %s' % (name, 'ok  ' if ok else 'FAIL', info))


def triples(N):
    return [1 << a | 1 << b | 1 << c for a, b, c in combinations(range(N), 3)]


def is_induced(H, sel):
    F = 0
    for m in sel:
        if F & m:
            return False
        F |= m
    return all((g & ~F) or g in sel for g in H)


def nu_ind(H):
    L = sorted(H)
    best = 0

    def rec(start, chosen, used):
        nonlocal best
        best = max(best, len(chosen))
        for i in range(start, len(L)):
            e = L[i]
            if e & used:
                continue
            c2 = chosen | {e}
            if is_induced(H, c2):
                rec(i + 1, c2, used | e)
    rec(0, frozenset(), 0)
    return best


def conflicts(H, M):
    VM = 0
    for e in M:
        VM |= e
    X = {2: 0, 3: 0}
    for g in H:
        if g in M or g & ~VM:
            continue
        j = sum(1 for e in M if e & g)
        assert j in (2, 3)
        X[j] += 1
    return X[2], X[3]


def codeg(H, N):
    d = {}
    for g in H:
        b = [i for i in range(N) if g >> i & 1]
        for u, v in combinations(b, 2):
            d[(u, v)] = d.get((u, v), 0) + 1
    return max(d.values()) if d else 0


def v1():
    cnt = lin = 0
    worst = -1e9
    for trial in range(500):
        N = random.choice((7, 8, 9, 10))
        T = triples(N)
        linear = trial % 4 == 0
        if linear:
            random.shuffle(T)
            H, pairs = set(), set()
            for g in T:
                b = [i for i in range(N) if g >> i & 1]
                ps = {(u, v) for u, v in combinations(b, 2)}
                if not ps & pairs:
                    H.add(g); pairs |= ps
        else:
            dens = random.uniform(0.05, 0.6)
            H = {g for g in T if random.random() < dens}
        if not H:
            continue
        L = list(H)
        random.shuffle(L)
        M, used = set(), 0
        for e in L:
            if not e & used:
                M.add(e); used |= e
        if random.random() < 0.3 and len(M) > 1:      # also non-maximal matchings
            M = set(random.sample(sorted(M), len(M) - 1))
        m = len(M)
        X2, X3 = conflicts(H, M)
        D2 = codeg(H, N)
        nu = nu_ind(H)
        lb = max(r / 200 * m - (r / 200) ** 2 * X2 - (r / 200) ** 3 * X3 for r in range(201))
        ok = nu >= lb - 1e-9
        ok &= X2 <= 3 * m * (D2 - 1) and X3 <= 3 * m * (m - 1) // 2 * D2
        ok &= nu >= 5 / 18 * math.sqrt(m / D2) - 1 / 3 - 1e-9
        if linear:
            assert D2 == 1 and X2 == 0
            ok &= nu >= 0.31 * math.sqrt(m) - 1e-9
            lin += 1
        worst = max(worst, lb - nu)
        cnt += 1
        if not ok:
            return check('V1', False, 'violation at trial %d' % trial)
    check('V1', True, '%d (cubic, matching) pairs, %d linear; max over rho of the deletion bound minus exact nu_ind: largest %.3f (must be <= 0)' % (cnt, lin, worst))


def rank2(rows):
    rows = list(rows)
    r = 0
    while rows:
        v = rows.pop()
        if v:
            r += 1
            low = v & -v
            rows = [x ^ v if x & low else x for x in rows]
    return r


def v2():
    out = []
    for n in range(1, 7):
        prs = list(combinations(range(n), 2))
        tot = 0.0
        for mask in range(1 << len(prs)):
            rows = [0] * n
            for i, (a, b) in enumerate(prs):
                if mask >> i & 1:
                    rows[a] |= 1 << b
                    rows[b] |= 1 << a
            tot += 2.0 ** (-rank2(rows))
        out.append(tot / (1 << len(prs)) * 2 ** n)
    check('V2', max(out) < 4, '2^n E 2^(-rank), uniform alternating of order n = 1..6: ' + ' '.join('%.3f' % x for x in out))


def cubic_part_LQ(N, L, Q):
    """cubic multilinear part of (sum_(i in L) x_i)(sum_(uv in Q) x_u x_v)"""
    out = set()
    for i in L:
        for q in Q:
            if not q >> i & 1:
                out ^= {q | 1 << i}
    return out


def arank(P, N):
    Ba = [[0] * N for _ in range(N)]
    for m in P:
        v = [i for i in range(N) if m >> i & 1]
        for a in v:
            b, c = [x for x in v if x != a]
            Ba[a][b] ^= 1 << c
            Ba[a][c] ^= 1 << b
    tot = 0.0
    for h in range(1 << N):
        cur = [0] * N
        for a in range(N):
            if h >> a & 1:
                cur = [x ^ y for x, y in zip(cur, Ba[a])]
        tot += 2.0 ** (-rank2(cur))
    return -math.log2(tot / (1 << N))


def v3():
    N = 8
    prs = [1 << a | 1 << b for a, b in combinations(range(N), 2)]
    worst = 0.0
    for R in (1, 2):
        for _ in range(12):
            P = set()
            for i in range(R):
                L = [j for j in range(N) if random.random() < 0.5] or [0]
                Q = [q for q in prs if random.random() < 0.5]
                P ^= cubic_part_LQ(N, L, Q)
            ar = arank(P, N)
            worst = max(worst, ar / (3 * R))
            if ar > 3 * R + 1e-9:
                return check('V3', False, 'arank %.3f > 3R, R = %d' % (ar, R))
    check('V3', True, '24 cubics of r3 <= R (R = 1, 2), N = 8: arank <= 3R, largest arank/(3R) = %.3f' % worst)


def v4():
    rows = []
    ok = True
    for N, B in ((10 ** 3, 0), (10 ** 3, 5), (10 ** 6, 0), (10 ** 6, 20), (10 ** 9, 100)):
        L = math.log2(N)
        t = B + 2 + math.ceil(math.sqrt(2 * L / 3))
        # log2 of C(N,3t) (3t)!/(t! 6^t) 2^(B(3t + C(3t,2)) - C(3t,3) + t)
        lg = (math.lgamma(N + 1) - math.lgamma(3 * t + 1) - math.lgamma(N - 3 * t + 1)) / math.log(2)
        lg += (math.lgamma(3 * t + 1) - math.lgamma(t + 1)) / math.log(2) - t * math.log2(6)
        lg += B * (3 * t + 3 * t * (3 * t - 1) // 2) - (3 * t) * (3 * t - 1) * (3 * t - 2) // 6 + t
        rows.append('N=%g B=%d t=%d log2(prob bound)=%.0f' % (N, B, t, lg))
        ok &= lg < -9 * t
    check('V4', ok, '; '.join(rows))


if __name__ == '__main__':
    v1(); v2(); v3(); v4()
    print('failures:', fails)
    sys.exit(1 if fails else 0)
