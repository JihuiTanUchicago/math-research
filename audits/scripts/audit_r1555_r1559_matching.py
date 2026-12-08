#!/usr/bin/env python3
"""Second AI audit, run 123: Sections 420 to 424 of proofs/MILESTONE_B_FILTERS_CLAUDE.md
(R598 SPARSE-CUBIC / LOCAL-QUAD, R599 PRIVATE-PIVOT, R600 INDUCED-MATCHING / THREE-EDGE,
R601 RANDOM-DENSE, R602 TENSOR-POWER / CONV-CUBIC).  Python 3 standard library only.

Polynomials over F2 on N coordinates: sets of bitmask monomials (multilinear).
bias_p(P) = E (-1)^P(x), x with iid Bernoulli(p) coordinates, computed exactly.

W1  amended PIVOT-BIAS at q = 1 (420.1): |bias_unif P| <= 2^(-s) E_(c in ker B) 2^(-rank M_c/2)
W2  SPARSE-CUBIC (420.2) with random lower-degree parts, including pivot-pivot quadratic terms
W3  PRIVATE-RANK / PRIVATE-PIVOT (421), null and 'planted' (a set E of coordinates set to 1)
W4  INDUCED-MATCHING (422.1), null and planted
W5  identities 422.2 (a), (c), (d) on all graphs with 5 vertices and random larger ones
W6  LOCAL-QUAD (420.3) in the form adv(P) <= P(E(K) meets W) + E_(x_W) adv(P(x_W, .)), n = 5, k = 3
W7  tricoloured sum-free set of 424.1, its tensor square, exact maxima for r <= 3
W8  the second term of RANDOM-DENSE (423.1) is not exp(-Omega(rho p^2 N^2)); the corrected sum
W9  remark on C1439: P0 + e3 has induced matching number 1
"""
import itertools, math, random, sys
from itertools import combinations

random.seed(20261208)


def truth_table(mons, N):
    f = [0] * (1 << N)
    for m in mons:
        f[m] ^= 1
    for i in range(N):
        b = 1 << i
        for x in range(1 << N):
            if x & b:
                f[x] ^= f[x ^ b]
    return f


def bias(mons, N, p):
    f = truth_table(mons, N)
    wt = [1.0]
    for i in range(N):
        wt = [w * (1 - p) for w in wt] + [w * p for w in wt]
    return sum(-w if v else w for w, v in zip(wt, f))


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


def bits(m):
    return [i for i in range(m.bit_length()) if m >> i & 1]


def cubic_mons(mons):
    return [m for m in mons if bin(m).count('1') == 3]


def primal(mons, N):
    adj = [0] * N
    for m in cubic_mons(mons):
        for i in bits(m):
            adj[i] |= m & ~(1 << i)
    return adj


def slice_rows(mons, a, N, allowed):
    """alternating matrix C_a restricted to the coordinate mask 'allowed' (rows as bitmasks)"""
    rows = [0] * N
    for m in cubic_mons(mons):
        if m >> a & 1:
            u, v = bits(m & ~(1 << a))
            if allowed >> u & 1 and allowed >> v & 1:
                rows[u] ^= 1 << v
                rows[v] ^= 1 << u
    return rows


def rank_Mc(mons, pivots, c, N, allowed):
    rows = [0] * N
    for a in c:
        ra = slice_rows(mons, a, N, allowed)
        rows = [x ^ y for x, y in zip(rows, ra)]
    return rank2(rows)


def random_lower(N, dens2=0.5):
    out = set()
    for i, j in combinations(range(N), 2):
        if random.random() < dens2:
            out.add(1 << i | 1 << j)
    for i in range(N):
        if random.random() < 0.5:
            out.add(1 << i)
    return out


def random_cubic(N, nm):
    out = set()
    while len(out) < nm:
        out.add(sum(1 << i for i in random.sample(range(N), 3)))
    return out


def greedy_separated(mons, N):
    adj = primal(mons, N)
    alive = [adj[i] != 0 for i in range(N)]
    order = list(range(N))
    random.shuffle(order)
    piv = []
    for a in order:
        if alive[a]:
            piv.append(a)
            ball = 1 << a | adj[a]
            for u in bits(adj[a]):
                ball |= adj[u]
            for u in bits(ball):
                alive[u] = False
    return piv


