"""Audit run 145 (2026-12-11): independent checks for MILESTONE_B Sections 586 to 588 (R758, R759, R760).
Usage: python3 audits/scripts/audit_r1718_r1720_blocks.py   (about 1 minute; standard library only, exact rationals)
 A  R758 (i): Psi for multi-count functions on disjoint matchings, brute force from the definition of phi (n = 6 all
    64 tables; n = 8, two 2-edge matchings, random tables), and the planted difference by direct averaging over K.
 B  R759 (i): star plus disjoint matching (n = 7 and n = 8), same two checks.
 C  rows of tables 586.2 and 587.1 from the closed forms (own implementation), all shifts.
 E  auditor junta lemma (see audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, run 145), random functions of m <= 5 edges.
 D  R760: sparse quadratics at n = 7, k = 4 on the <= 2M live edges: L1 = 2^r, the chain of inequalities, the
    EXHAUSTIVE maximum of tail/(M^2 P_3) at M = 2, and the auditor counting bound (junta lemma).
Convention: F = (-1)^f, phi(W) = E[F | E(W) present] - E F, Psi(U) = sum over W subset U of (-1)^(|U|-|W|) phi(W)."""
import itertools, random
from fractions import Fraction as Fr
from math import comb
random.seed(145)

def phi_psi(n, live, f):
    """live: list of edges (a, b); f: function of the tuple of live edge bits -> 0/1. Returns Psi as dict mask -> Fraction."""
    L = len(live); vals = [1 - 2 * f(bits) for bits in itertools.product((0, 1), repeat=L)]
    allb = list(itertools.product((0, 1), repeat=L)); EF = Fr(sum(vals), 1 << L)
    emask = [(1 << a) | (1 << b) for a, b in live]; phi = {}
    for W in range(1 << n):
        forced = tuple(i for i in range(L) if emask[i] & W == emask[i])
        key = forced
        if key not in phi_psi.cache:
            s = 0; c = 0
            for bits, v in zip(allb, vals):
                if all(bits[i] for i in forced): s += v; c += 1
            phi_psi.cache[key] = Fr(s, c) - EF
        phi[W] = phi_psi.cache[key]
    psi = dict(phi)                       # Moebius transform over vertex subsets
    for v in range(n):
        for U in range(1 << n):
            if (U >> v) & 1: psi[U] -= psi[U ^ (1 << v)]
    return phi, psi
phi_psi.cache = {}

def planted_direct(n, k, phi):
    tot = Fr(0)
    for K in itertools.combinations(range(n), k): tot += phi[sum(1 << v for v in K)]
    return tot / comb(n, k)
def P(n, k, u): return Fr(comb(n - u, k - u), comb(n, k)) if u <= k else Fr(0)
def binmean(G, ms, c):
    """E G-sign at counts c_i + Bin(m_i - c_i, 1/2)"""
    tot = Fr(0)
    for t in itertools.product(*[range(m - ci + 1) for m, ci in zip(ms, c)]):
        w = 1
        for m, ci, ti in zip(ms, c, t): w *= comb(m - ci, ti)
        tot += w * (1 - 2 * G[tuple(ci + ti for ci, ti in zip(c, t))])
    return tot / 2 ** sum(m - ci for m, ci in zip(ms, c))
def phitab(G, ms):
    base = binmean(G, ms, tuple(0 for _ in ms))
    return {c: binmean(G, ms, c) - base for c in itertools.product(*[range(m + 1) for m in ms])}
def mdiff(ph, j):
    tot = Fr(0)
    for a_ in itertools.product(*[range(x + 1) for x in j]):
        w = 1
        for x, y in zip(j, a_): w *= comb(x, y) * (-1) ** (x - y)
        tot += w * ph[a_]
    return tot

