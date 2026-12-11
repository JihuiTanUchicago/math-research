#!/usr/bin/env python3
"""Audit run 151 (R812, R813; MILESTONE_B Sections 640, 641). Independent of r1772_share.py, r1773_single.py.
A set of m distinct nonzero points of F2^r spanning F2^r, with a set of arcs p -> s among them, can only come from
directed cycles on R_2 of a normal form B on F2^r if the following system in the unknowns u[i,j,k] = coordinate k of
B(e_i, e_j), i < j, is solvable over F2:
  (A) B(p, s) = p for every arc p -> s;
  (I) f(B(p, e_m)) = 0 for every arc q -> p, every basis vector e_m and every functional f vanishing on p and q
      (im M_p = span(p, q), R807 (i)).
Configurations up to GL_r: the points in a fixed order, each one either the next basis vector or a combination of
the basis vectors already present, different from the earlier points (greedy basis; every configuration is
equivalent to exactly one of these).
  single L        : one directed L-cycle, all r < L          (R813)
  pair L1 L2      : two distinct directed cycles sharing at least one node, all r   (R812)
Pair patterns: the shared node is put at position 0 of both cycles (rotation); the other positions of the first
cycle are matched injectively to positions of the second, all partial matchings; identical cycles are skipped.
A final self-test builds true cycles (3-cycle, 4-cycle of known forms) and checks that their system IS solvable."""
import sys, itertools
def par(x): return bin(x).count('1') & 1
def configs(m):
    """all canonical sequences of m distinct nonzero vectors; yields (r, tuple)"""
    def rec(seq, r):
        if len(seq) == m: yield r, tuple(seq); return
        yield from rec(seq + [1 << r], r + 1)
        used = set(seq)
        for v in range(1, 1 << r):
            if v not in used: yield from rec(seq + [v], r)
    yield from rec([1], 1)
_ann = {}
def ann(r, p, q):
    key = (r, p, q)
    if key not in _ann:
        basis = []
        for f in range(1, 1 << r):
            if par(f & p) or par(f & q): continue
            g = f
            for b in basis: g = min(g, g ^ b)
            if g: basis.append(g)
        fs = [f for f in range(1, 1 << r) if not par(f & p) and not par(f & q)]
        # an explicit basis of the annihilator (dimension r - 2)
        out = []; red = []
        for f in fs:
            g = f
            for b in red: g = min(g, g ^ b)
            if g: red.append(g); out.append(f)
        assert len(out) == r - 2
        _ann[key] = out
    return _ann[key]
def consistent(r, pts, arcs):
    """pts: vectors; arcs: pairs of indices (a, b) meaning pts[a] -> pts[b]"""
    def var(i, j, k):
        if i > j: i, j = j, i
        return 1 << ((i * r + j) * r + k)
    def Bpe(p, m):          # coordinates of B(p, e_m): list over k of (mask, const)
        res = []
        for k in range(r):
            mask = 0
            for i in range(r):
                if i != m and (p >> i) & 1: mask ^= var(i, m, k)
            res.append((mask, (p >> m) & 1 if k == m else 0))
        return res
    piv = {}
    def add(mask, c):
        while mask:
            h = mask.bit_length() - 1
            if h in piv:
                pm, pc = piv[h]; mask ^= pm; c ^= pc
            else:
                piv[h] = (mask, c); return True
        return c == 0
    cache = {}
    def bp(p, m):
        if (p, m) not in cache: cache[(p, m)] = Bpe(p, m)
        return cache[(p, m)]
    for a, b in arcs:
        p, s = pts[a], pts[b]
        for k in range(r):
            mask, c = 0, (p >> k) & 1
            for m in range(r):
                if (s >> m) & 1:
                    mm, cc = bp(p, m)[k]; mask ^= mm; c ^= cc
            if not add(mask, c): return False
    for a, b in arcs:           # a -> b: im M_(pts[b]) inside span(pts[b], pts[a])
        q, p = pts[a], pts[b]
        for f in ann(r, p, q):
            for m in range(r):
                mask, c = 0, 0
                row = bp(p, m)
                for k in range(r):
                    if (f >> k) & 1: mask ^= row[k][0]; c ^= row[k][1]
                if not add(mask, c): return False
    return True