QS = (0.27, 0.6, 1.0)
fails = 0


def check(name, ok, info=''):
    global fails
    if not ok:
        fails += 1
    print('%-4s %s %s' % (name, 'ok  ' if ok else 'FAIL', info))


# ---------------------------------------------------------------- W1
def w1():
    worst = 0.0
    cnt = 0
    for trial in range(60):
        N = 11
        cub = random_cubic(N, random.choice((2, 3, 4)))
        piv = greedy_separated(cub, N)
        if len(piv) < 2:
            continue
        low = random_lower(N)
        P = cub ^ low
        pm = sum(1 << a for a in piv)
        Y = ((1 << N) - 1) & ~pm
        # alternating matrix B of the pivot-pivot quadratic part
        B = []
        for a in piv:
            row = 0
            for j, b in enumerate(piv):
                if a != b and (1 << a | 1 << b) in P:
                    row |= 1 << j
            B.append(row)
        s2 = rank2(B)
        ker = [c for c in range(1 << len(piv))
               if all(bin(B[i] & c).count('1') % 2 == 0 for i in range(len(piv)))]
        assert len(ker) == 1 << (len(piv) - s2)
        avg = sum(2.0 ** (-rank_Mc(P, piv, [piv[i] for i in bits(c)], N, Y) / 2) for c in ker) / len(ker)
        bound = 2.0 ** (-s2 / 2) * avg
        b = abs(bias(P, N, 0.5))
        worst = max(worst, b / bound)
        cnt += 1
        if b > bound + 1e-12:
            return check('W1', False, 'violation trial %d' % trial)
    check('W1', True, '%d cubics with pivot-pivot quadratic terms, largest |bias|/bound = %.4f' % (cnt, worst))


# ---------------------------------------------------------------- W2
def w2():
    worst = 0.0
    cnt = 0
    for trial in range(40):
        N = 12
        cub = random_cubic(N, random.choice((2, 3, 4, 5)))
        piv = greedy_separated(cub, N)
        adj = primal(cub, N)
        # distance >= 3 check
        for a, b in combinations(piv, 2):
            assert not (adj[a] >> b & 1) and not (adj[a] & adj[b])
        t = len(piv)
        for dens in (0.0, 0.5, 1.0):
            P = cub ^ random_lower(N, dens)
            for q in QS:
                b = abs(bias(P, N, q / 2))
                bound = (1 - q ** 3 / 4) ** t
                worst = max(worst, b / bound)
                cnt += 1
                if b > bound + 1e-12:
                    return check('W2', False, 'violation')
    check('W2', True, '%d cases, largest |bias_p|/(1 - q^3/4)^t = %.4f' % (cnt, worst))


# ---------------------------------------------------------------- W3
def good_pivots(cub, N, A):
    adj = primal(cub, N)
    am = sum(1 << a for a in A)
    good = []
    for a in A:
        if not adj[a]:
            continue
        m = next(m for m in sorted(cub) if m >> a & 1)
        u, v = bits(m & ~(1 << a))
        Z = (adj[a] | adj[u] | adj[v]) & ~(1 << a)
        if not (Z & am):
            good.append((a, u, v))
    return good


def w3():
    worst = 0.0
    cnt = rk = pl = 0
    tmax = 0
    for trial in range(400):
        N = 13
        cub = random_cubic(N, random.choice((4, 6, 8, 10)))
        A = [i for i in range(N) if random.random() < 0.2]
        good = good_pivots(cub, N, A)
        if len(good) < 2:
            continue
        tmax = max(tmax, len(good))
        piv = [g[0] for g in good]
        adj = primal(cub, N)
        triples = [set(g) for g in good]
        for x, y in combinations(triples, 2):
            assert not (x & y), 'witness triples not disjoint'
        for a, b in combinations(piv, 2):
            assert not (adj[a] >> b & 1)
        Y = ((1 << N) - 1) & ~sum(1 << a for a in piv)
        for r in range(1, len(piv) + 1):
            for c in combinations(piv, r):
                rk += 1
                if rank_Mc(cub, piv, c, N, Y) < 2 * r:
                    return check('W3', False, 'rank M_c < 2|c|')
        P = cub ^ random_lower(N)
        for q in QS:
            b = abs(bias(P, N, q / 2))
            bound = (1 - q ** 3 / 4) ** len(piv)
            worst = max(worst, b / bound)
            cnt += 1
            if b > bound + 1e-12:
                return check('W3', False, 'null violation')
        # planted: coordinates of a random set E set to 1
        for e in (1, 2, 3):
            E = random.sample(range(N), e)
            em = sum(1 << i for i in E)
            PK = set()
            for m in P:
                PK ^= {m & ~em}
            surv = sum(1 for tr in triples if not (tr & set(E)))
            assert surv >= len(piv) - e
            for q in QS:
                b = abs(bias(PK, N, q / 2))
                bound = (1 - q ** 3 / 4) ** surv
                worst = max(worst, b / bound)
                pl += 1
                if b > bound + 1e-12:
                    return check('W3', False, 'planted violation')
    check('W3', True, '%d rank checks, %d null and %d planted bias checks, max |G0| = %d, largest ratio %.4f'
          % (rk, cnt, pl, tmax, worst))


