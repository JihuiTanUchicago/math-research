"""Audit pass 43 (run 205): first audit of MILESTONE_B Sections 493, 494, 496, 497, 498 (part), 501, 502 and of
proofs/AFFINE_EXP_MOMENT_CLAUDE.md. Independent implementation (no author module imported). Standard library only.
Trilinear forms over F2 on F2^N x F2^N x F2^N are sets of monomials (i, j, k) = x_i y_j z_k.
V1 slice rank two ways (definition with X, Y, Z; formula of 497.2) on N = 3
V2 named forms: monomial, diagonal, symmetric monomial (permanent = determinant over F2), all-ones, 2 x 2 matrix multiplication
V3 random forms at N = 4: ark <= srk, lemma 496.2, greedy witness lemma 497.1, im <= srk, R678 bound (and a sharper one), chat
V4 minimum of chat(1/2), chat(1/3): closed-form candidates and a local search on three coordinates
V5 the identity of AFFINE_EXP_MOMENT_CLAUDE.md (R677), exact rationals
"""
import itertools, math, random, sys
from fractions import Fraction

def subspaces(n):
    """all subspaces of F2^n, each as a tuple of basis vectors (bitmasks)"""
    seen = {}
    def span(basis):
        s = {0}
        for b in basis: s |= {v ^ b for v in s}
        return frozenset(s)
    stack = [()]
    seen[span(())] = ()
    while stack:
        b = stack.pop()
        sp = span(b)
        for v in range(1, 1 << n):
            if v in sp: continue
            nb = b + (v,); s2 = span(nb)
            if s2 not in seen:
                seen[s2] = nb; stack.append(nb)
    return list(seen.values())

SUB = {n: subspaces(n) for n in range(0, 5)}
assert [len(SUB[n]) for n in range(5)] == [1, 2, 5, 16, 67]

def rank(vs):
    basis = []
    for v in vs:
        for b in basis: v = min(v, v ^ b)
        if v: basis.append(v)
    return len(basis)

def restrict(T, S):
    """T_S relabelled to coordinates 0..|S|-1"""
    pos = {c: t for t, c in enumerate(S)}
    return frozenset((pos[i], pos[j], pos[k]) for (i, j, k) in T if i in pos and j in pos and k in pos)

def zmask(T, n):
    M = [[0] * n for _ in range(n)]
    for (i, j, k) in T: M[i][j] ^= 1 << k
    return M

def bil(M, n, x, y):
    v = 0
    for i in range(n):
        if x >> i & 1:
            for j in range(n):
                if y >> j & 1: v ^= M[i][j]
    return v

def srk(T, n):
    """formula of 497.2: min over X, Y of codim X + codim Y + rank{T(x, y, .)}"""
    if not T: return 0
    M = zmask(T, n); best = n
    for X in SUB[n]:
        cx = n - len(X)
        if cx >= best: continue
        for Y in SUB[n]:
            c = cx + n - len(Y)
            if c >= best: continue
            r = rank([bil(M, n, x, y) for x in X for y in Y])
            if c + r < best: best = c + r
    return best

def srk_def(T, n):
    """definition of 494.1: least codim X + codim Y + codim Z with T = 0 on X x Y x Z (checked on bases)"""
    M = zmask(T, n); best = n
    for X in SUB[n]:
        for Y in SUB[n]:
            vs = [bil(M, n, x, y) for x in X for y in Y]
            for Z in SUB[n]:
                c = 3 * n - len(X) - len(Y) - len(Z)
                if c < best and all(bin(v & z).count('1') % 2 == 0 for v in vs for z in Z): best = c
    return best

def ark(T, n):
    M = zmask(T, n)
    z = sum(1 for x in range(1 << n) for y in range(1 << n) if bil(M, n, x, y) == 0)
    return -math.log2(z / 4 ** n)

def all_S(n):
    for m in range(1 << n):
        yield tuple(i for i in range(n) if m >> i & 1)

def srk_table(T, n):
    return {S: srk(restrict(T, S), len(S)) for S in all_S(n)}

def chat(tab, n, q):
    s = tab[tuple(range(n))]
    e = sum(Fraction(1, 2 ** r) * q ** len(S) * (1 - q) ** (n - len(S)) for S, r in tab.items())
    return -math.log2(e) / (float(q) ** 3 * s), e

