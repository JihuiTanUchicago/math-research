"""Round 523: k-slice strength S_{d-k,1^k} on the construction M_i = copy_0(S_i) u ... u copy_{k-1}(S_i) u {z_i}
(copy_t(j) = t*n + j, z_i = Q - 1 - i, sets listed lexicographically). Claim: S_{d-k,1^k}(f) = hs(original) over every field.
Checks: antichain (random), and exact S_{d-2,1,1} over F2 by SAT for k = 2, sets of size 2 (d = 5), tiny graphs."""
import itertools, random, sys
from pysat.solvers import Cadical153
from pysat.formula import IDPool
def leq(b, a): return all(x <= y for x, y in zip(sorted(b), sorted(a)))
def build(sets, n, k):
    sets = sorted(sets); Q = k * n + len(sets)
    return [tuple(sorted([t * n + j for t in range(k) for j in S] + [Q - 1 - i])) for i, S in enumerate(sets)], Q
rng = random.Random(2); okA = 0
for t in range(300):
    n = rng.randint(3, 7); k = rng.randint(1, 3); r = rng.randint(2, 3)
    sets = list({tuple(sorted(rng.sample(range(n), r))) for _ in range(rng.randint(2, 7))})
    F, Q = build(sets, n, k)
    okA += all(not (b != a and leq(b, a)) for a in F for b in F)
print(f'antichain check: {okA}/300', flush=True)
def kslice_ok(f, q, d, s):     # f = sum_{i<=s} alpha_i beta_i g_i, deg g = d - 2 (formal, F2)
    pool = IDPool(); cl = []
    Gm = list(itertools.combinations_with_replacement(range(q), d - 2))
    A = [[pool.id(('a', i, x)) for x in range(q)] for i in range(s)]
    B = [[pool.id(('b', i, x)) for x in range(q)] for i in range(s)]
    G = [{m: pool.id(('g', i, m)) for m in Gm} for i in range(s)]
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
            for p1, p2 in itertools.permutations(range(d), 2):
                x, y = mono[p1], mono[p2]; rest = tuple(sorted(mono[r] for r in range(d) if r not in (p1, p2)))
                if (x, y, rest) in seen: continue
                seen.add((x, y, rest)); lits.append(AND(A[i][x], B[i][y], G[i][rest]))
        XOR_EQ(lits, 1 if mono in f else 0)
    sv = Cadical153(bootstrap_with=cl); r = sv.solve(); sv.delete(); return r
def vc(E, n):
    for c in range(n + 1):
        for C in itertools.combinations(range(n), c):
            if all(set(e) & set(C) for e in E): return c
for G in ([(0, 1), (1, 2)], [(0, 1), (0, 2), (1, 2)], [(0, 1)]):
    n = 3; F, Q = build(G, n, 2); f = set(F)
    s = next(t for t in range(4) if kslice_ok(f, Q, 5, t))
    print(f'k=2, d=5, G={G}: vc = {vc(G, n)}, S_(3,1,1) over F2 = {s} {"OK" if s == vc(G, n) else "MISMATCH"}', flush=True)
