"""Round 524: (1) padding layout for R093 (d > kr + 1): monomial i gets the fresh block {B + p*(m-1-i) + j : j < p} above all other indices
(block of i below block of i' when i > i'); antichain check. (2) mirror construction for d = 2k (r = 2, k >= 2): copy t of vertex j at
t*n + j (t even) or t*n + (n-1-j) (t odd), no extra variable; antichain check and exact S_{d-k,1^k} over F2 for k = 3, d = 6 on tiny graphs."""
import itertools, random
from pysat.solvers import Cadical153
from pysat.formula import IDPool
def leq(b, a): return all(x <= y for x, y in zip(sorted(b), sorted(a)))
def anti(F): return all(not (b != a and leq(b, a)) for a in F for b in F)
def padded(sets, n, k, p):
    sets = sorted(sets); m = len(sets); B = k * n
    return [tuple(sorted([t * n + j for t in range(k) for j in S] + [B + p * (m - 1 - i) + j for j in range(p)])) for i, S in enumerate(sets)]
def mirror(E, n, k):
    return [tuple(sorted([t * n + (j if t % 2 == 0 else n - 1 - j) for t in range(k) for j in e])) for e in E]
rng = random.Random(3); a1 = a2 = 0
for _ in range(300):
    n = rng.randint(3, 7); k = rng.randint(1, 3); r = rng.randint(2, 3); p = rng.randint(1, 3)
    sets = list({tuple(sorted(rng.sample(range(n), r))) for _ in range(rng.randint(2, 7))})
    a1 += anti(padded(sets, n, k, p))
    E = list({tuple(sorted(rng.sample(range(n), 2))) for _ in range(rng.randint(2, 7))}); a2 += anti(mirror(E, n, max(k, 2)))
print(f'(1) padded antichain {a1}/300; (2) mirror antichain {a2}/300', flush=True)
def kslice_ok(f, q, d, k, s):
    pool = IDPool(); cl = []
    Gm = list(itertools.combinations_with_replacement(range(q), d - k))
    L = [[[pool.id(('l', i, c, x)) for x in range(q)] for c in range(k)] for i in range(s)]
    G = [{mm: pool.id(('g', i, mm)) for mm in Gm} for i in range(s)]
    def AND(*xs):
        v = pool.id(('and',) + xs); cl.append([v] + [-x for x in xs]); cl.extend([[-v, x] for x in xs]); return v
    def XOR_EQ(lits, rhs):
        if not lits:
            if rhs: cl.append([])
            return
        cur = lits[0]
        for x in lits[1:]:
            y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
        cl.append([cur] if rhs else [-cur])
    for mono in itertools.combinations_with_replacement(range(q), d):
        lits = []
        for i in range(s):
            seen = set()
            for pos in itertools.permutations(range(d), k):
                xs = tuple(mono[p] for p in pos); rest = tuple(sorted(mono[r] for r in range(d) if r not in pos))
                if (xs, rest) in seen: continue
                seen.add((xs, rest)); lits.append(AND(*[L[i][c][xs[c]] for c in range(k)], G[i][rest]))
        XOR_EQ(lits, 1 if mono in f else 0)
    sv = Cadical153(bootstrap_with=cl); r = sv.solve(); sv.delete(); return r
def vc(E, n):
    for c in range(n + 1):
        for C in itertools.combinations(range(n), c):
            if all(set(e) & set(C) for e in E): return c
for E in ([(0, 1), (1, 2)], [(0, 1), (0, 2), (1, 2)]):
    n = 3; k = 3; f = set(mirror(E, n, k))
    s = next(t for t in range(4) if kslice_ok(f, k * n, 2 * k, k, t))
    print(f'(2) mirror k=3, d=6, G={E}: vc = {vc(E, n)}, S_(3,1,1,1) over F2 = {s} {"OK" if s == vc(E, n) else "MISMATCH"}', flush=True)