def nw(T):
    sets = sorted({frozenset(m) for m in T}, key=sorted)
    best = 0
    def rec(i, used, k):
        nonlocal best
        best = max(best, k)
        for j in range(i, len(sets)):
            if not (sets[j] & used): rec(j + 1, used | sets[j], k + 1)
    rec(0, frozenset(), 0)
    return best

def iw(T):
    """induced witnesses of 494.2: disjoint coordinate sets of size <= 3, each carrying a monomial, no monomial meeting two"""
    sets = sorted({frozenset(m) for m in T}, key=sorted); allsets = [frozenset(m) for m in T]
    best = 0
    def rec(i, fam):
        nonlocal best
        best = max(best, len(fam))
        for j in range(i, len(sets)):
            f2 = fam + [sets[j]]
            if any(sets[j] & w for w in fam): continue
            if any(sum(1 for w in f2 if w & m) >= 2 for m in allsets): continue
            rec(j + 1, f2)
    rec(0, [])
    return best

def im(T, n):
    mons = sorted(T); best = 0
    def ok(cur):
        k = len(cur)
        return all(((cur[a][0], cur[b][1], cur[c][2]) in T) == (a == b == c)
                   for a in range(k) for b in range(k) for c in range(k))
    def rec(i, cur):
        nonlocal best
        best = max(best, len(cur))
        for j in range(i, len(mons)):
            m = mons[j]
            if any(m[0] == x[0] or m[1] == x[1] or m[2] == x[2] for x in cur): continue
            if ok(cur + [m]): rec(j + 1, cur + [m])
    rec(0, [])
    return best

def rand_form(n, d, rng):
    return frozenset((i, j, k) for i in range(n) for j in range(n) for k in range(n) if rng.random() < d)