def partA():
    for n, Js, k, tables in ((6, [[(0, 1), (2, 3)], [(4, 5)]], 3, 'all'), (8, [[(0, 1), (2, 3)], [(4, 5), (6, 7)]], 4, 12),
                             (8, [[(0, 1)], [(2, 3)], [(4, 5), (6, 7)]], 5, 8)):
        live = [e for J in Js for e in J]; ms = tuple(len(J) for J in Js); grid = list(itertools.product(*[range(m + 1) for m in ms]))
        tabs = itertools.product((0, 1), repeat=len(grid)) if tables == 'all' else [tuple(random.randint(0, 1) for _ in grid) for _ in range(tables)]
        bad = badid = cnt = 0
        for tb in tabs:
            G = dict(zip(grid, tb)); cnt += 1; phi_psi.cache = {}
            def f(bits, G=G):
                pos = 0; c = []
                for m in ms: c.append(sum(bits[pos:pos + m])); pos += m
                return G[tuple(c)]
            phi, psi = phi_psi(n, live, f); ph = phitab(G, ms)
            for U in range(1 << n):
                j = [0] * len(Js); un = 0
                for i, J in enumerate(Js):
                    for a_, b_ in J:
                        mk = (1 << a_) | (1 << b_)
                        if U & mk == mk: j[i] += 1; un |= mk
                pred = mdiff(ph, tuple(j)) if (un == U and U) else Fr(0)
                if psi[U] != pred: bad += 1
            form = sum(Fr(1) * _prod(comb(m, x) for m, x in zip(ms, j)) * P(n, k, 2 * sum(j)) * mdiff(ph, j)
                       for j in grid if sum(j) > 0)
            if form != planted_direct(n, k, phi): badid += 1
        print('A n=%d matchings %s k=%d: %d tables, Psi mismatches %d, planted-difference formula mismatches %d' % (n, ms, k, cnt, bad, badid))
def _prod(it):
    r = 1
    for x in it: r *= x
    return r

def partB():
    for n, leaves, pairs, k in ((7, [1, 2], [(3, 4), (5, 6)], 4), (8, [1, 2, 3], [(4, 5), (6, 7)], 5), (8, [1, 2, 3], [(4, 5), (6, 7)], 3)):
        live = [(0, l) for l in leaves] + pairs; m1, m2 = len(leaves), len(pairs); bad = badid = 0; ntab = 10
        for _ in range(ntab):
            G = {(i, j): random.randint(0, 1) for i in range(m1 + 1) for j in range(m2 + 1)}; phi_psi.cache = {}
            f = lambda bits, G=G: G[(sum(bits[:m1]), sum(bits[m1:]))]
            phi, psi = phi_psi(n, live, f); ph = phitab(G, (m1, m2))
            for U in range(1 << n):
                t = sum(1 for l in leaves if (U >> l) & 1); c = U & 1; j = 0; un = 0
                for a_, b_ in pairs:
                    mk = (1 << a_) | (1 << b_)
                    if U & mk == mk: j += 1; un |= mk
                rest = U & ~un & ~1 & ~sum(1 << l for l in leaves)
                if rest: pred = Fr(0)
                elif c and t >= 1: pred = mdiff(ph, (t, j))
                elif not c and t == 0 and j >= 1: pred = mdiff(ph, (0, j))
                else: pred = Fr(0)
                if psi[U] != pred: bad += 1
            form = Fr(0)
            for t in range(m1 + 1):
                for j in range(m2 + 1):
                    if t == 0 and j == 0: continue
                    u = (1 + t if t else 0) + 2 * j
                    form += comb(m1, t) * comb(m2, j) * P(n, k, u) * mdiff(ph, (t, j))
            if form != planted_direct(n, k, phi): badid += 1
        print('B n=%d star %d leaves + %d pairs, k=%d: %d tables, Psi mismatches %d, planted-difference formula mismatches %d' % (n, m1, m2, k, ntab, bad, badid))