# ---------------------------------------------------------------- W4
def is_induced(cub, sel):
    F = 0
    for m in sel:
        if F & m:
            return False
        F |= m
    return all((m & ~F) or m in sel for m in cub)


def max_induced(cub, limit=None):
    cub = sorted(cub)
    best = 0
    for r in range(1, len(cub) + 1):
        found = False
        for sel in combinations(cub, r):
            if is_induced(cub, set(sel)):
                found = True
                break
        if not found:
            break
        best = r
        if limit and best >= limit:
            break
    return best


def greedy_induced(cub):
    order = sorted(cub)
    random.shuffle(order)
    sel = set()
    for m in order:
        if is_induced(cub, sel | {m}):
            sel.add(m)
    return sel


def w4():
    worst = 0.0
    cnt = pl = 0
    for trial in range(60):
        N = 12
        cub = random_cubic(N, random.choice((4, 8, 12, 20)))
        sel = greedy_induced(cub)
        t = len(sel)
        P = cub ^ random_lower(N)
        for q in QS:
            b = abs(bias(P, N, q / 2))
            bound = (1 - q ** 3 / 4) ** t
            worst = max(worst, b / bound)
            cnt += 1
            if b > bound + 1e-12:
                return check('W4', False, 'null violation')
        for e in (1, 2):
            E = random.sample(range(N), e)
            em = sum(1 << i for i in E)
            PK = set()
            for m in P:
                PK ^= {m & ~em}
            surv = sum(1 for m in sel if not (m & em))
            for q in QS:
                b = abs(bias(PK, N, q / 2))
                bound = (1 - q ** 3 / 4) ** surv
                worst = max(worst, b / bound)
                pl += 1
                if b > bound + 1e-12:
                    return check('W4', False, 'planted violation')
    check('W4', True, '%d null and %d planted checks, largest ratio %.4f' % (cnt, pl, worst))


