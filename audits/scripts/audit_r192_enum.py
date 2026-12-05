# Auditor script (run 34): independent enumeration for R192 (proofs/SEGRE_SUBRANK_CLAUDE.md, last section).
# Class: 8 cells, four a-values with two cells each (cell i has a = i // 2), every b- and c-value in at most two
# cells, no two cells agreeing in two coordinates, connected, tight (exact rational test), nu_ind = 2.
# Python 3 standard library only; does not use the author's scripts (which need pysat / numpy / scipy).
import itertools
from fractions import Fraction
def partitions(pts):                       # set partitions into blocks of size <= 2, no block inside an a-group
    if not pts: yield []; return
    a, rest = pts[0], pts[1:]
    for m in partitions(rest): yield [(a,)] + m
    for b in rest:
        if b // 2 == a // 2: continue
        for m in partitions([x for x in rest if x != b]): yield [(a, b)] + m
P = list(partitions(list(range(8))))
def lab(m):
    l = [0] * 8
    for i, blk in enumerate(sorted(m)):
        for x in blk: l[x] = i
    return l
L = [lab(m) for m in P]; pairs = [frozenset(b for b in m if len(b) == 2) for m in P]
def connected(Z):
    comp = list(range(8))
    def f(x):
        while comp[x] != x: x = comp[x]
        return x
    for i in range(8):
        for j in range(i):
            if any(Z[i][t] == Z[j][t] for t in range(3)): comp[f(i)] = f(j)
    return len({f(i) for i in range(8)}) == 1
def induced(Z, S):
    cs = [set(c[t] for c in S) for t in range(3)]
    return all(len(cs[t]) == len(S) for t in range(3)) and sum(1 for c in Z if all(c[t] in cs[t] for t in range(3))) == len(S)
def nu_ind(Z):
    best = 0
    for k in range(1, 5):
        if any(induced(Z, S) for S in itertools.combinations(Z, k)): best = k
    return best
def tight(Z):                              # exact: no difference x_(f,a) - x_(f,b) lies in the row space of the cell equations
    idx = {}
    for t in range(3):
        for v in sorted({c[t] for c in Z}): idx[(t, v)] = len(idx)
    n = len(idx); rows = []
    for c in Z:
        r = [Fraction(0)] * n
        for t in range(3): r[idx[(t, c[t])]] = Fraction(1)
        rows.append(r)
    piv = []; red = []                       # reduced row echelon basis
    for r in rows:
        r = r[:]
        for p, b in zip(piv, red):
            if r[p]: r = [x - r[p] * y for x, y in zip(r, b)]
        q = next((i for i, x in enumerate(r) if x), None)
        if q is None: continue
        r = [x / r[q] for x in r]
        red = [[x - b[q] * y for x, y in zip(b, r)] for b in red]; red.append(r); piv.append(q)
    def inspan(v):
        v = v[:]
        for p, b in zip(piv, red):
            if v[p]: v = [x - v[p] * y for x, y in zip(v, b)]
        return not any(v)
    for t in range(3):
        vs = sorted({c[t] for c in Z})
        for a, b in itertools.combinations(vs, 2):
            v = [Fraction(0)] * n; v[idx[(t, a)]] = 1; v[idx[(t, b)]] = -1
            if inspan(v): return False
    return True
def canon(Z):
    best = None
    for lp in itertools.permutations(range(3)):
        H = [tuple(c[lp[t]] for t in range(3)) for c in Z]
        vals = [sorted({c[t] for c in H}) for t in range(3)]
        for p0 in itertools.permutations(range(len(vals[0]))):
            m0 = dict(zip(vals[0], p0))
            for p1 in itertools.permutations(range(len(vals[1]))):
                m1 = dict(zip(vals[1], p1))
                # third leg: canonical relabeling by first appearance in the sorted list of (a, b) pairs
                H2 = sorted((m0[c[0]], m1[c[1]], c[2]) for c in H); m2 = {}
                for c in H2: m2.setdefault(c[2], len(m2))
                cand = tuple(sorted((x, y, m2[z]) for x, y, z in H2))
                if best is None or cand < best: best = cand
    return best
segre = [(r, 2 + s, 2 * r + s) for r in range(2) for s in range(2)] + [(2 + s, r, 2 * r + s) for r in range(2) for s in range(2)]
mm = [(r, s, 2 * r + s) for r in range(2) for s in range(2)] + [(2 + r, 2 + s, 2 * r + s) for r in range(2) for s in range(2)]
cs, cm = canon(segre), canon(mm)
stats = dict(pairs=0, linear=0, connected=0, nu2=0, tight_nu2=0, nu2_not_tight=0)
types = {}; shapes = {}
for i in range(len(P)):
    for j in range(len(P)):
        stats['pairs'] += 1
        if pairs[i] & pairs[j]: continue
        stats['linear'] += 1
        Z = [(x // 2, L[i][x], L[j][x]) for x in range(8)]
        if not connected(Z): continue
        stats['connected'] += 1
        if nu_ind(Z) != 2: continue
        stats['nu2'] += 1
        if not tight(Z): stats['nu2_not_tight'] += 1; continue
        stats['tight_nu2'] += 1
        nb, nc = len(set(L[i])), len(set(L[j])); shapes[(nb, nc)] = shapes.get((nb, nc), 0) + 1
        if (nb, nc) == (4, 4):
            c = canon(Z); types[c] = types.get(c, 0) + 1
print('partitions per leg:', len(P)); print(stats); print('value counts (b, c) of the survivors:', shapes)
for c, n in types.items(): print(n, 'labeled supports of type', 'SEGRE' if c == cs else '<2,2,2>' if c == cm else 'OTHER', c)
