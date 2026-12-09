"""Audit run 139 (2026-12-09): R706 (closed form of T(e(lt x_S/2^(j+1)))) and R707 (vanishing on (ker l)^4,
equivariance, partition rank <= 4).  Independent code: value tables mod 16 and iterated differences only.
Standard library.  Usage: python3 audit_r1665_r1666_slice.py   (about 20 s)"""
import itertools, random
rng = random.Random(1390)
par = lambda v: bin(v).count('1') & 1
def T(tab, hs, N):
    """fourth difference of a table of numerators mod 16; returns 0/1 (value 0 or 8) or None if not constant / not in {0,8}"""
    t = tab
    for h in hs: t = [(t[x ^ h] - t[x]) % 16 for x in range(1 << N)]
    return {0: 0, 8: 1}.get(t[0]) if all(v == t[0] for v in t) else None
def mono(S, x): return int(all(x >> i & 1 for i in S))

# A. R706 (i): all S, j, all l with |L| <= N, all unit index quadruples
for N in (4, 5):
    bad = 0; n = 0
    for j in (0, 1, 2):
        for S in itertools.combinations(range(N), 3 - j):
            for l in range(1, 1 << N):
                tab = [(par(l & x) * mono(S, x) * (16 >> (j + 1))) % 16 for x in range(1 << N)]
                L1 = [i for i in range(N) if l >> i & 1 and i not in S]
                allowed = {frozenset(S) | frozenset(U) for r in range(1, j + 2) for U in itertools.combinations(L1, r)}
                idxs = itertools.combinations_with_replacement(range(N), 4) if N == 4 else [tuple(sorted(rng.randrange(N) for _ in range(4))) for _ in range(12)]
                for idx in idxs:
                    v = T(tab, [1 << i for i in idx], N); n += 1
                    bad += v != int(frozenset(idx) in allowed)
    print('A: R706 (i), N = %d: all S, j, all nonzero l; entries %d, mismatches %d' % (N, n, bad))

# B. R707 (ii), (i): random non-classical cubic P3 (all monomials c x_S / 2^k, |S| + k - 1 <= 3), all l
def rand_p3(N):
    tab = [0] * (1 << N)
    for k in (1, 2, 3, 4):
        for s in range(0, 5 - k):
            for S in itertools.combinations(range(N), s):
                c = rng.randrange(16)
                for x in range(1 << N):
                    if mono(S, x): tab[x] = (tab[x] + c * (16 >> k)) % 16
    return tab
for N, trials, samp in ((4, 6, None), (5, 3, 300)):
    bad = 0; n = 0; nonzero_outside = 0
    for _ in range(trials):
        p3 = rand_p3(N)
        for l in range(1, 1 << N):
            tab = [(par(l & x) * p3[x]) % 16 for x in range(1 << N)]
            ker = [x for x in range(1 << N) if not par(l & x)]
            quads = itertools.combinations_with_replacement(ker[1:], 4) if samp is None else [[rng.choice(ker) for _ in range(4)] for _ in range(samp)]
            for hs in quads:
                v = T(tab, hs, N); n += 1; bad += v != 0
            # control: T is not identically zero in general
            w = next(x for x in range(1 << N) if par(l & x))
            for _ in range(20):
                hs = [w] + [rng.randrange(1 << N) for _ in range(3)]
                nonzero_outside += T(tab, hs, N) == 1
    print('B: R707 (ii), N = %d: quadruples in (ker l)^4 tested %d, nonzero or non-constant %d; control: nonzero values with one direction outside ker l: %d' % (N, n, bad, nonzero_outside))

# C. R707 (i) equivariance and (iii) decomposition T = sum_i l(h_i) F_i with F_i built from a complement vector w
def rand_gl(N):
    while True:
        rows = [rng.randrange(1, 1 << N) for _ in range(N)]
        b = []
        for r in rows:
            for y in b: r = min(r, r ^ y)
            if r: b.append(r)
        if len(b) == N: return rows
def app(M, x): return sum(par(M[i] & x) << i for i in range(len(M)))
N = 4; bad = 0; n = 0
for _ in range(6):
    p3 = rand_p3(N); l = rng.randrange(1, 1 << N); M = rand_gl(N)
    tab = [(par(l & x) * p3[x]) % 16 for x in range(1 << N)]
    tabM = [tab[app(M, x)] for x in range(1 << N)]
    for _ in range(300):
        hs = [rng.randrange(1 << N) for _ in range(4)]
        n += 1; bad += T(tabM, hs, N) != T(tab, [app(M, h) for h in hs], N)
print('C: R707 (i) equivariance, N = 4: %d tests, mismatches %d' % (n, bad))
bad = 0; n = 0
for _ in range(6):
    p3 = rand_p3(N); l = rng.randrange(1, 1 << N)
    tab = [(par(l & x) * p3[x]) % 16 for x in range(1 << N)]
    w = next(x for x in range(1 << N) if par(l & x))
    proj = lambda h: h ^ (w if par(l & h) else 0)          # h = v + l(h) w, v in ker l
    for _ in range(300):
        hs = [rng.randrange(1 << N) for _ in range(4)]
        tot = 0
        for i in range(4):                                  # F_i: w at position i, projections before i, full h after i
            if par(l & hs[i]):
                args = [proj(hs[t]) for t in range(i)] + [w] + hs[i + 1:]
                tot ^= T(tab, args, N)
        n += 1; bad += tot != T(tab, hs, N)
print('C: R707 (iii) T = sum_i l(h_i) F_i (explicit F_i), N = 4: %d tests, mismatches %d' % (n, bad))