def wave(m, D, c): return [1 if (w + c) % (2 * D) >= D else 0 for w in range(m + 1)]
def partC():
    n, k = 10 ** 4, 16; rho = P(n, k, 2)
    def run(kind, mode, D1, D2, m1, m2):
        res = []
        for c1 in range(2 * D1):
            for c2 in range(2 * D2):
                s1, s2 = wave(m1, D1, c1), wave(m2, D2, c2)
                G = {(i, j): (s1[i] ^ s2[j]) if mode == 'XOR' else (s1[i] & s2[j]) for i in range(m1 + 1) for j in range(m2 + 1)}
                # only differences of order <= k are needed: restrict phi to small arguments via lazy evaluation
                cache = {}; base = binmean(G, (m1, m2), (0, 0))
                def ph(c): 
                    if c not in cache: cache[c] = binmean(G, (m1, m2), c) - base
                    return cache[c]
                def md(t, j): return sum(comb(t, x) * comb(j, y) * (-1) ** (t - x + j - y) * ph((x, y)) for x in range(t + 1) for y in range(j + 1))
                diff = first = tail = Fr(0)
                tmax = min(m1, k // 2 if kind == 'match' else k - 1)
                for t in range(tmax + 1):
                    for j in range(min(m2, k // 2) + 1):
                        if t == 0 and j == 0: continue
                        u = 2 * (t + j) if kind == 'match' else (1 + t if t else 0) + 2 * j
                        if u > k: continue
                        term = comb(m1, t) * comb(m2, j) * P(n, k, u) * md(t, j); diff += term
                        if (t, j) in ((1, 0), (0, 1)): first += term
                        else: tail += abs(term)
                res.append((abs(diff), float(diff / rho), float(first / rho), float(tail / rho), c1, c2))
        res.sort(reverse=True); b = res[0]
        x = 2 * (m1 + m2) * Fr(k * k, n * n); bound = float(2 * x * x * (1 + x + x * x) / rho)   # 2 x^2 e^x, e^x <= 1 + x + x^2 here
        print('C %-5s %s D=(%d,%d) m=(%d,%d): best shifts (%d,%d) diff/rho %.4f first/rho %.4f tail/rho %.1e | runner-up diff/rho %.4f%s' % (
            kind, mode, D1, D2, m1, m2, b[4], b[5], b[1], b[2], b[3], res[1][1],
            (' | matching tail bound 2x^2e^x/rho = %.1e' % bound) if kind == 'match' else ''))
    for mode in ('XOR', 'AND'):
        for D1, D2 in ((2, 2), (4, 2), (4, 4)): run('match', mode, D1, D2, round(0.8 * D1 * D1), round(0.8 * D2 * D2))
    for mode in ('AND', 'XOR'):
        for m1 in (13, 51): run('star', mode, 4, 4, m1, 13)

def rank2(rows):
    rows = list(rows); r = 0
    for c in range(64):
        p = next((i for i in range(r, len(rows)) if (rows[i] >> c) & 1), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(len(rows)):
            if i != r and (rows[i] >> c) & 1: rows[i] ^= rows[r]
        r += 1
    return r
def quad_stats(n, k, mons, edges):
    """mons: list of (e, f) edge-index pairs. Works on the live edges only. Returns tail, sum_{v(S)>=3}|hat F|, L1, r, #U by size"""
    live = sorted({e for mo in mons for e in mo}); idx = {e: i for i, e in enumerate(live)}; L = len(live)
    N = 1 << L; a = [0] * N
    for x in range(N):
        v = 0
        for e, f in mons: v ^= (x >> idx[e]) & (x >> idx[f]) & 1
        a[x] = 1 - 2 * v
    h = 1
    while h < N:
        for i in range(0, N, 2 * h):
            for j in range(i, i + h): a[j], a[j + h] = a[j] + a[j + h], a[j] - a[j + h]
        h *= 2
    psi = {}; l1 = Fr(0); s3 = Fr(0)
    for S in range(N):
        if a[S] == 0: continue
        c = Fr(a[S], N); l1 += abs(c)
        if S == 0: continue
        U = 0
        for i in range(L):
            if (S >> i) & 1: U |= (1 << edges[live[i]][0]) | (1 << edges[live[i]][1])
        psi[U] = psi.get(U, 0) + c * (-1) ** bin(S).count('1')
        if bin(U).count('1') >= 3: s3 += abs(c)
    tail = sum(abs(v) * P(n, k, bin(U).count('1')) for U, v in psi.items() if bin(U).count('1') >= 3)
    M = [0] * L
    for e, f in mons: M[idx[e]] ^= 1 << idx[f]; M[idx[f]] ^= 1 << idx[e]
    # all vertex sets spanned by subsets of live edges (for the counting bound)
    span = set()
    for S in range(1, N):
        U = 0
        for i in range(L):
            if (S >> i) & 1: U |= (1 << edges[live[i]][0]) | (1 << edges[live[i]][1])
        span.add(U)
    return tail, s3, l1, rank2(M) // 2, span, L, psi
def partD():
    n, k = 7, 4; edges = list(itertools.combinations(range(n), 2)); m = len(edges); P3 = P(n, k, 3)
    pairs = list(itertools.combinations(range(m), 2))
    # exhaustive M = 2 (unordered pairs of distinct monomials)
    best = (Fr(0), None); cnt = 0; worstL = Fr(0); badchain = 0
    for i in range(len(pairs)):
        for j in range(i + 1, len(pairs)):
            mons = [pairs[i], pairs[j]]; tail, s3, l1, r, span, L, psi = quad_stats(n, k, mons, edges); cnt += 1
            if not (tail <= P3 * s3 <= P3 * l1 and l1 == 2 ** r): badchain += 1
            worstL = max(worstL, tail / (P3 * l1))
            if tail / (4 * P3) > best[0]: best = (tail / (4 * P3), [(edges[e], edges[f]) for e, f in mons])
    print('D M=2, n=7, k=4, EXHAUSTIVE over %d monomial pairs: max tail/(M^2 P_3) = %s = %.4f at %s; chain failures %d; max tail/(P_3 L1) = %.4f' % (
        cnt, best[0], float(best[0]), best[1], badchain, float(worstL)))
    for M in (1, 3, 4, 6):
        mx = Fr(0); bad = 0; worst = Fr(0); badcount = 0
        for _ in range(150 if M < 6 else 25):
            mons = random.sample(pairs, M) if random.random() < .5 else [tuple(random.sample(range(8), 2)) for _ in range(M)]  # second kind: concentrated on 8 edges
            mons = [mo for mo in set(tuple(sorted(mo)) for mo in mons)]
            tail, s3, l1, r, span, L, psi = quad_stats(n, k, mons, edges)
            if not (tail <= P3 * s3 <= P3 * l1 and l1 == 2 ** r and r <= len(mons)): bad += 1
            worst = max(worst, tail / (P3 * l1)); mx = max(mx, tail / (len(mons) ** 2 * P3))
            # auditor counting bound: #U of size u spanned <= sum_{j=ceil(u/2)}^{u-1} C(L, j); |Psi(U)| <= 2^(u+1)
            for u in range(3, n + 1):
                nu = sum(1 for U in span if bin(U).count('1') == u)
                if nu > sum(comb(L, j) for j in range((u + 1) // 2, u)): badcount += 1
            if any(abs(v) > 2 ** (bin(U).count('1') + 1) for U, v in psi.items()): badcount += 1
        print('D M=%d random (spread and concentrated): chain failures %d, max tail/(P_3 L1) %.4f, max tail/(M^2 P_3) %.4f, counting-bound failures %d' % (M, bad, float(worst), float(mx), badcount))

def partE():
    """Auditor junta lemma: F any function of m edges; tail <= sum_u N_u 2^(u+1) P_u <= 32 m^2 (k/n)^3 / (1 - y), y = 2 m k / n < 1."""
    bad = 0; worst = 0.0; cnt = 0
    for n, k in ((64, 4), (64, 6), (200, 8)):
        for m in (2, 3, 4, 5):
            y = Fr(2 * m * k, n)
            if y >= 1: continue
            for _ in range(60):
                vs = random.sample(range(n), random.choice((m + 1, 2 * m, 4))) if random.random() < .7 else list(range(n))
                live = set()
                while len(live) < m:
                    a_, b_ = random.sample(vs, 2) if len(vs) >= 2 else (0, 1); live.add((min(a_, b_), max(a_, b_)))
                    if len(vs) * (len(vs) - 1) // 2 < m: vs = list(range(n))
                live = sorted(live); N = 1 << m; a = [random.choice((1, -1)) for _ in range(N)]; h = 1
                while h < N:
                    for i in range(0, N, 2 * h):
                        for j in range(i, i + h): a[j], a[j + h] = a[j] + a[j + h], a[j] - a[j + h]
                    h *= 2
                psi = {}; 
                for S in range(1, N):
                    U = frozenset(v for i in range(m) if (S >> i) & 1 for v in live[i])
                    psi[U] = psi.get(U, 0) + Fr(a[S], N) * (-1) ** bin(S).count('1')
                tail = sum(abs(v) * P(n, k, len(U)) for U, v in psi.items() if len(U) >= 3)
                mid = sum(2 ** (len(U) + 1) * P(n, k, len(U)) for U in psi if len(U) >= 3)
                fin = 32 * m * m * Fr(k, n) ** 3 / (1 - y); cnt += 1
                if not (tail <= mid <= fin): bad += 1
                worst = max(worst, float(tail / fin))
    print('E junta lemma, %d random functions of m = 2..5 edges (n = 64, 200): failures %d, max tail / bound %.4f' % (cnt, bad, worst))

if __name__ == '__main__':
    partA(); partB(); partD(); partE(); partC()