def main():
    rng = random.Random(205)
    # V1
    bad = 0; cnt = 0
    for t in range(60):
        T = rand_form(3, [0.1, 0.25, 0.5][t % 3], rng)
        if not T: continue
        cnt += 1
        if srk(T, 3) != srk_def(T, 3): bad += 1
    print('V1 srk by the definition of 494.1 = srk by the formula of 497.2, N = 3: %d forms, mismatches %d' % (cnt, bad))
    # V2
    mono = frozenset({(0, 1, 2)})
    diag4 = frozenset((i, i, i) for i in range(4))
    perm = frozenset(itertools.permutations(range(3)))
    ones4 = frozenset(itertools.product(range(4), repeat=3))
    mm = frozenset((2 * i + j, 2 * j + k, 2 * k + i) for i in range(2) for j in range(2) for k in range(2))
    for name, T, n in (('monomial x0 y1 z2', mono, 3), ('diagonal, N = 4', diag4, 4), ('symmetric monomial (det_3)', perm, 3),
                       ('all-ones, N = 4', ones4, 4), ('2 x 2 matrix multiplication', mm, 4)):
        tab = srk_table(T, n)
        print('V2 %-28s srk %d  nw %d  im %d  ark %.3f  chat(1/2) %.3f  chat(1/3) %.3f' % (
            name, tab[tuple(range(n))], nw(T), im(T, n), ark(T, n), chat(tab, n, Fraction(1, 2))[0], chat(tab, n, Fraction(1, 3))[0]))
    # V3
    n = 4; forms = 0; iw1 = 0; f_ark = f_lem = f_greedy = f_im = f_r678 = f_sharp = f_nw2 = 0; deficit = 0
    worst = {Fraction(1, 2): (9, None), Fraction(1, 3): (9, None)}
    dens = [0.05, 0.08, 0.15, 0.3, 0.5]
    for t in range(int(sys.argv[1]) if len(sys.argv) > 1 else 150):
        T = rand_form(n, dens[t % 5], rng)
        if not T: continue
        tab = srk_table(T, n); s = tab[(0, 1, 2, 3)]; forms += 1
        if ark(T, n) > s + 1e-9: f_ark += 1
        if any(s > r + 3 * (n - len(S)) for S, r in tab.items()): f_lem += 1
        w = nw(T)
        if 9 * w < s: f_greedy += 1
        if 2 * w < s: f_nw2 += 1
        m = im(T, n)
        if m > s: f_im += 1
        if s >= 3 and iw(T) == 1: iw1 += 1
        for q in worst:
            c, e = chat(tab, n, q)
            if c < worst[q][0]: worst[q] = (c, sorted(T))
            x = float(q) ** 3 * m
            if float(e) > 2 * math.exp(-x / 56) + 2 ** (-x / 14) + 1e-12: f_r678 += 1
            if float(e) > math.exp(-x / 14) + 1e-12: f_sharp += 1
    print('V3 N = 4, %d random forms: ark <= srk failures %d; srk(T) <= srk(T_S) + 3(N - |S|) failures %d; nw >= srk/9 failures %d '
          '(nw < srk/2 in %d); im <= srk failures %d; R678 bound failures %d; sharper bound exp(-q^3 im/14) failures %d'
          % (forms, f_ark, f_lem, f_greedy, f_nw2, f_im, f_r678, f_sharp))
    print('V3 forms with srk >= 3 and iw = 1 (F347): %d; iw of the diagonal: %d' % (iw1, iw(frozenset((i, i, i) for i in range(4)))))
    for q in worst: print('V3 min chat(%s) over the sample: %.3f at %s' % (q, worst[q][0], worst[q][1]))
    # V4: local search on three coordinates (27 entries), objective chat(1/2)
    cells = list(itertools.product(range(3), repeat=3))
    def obj(T, q=Fraction(1, 2)):
        tab = srk_table(T, 3)
        return chat(tab, 3, q)[0] if tab[(0, 1, 2)] else 9.0
    best = (9.0, None)
    for r in range(int(sys.argv[2]) if len(sys.argv) > 2 else 30):
        T = set(rand_form(3, rng.choice([0.1, 0.2, 0.4]), rng)); v = obj(frozenset(T)); improved = True
        while improved:
            improved = False
            for c in rng.sample(cells, len(cells)):
                T ^= {c}; v2 = obj(frozenset(T))
                if v2 < v - 1e-12: v = v2; improved = True
                else: T ^= {c}
        if v < best[0] - 1e-12: best = (v, sorted(T))
    tb = srk_table(frozenset(best[1]), 3)
    print('V4 local search on 3 coordinates: min chat(1/2) %.4f, srk %d, chat(1/3) %.4f, form %s' % (
        best[0], tb[(0, 1, 2)], chat(tb, 3, Fraction(1, 3))[0], best[1]))
    print('V4 closed form for a form on 3 coordinates of srk 3 whose proper restrictions vanish: q = 1/2: %.4f, q = 1/3: %.4f, q -> 0: %.4f'
          % (-math.log2(1 - 7 / 64) / (3 / 8), -math.log2(1 - 7 / 216) / (3 / 27), 7 / (24 * math.log(2))))
    # V5
    fails = 0; fam = 0
    for t in range(300):
        a, b, K = rng.randint(1, 4), rng.randint(1, 4), rng.randint(0, 4)
        rm = lambda: [rng.getrandbits(b) for _ in range(a)]
        F0 = rm() if t % 2 else [0] * a
        W = [rm() for _ in range(K)]
        form = lambda Mx, x, y: bin(([0] + [0])[0] ^ __import__('functools').reduce(lambda u, v: u ^ v, [Mx[i] for i in range(a) if x >> i & 1], 0) & y).count('1') % 2
        lhs = Fraction(0)
        for u in range(1 << K):
            F = [F0[i] ^ __import__('functools').reduce(lambda p, q: p ^ q, [W[k][i] for k in range(K) if u >> k & 1], 0) for i in range(a)]
            lhs += Fraction(1, 2 ** rank(F))
        lhs /= 2 ** K
        mid = Fraction(0); pr = Fraction(0)
        for x in range(1 << a):
            for y in range(1 << b):
                if all(form(Wk, x, y) == 0 for Wk in W):
                    pr += 1; mid += -1 if form(F0, x, y) else 1
        mid /= 2 ** (a + b); pr /= 2 ** (a + b); fam += 1
        if lhs != mid or mid > pr or (not any(F0) and mid != pr): fails += 1
    print('V5 AFFINE-EXP-MOMENT: %d families (a, b, K <= 4), identity, inequality, equality at F0 = 0: failures %d' % (fam, fails))

main()