def single(L):
    arcs = [(i, (i + 1) % L) for i in range(L)]
    cnt = {}; ok = {}
    for r, pts in configs(L):
        if r == L: continue
        cnt[r] = cnt.get(r, 0) + 1
        if consistent(r, pts, arcs): ok[r] = ok.get(r, 0) + 1
    print('single cycle L = %d: ' % L + '; '.join('r = %d: %d configurations, %d consistent' % (r, cnt[r], ok.get(r, 0)) for r in sorted(cnt)), flush=True)
def pair(L1, L2):
    npat = 0; tot = 0; good = 0; big = 0
    rest1 = list(range(1, L1)); rest2 = list(range(1, L2))
    for s in range(0, min(L1, L2)):
        for sub in itertools.combinations(rest1, s):
            for img in itertools.permutations(rest2, s):
                lab2 = {0: 0}; lab2.update({j: i for i, j in zip(sub, img)})
                nxt = L1
                for j in range(L2):
                    if j not in lab2: lab2[j] = nxt; nxt += 1
                m = nxt
                arcs1 = {(i, (i + 1) % L1) for i in range(L1)}
                arcs2 = {(lab2[j], lab2[(j + 1) % L2]) for j in range(L2)}
                if arcs1 == arcs2: continue
                arcs = sorted(arcs1 | arcs2); npat += 1; n = 0; g = 0
                for r, pts in configs(m):
                    n += 1
                    if consistent(r, pts, arcs): g += 1
                tot += n; good += g; big = max(big, n)
    print('pair (%d, %d): %d sharing patterns, %d configurations in all (largest pattern %d), consistent: %d' % (L1, L2, npat, tot, big, good), flush=True)
def selftest():
    # true 3-cycle: points 4 -> 6 -> 5 -> 4 of the form 0:01, 0:02, 1:01 (F390 summand) in the basis (4, 6, 5)
    print('self-test: independent 3-cycle consistent:', consistent(3, (1, 2, 4), [(0, 1), (1, 2), (2, 0)]),
          '; independent 4-cycle consistent:', consistent(4, (1, 2, 4, 8), [(0, 1), (1, 2), (2, 3), (3, 0)]),
          '; two disjoint independent 3-cycles consistent:', consistent(6, (1, 2, 4, 8, 16, 32), [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3)]),
          '; opposite arcs consistent:', consistent(2, (1, 2), [(0, 1), (1, 0)]))
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'single':
        for L in a[1:]: single(int(L))
    elif a[0] == 'pair': pair(int(a[1]), int(a[2]))
    elif a[0] == "control": pass
    else: selftest()

def bruteforce_control(seed=151, trials=4000):
    """Validation of consistent(): for r = 3 and random point sets and random arc sets, compare with a direct search
    over all 512 normal forms of dimension 3 (conditions (A), (I) evaluated on the multiplication table)."""
    import random
    rng = random.Random(seed); r = 3; n = 8; forms = []
    for fm in range(512):
        bee = [[0]*3 for _ in range(3)]; q = 0
        for i in range(3):
            bee[i][i] = 1 << i
            for j in range(i + 1, 3): bee[i][j] = bee[j][i] = (fm >> (3*q)) & 7; q += 1
        B = [[0]*n for _ in range(n)]
        for x in range(n):
            for y in range(n):
                v = 0
                for i in range(3):
                    for j in range(3):
                        if (x >> i) & 1 and (y >> j) & 1: v ^= bee[i][j]
                B[x][y] = v
        forms.append(B)
    agree = 0; yes = 0
    for _ in range(trials):
        m = rng.randint(2, 5); pts = rng.sample(range(1, 8), m)
        arcs = [(a, b) for a in range(m) for b in range(m) if a != b and rng.random() < rng.choice([0.15, 0.3])]
        def holds(B):
            for a, b in arcs:
                p, s = pts[a], pts[b]
                if B[p][s] != p: return False
                span = {0, p, s, p ^ s}                # im M_s inside span(s, p)
                if any(B[s][e] not in span for e in range(n)): return False
            return True
        direct = any(holds(B) for B in forms); lin = consistent(r, pts, arcs)
        agree += direct == lin; yes += direct
    print('brute-force control (r = 3, %d random point and arc sets): agreement %d, solvable cases %d' % (trials, agree, yes))
if __name__ == '__main__' and sys.argv[1] == 'control': bruteforce_control()
