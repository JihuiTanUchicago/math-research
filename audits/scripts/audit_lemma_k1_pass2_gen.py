# Second AI audit, pass 2 of proofs/LEMMA_K1_CLAUDE.md (run 297): generator for an exact test of K1 at d = 4 over F_2.
# Random supports: 4 groups (first coordinate), 1 or 2 cells each, second and third coordinates in {0..3},
# linear (positions distinct, cells of a group differ in both coordinates), degree two, tight (exact rational
# test: the solution space of u1(g) + u2(v) + u3(w) = 0 on the cells separates every pair of values of each
# coordinate that occurs).  Output: one line per support: nu_ind, number of cells, cells.
# Usage: python3 audit_lemma_k1_pass2_gen.py SEED COUNT_LOW COUNT_CTRL > supports.txt
#   COUNT_LOW supports with nu_ind <= 2 (the K1 class), COUNT_CTRL controls with nu_ind = 3.
import random, sys, itertools
from fractions import Fraction
seed, nlow, nctrl = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
random.seed(seed)
def nullspace(rows, n):
    rows = [[Fraction(x) for x in r] for r in rows]; piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]; inv = 1 / rows[r][c]; rows[r] = [x * inv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]; rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]; basis = []
    for f in free:
        v = [Fraction(0)] * n; v[f] = Fraction(1)
        for i, c in enumerate(piv): v[c] = -rows[i][f]
        basis.append(v)
    return basis
def tight(cells):
    rows = []
    for g, v, w in cells:
        r = [0] * 12; r[g] = 1; r[4 + v] = 1; r[8 + w] = 1; rows.append(r)
    ns = nullspace(rows, 12)
    for a in range(3):
        used = sorted({c[a] for c in cells})
        for x, y in itertools.combinations(used, 2):
            if all(b[4 * a + x] == b[4 * a + y] for b in ns): return False
    return True
def nu_ind(cells):
    best = 1
    for k in (2, 3, 4):
        found = False
        for S in itertools.combinations(cells, k):
            if any(len({c[a] for c in S}) < k for a in range(3)): continue
            vals = [{c[a] for c in S} for a in range(3)]
            if any(y not in S and all(y[a] in vals[a] for a in range(3)) for y in cells): continue
            found = True; break
        if not found: break
        best = k
    return best
low = ctrl = tried = ntight = 0; seen = set(); hist = {}
while low < nlow or ctrl < nctrl:
    tried += 1; cells = []; ok = True
    for g in range(4):
        k = 2 if random.random() < 0.85 else 1
        ps = random.sample(range(16), k)
        if k == 2 and (ps[0] // 4 == ps[1] // 4 or ps[0] % 4 == ps[1] % 4): ok = False; break
        cells += [(g, p // 4, p % 4) for p in ps]
    if not ok: continue
    if len({(v, w) for _, v, w in cells}) < len(cells): continue
    if any(sum(1 for c in cells if c[a] == x) > 2 for a in (1, 2) for x in range(4)): continue
    key = tuple(sorted(cells))
    if key in seen: continue
    seen.add(key)
    nu = nu_ind(cells)
    if nu == 4 or (nu == 3 and ctrl >= nctrl) or (nu <= 2 and low >= nlow): continue
    if not tight(cells): continue
    ntight += 1; hist[nu] = hist.get(nu, 0) + 1
    if nu <= 2: low += 1
    else: ctrl += 1
    print(nu, len(cells), ' '.join('%d %d %d' % c for c in cells))
sys.stderr.write('tried %d  distinct kept by nu_ind: %s\n' % (tried, sorted(hist.items())))