# ---------------------------------------------------------------- W5
def counts3(edges):
    """numbers of copies of the five 3-edge graphs, and E1, #P3"""
    c = dict(tri=0, star=0, p4=0, p3k2=0, m3=0)
    for tr in combinations(edges, 3):
        deg = {}
        for u, v in tr:
            deg[u] = deg.get(u, 0) + 1
            deg[v] = deg.get(v, 0) + 1
        nv = len(deg)
        mx = max(deg.values())
        if nv == 3:
            c['tri'] += 1
        elif nv == 4 and mx == 3:
            c['star'] += 1
        elif nv == 4:
            c['p4'] += 1
        elif nv == 5:
            c['p3k2'] += 1
        else:
            c['m3'] += 1
    d = {}
    for u, v in edges:
        d[u] = d.get(u, 0) + 1
        d[v] = d.get(v, 0) + 1
    p3 = sum(x * (x - 1) // 2 for x in d.values())
    return c, len(edges), p3


def w5():
    n_ok = 0
    graphs = []
    pairs5 = list(combinations(range(5), 2))
    for mask in range(1 << 10):
        graphs.append([pairs5[i] for i in range(10) if mask >> i & 1])
    for n in (6, 7, 8):
        pr = list(combinations(range(n), 2))
        for _ in range(250):
            dens = random.random()
            graphs.append([e for e in pr if random.random() < dens])
    for edges in graphs:
        c, E1, p3 = counts3(edges)
        E2 = E1 * (E1 - 1) // 2
        e3 = E1 * (E1 - 1) * (E1 - 2) // 6
        a = (e3 - E1 * E2) % 2 == 0
        b = e3 == sum(c.values())
        cc = (p3 * E1 - (c['p3k2'] + c['star'] + c['tri'])) % 2 == 0
        d = (c['m3'] - (E1 * E2 + E1 * p3 + c['p4'])) % 2 == 0
        # integer form of (c): #P3 * E1 = P3K2 + 3 Star + 3 Tri + 2 P4 + 2 #P3
        ci = p3 * E1 == c['p3k2'] + 3 * c['star'] + 3 * c['tri'] + 2 * c['p4'] + 2 * p3
        if not (a and b and cc and d and ci):
            return check('W5', False, str(edges))
        n_ok += 1
    check('W5', True, '%d graphs (all 1024 on 5 vertices, 750 random on 6 to 8): (a), (b), (c), (d) and the integer form of (c)' % n_ok)


# ---------------------------------------------------------------- W6
def w6():
    n, k, p = 5, 3, 0.3
    pr = list(combinations(range(n), 2))
    N = len(pr)
    idx = {e: i for i, e in enumerate(pr)}
    cliques = [sum(1 << idx[e] for e in combinations(K, 2)) for K in combinations(range(n), k)]

    def adv(mons):
        f = truth_table(mons, N)
        wt = [1.0]
        for i in range(N):
            wt = [w * (1 - p) for w in wt] + [w * p for w in wt]
        null = sum(-w if v else w for w, v in zip(wt, f))
        pl = 0.0
        for km in cliques:
            pl += sum(-w if f[x | km] else w for x, w in enumerate(wt))
        pl /= len(cliques)
        return abs(pl - null) / 2

    worst = 0.0
    for trial in range(25):
        Wc = random.sample(range(N), random.choice((1, 2, 3)))
        wm = sum(1 << i for i in Wc)
        P = set()
        # cubic part inside W-dependent monomials: every cubic monomial meets W (fixing x_W gives degree <= 2)
        for _ in range(8):
            a = random.choice(Wc)
            others = random.sample([i for i in range(N) if i != a], 2)
            P ^= {1 << a | 1 << others[0] | 1 << others[1]}
        P ^= random_lower(N)
        lhs = adv(P)
        pbad = sum(1 for km in cliques if km & wm) / len(cliques)
        rhs = pbad
        for xw in range(1 << len(Wc)):
            val = sum(1 << Wc[i] for i in range(len(Wc)) if xw >> i & 1)
            Q = set()
            for m in P:
                if (m & wm) & ~val:
                    continue
                Q ^= {m & ~wm}
            ones = bin(xw).count('1')
            rhs += p ** ones * (1 - p) ** (len(Wc) - ones) * adv(Q)
        union = len(Wc) * k * (k - 1) / 2 / N
        assert pbad <= union + 1e-12
        worst = max(worst, lhs / rhs)
        if lhs > rhs + 1e-12:
            return check('W6', False, 'violation')
    check('W6', True, '25 polynomials (n = 5, k = 3, p = 0.3): adv(P) <= P(bad) + E adv(P(x_W, .)), largest ratio %.4f' % worst)


# ---------------------------------------------------------------- W7
def tsf(T):
    n = len(T)
    return all((T[a][0] ^ T[b][1] ^ T[c][2]) != 0 or (a == b == c)
               for a in range(n) for b in range(n) for c in range(n))


def conv_cubic(r):
    n = 1 << r
    return {1 << i | 1 << (n + j) | 1 << (2 * n + (i ^ j)) for i in range(n) for j in range(n)}


def max_tsf(r):
    """exact maximum tricoloured sum-free set in F2^r by depth-first search (r <= 3)"""
    n = 1 << r
    pairs = [(i, j, i ^ j) for i in range(n) for j in range(n)]
    best = 0

    def ok(T, new):
        for x in T:
            # all mixed triples involving new
            pass
        T2 = T + [new]
        m = len(T2) - 1
        for a in range(len(T2)):
            for b in range(len(T2)):
                for c in range(len(T2)):
                    if m in (a, b, c) and not (a == b == c):
                        if T2[a][0] ^ T2[b][1] ^ T2[c][2] == 0:
                            return False
        return True

    def dfs(T, start):
        nonlocal best
        best = max(best, len(T))
        for idx in range(start, len(pairs)):
            if ok(T, pairs[idx]):
                dfs(T + [pairs[idx]], idx + 1)

    dfs([], 0)
    return best


def w7():
    x = (13, 12, 5, 9, 14, 3)
    y = (4, 8, 6, 11, 2, 3)
    z = (9, 4, 3, 2, 12, 0)
    T = list(zip(x, y, z))
    ok = all(a ^ b == c for a, b, c in T) and tsf(T)
    T2 = [(a[0] << 4 | b[0], a[1] << 4 | b[1], a[2] << 4 | b[2]) for a in T for b in T]
    ok2 = tsf(T2)
    # the family is an induced matching of C_4 in the sense of 422.1
    C4 = conv_cubic(4)
    sel = {1 << a | 1 << (16 + b) | 1 << (32 + c) for a, b, c in T}
    ok3 = sel <= C4 and is_induced(C4, sel)
    ex = [max_tsf(r) for r in (1, 2, 3)]
    # cross-check r = 2 with the generic induced matching search on the monomial hypergraph
    ex2 = max_induced(conv_cubic(2))
    check('W7', ok and ok2 and ok3 and ex2 == ex[1],
          'size 6 in F2^4: %s; tensor square (36 in F2^8): %s; induced matching of C_4: %s; exact maxima r = 1, 2, 3: %s'
          % (ok, ok2, ok3, ex))


# ---------------------------------------------------------------- W8
def w8():
    rows = []
    for N, p, rho in ((200, 0.135, 0.5), (400, 0.135, 0.5), (400, 0.135, 0.05), (2000, 0.135, 0.01), (2000, 0.135, 0.05), (20000, 0.135, 0.01)):
        raw = 0.0   # E 2^(Z/2) (1 - rho)^(9 Z^2/64)  (the display of 423.1)
        cap = 0.0   # E min(1, ...)
        logs = []
        for zz in range(N + 1):
            lp = (math.lgamma(N + 1) - math.lgamma(zz + 1) - math.lgamma(N - zz + 1)
                  + zz * math.log(p) + (N - zz) * math.log(1 - p))
            lt = zz / 2 * math.log(2) + 9 * zz * zz / 64 * math.log(1 - rho)
            raw += math.exp(lp + lt)
            cap += math.exp(lp + min(0.0, lt))
        applicable = p * N / 2 >= 64 * math.log(2) / (9 * rho)
        corrected = math.exp(-p * N / 8) + math.exp(-9 * rho * p * p * N * N / 512)
        rows.append((N, p, rho, raw, cap, (1 - p) ** N, corrected, applicable))
    ok = all(r[3] >= r[5] and (not r[7] or r[4] <= r[6]) for r in rows)
    for r in rows:
        print('     N=%d p=%.3f rho=%.2f: E[2^(Z/2)(1-rho)^(9Z^2/64)] = %.3e, with min(1, .) = %.3e, (1-p)^N = %.3e, '
              'exp(-pN/8) + exp(-9 rho p^2 N^2/512) = %.3e (applicable: %s)' % r)
    check('W8', ok, 'the second term is >= P(Z = 0) = (1 - p)^N (not exp(-Omega(rho p^2 N^2))) and can exceed 1; '
          'corrected bound holds whenever p N/2 >= 64 ln 2/(9 rho)')


# ---------------------------------------------------------------- W9
def w9():
    m = 3
    N = 3 * m
    P0 = {7 << (3 * i) for i in range(m)}
    e3 = {1 << a | 1 << b | 1 << c for a, b, c in combinations(range(N), 3)}
    P = P0 ^ e3
    nu = max_induced(P, limit=2)
    # direct argument: two disjoint monomials span 6 points with 20 triples, 18 of which would have to lie in P0
    check('W9', nu == 1 and max_induced(P0) == m,
          'P0 = 3 disjoint monomials: induced matching number 3; P0 + e3 (r3 differs by <= 1): %d' % nu)


if __name__ == '__main__':
    w1(); w2(); w3(); w4(); w5(); w6(); w7(); w8(); w9()
    print('failures:', fails)
    sys.exit(1 if fails else 0)
