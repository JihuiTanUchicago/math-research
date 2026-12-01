"""Round 521: self-audit of R092. (a) Gale-antichain checks of the BKW supports (Lemma 9 with lexicographic ordering, Lemma 10, and the
d >= 5 padding with fresh per-edge variables); (b) exact two-slice strength S_{2,1,1} over F2 (formal polynomials) of Lemma-10 instances vs
vertex cover; (c) negative control: a non-antichain support where the hitting-set bound fails."""
import itertools, random, sys
from pysat.solvers import Cadical153
from pysat.formula import IDPool
def leq(b, a): return all(x <= y for x, y in zip(sorted(b), sorted(a)))
def antichain(F): return all(not (b != a and leq(b, a)) for a in F for b in F)
rng = random.Random(1)
ok9 = ok10 = okp = 0
for t in range(300):
    n = rng.randint(4, 8); k = rng.randint(2, 4); m = rng.randint(2, 8)
    sets = list({tuple(sorted(rng.sample(range(n), k))) for _ in range(m)}); sets.sort()
    q = n + len(sets)
    ok9 += antichain([tuple(sorted(set(S) | {q - 1 - i})) for i, S in enumerate(sets)])
    E = list({tuple(sorted(rng.sample(range(n), 2))) for _ in range(m)}); q = 2 * n
    F10 = [(u, v, q - 1 - u, q - 1 - v) for u, v in E]; ok10 += antichain(F10)
    pad = 3; Fp = [mono + tuple(q + pad * i + j for j in range(pad)) for i, mono in enumerate(F10)]; okp += antichain(Fp)
print(f'(a) antichain: Lemma 9 {ok9}/300, Lemma 10 {ok10}/300, padded (d = 7) {okp}/300', flush=True)
def two_slice_ok(f, q, s):
    pool = IDPool(); cl = []
    Q2 = [(j, l) for j in range(q) for l in range(j, q)]
    Al = [[pool.id(('a', k, x)) for x in range(q)] for k in range(s)]
    Be = [[pool.id(('b', k, x)) for x in range(q)] for k in range(s)]
    G = [{mm: pool.id(('g', k, mm)) for mm in Q2} for k in range(s)]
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
    for mono in itertools.combinations_with_replacement(range(q), 4):
        lits = []
        for k in range(s):
            seen = set()
            for i, j in itertools.permutations(range(4), 2):
                x, y = mono[i], mono[j]
                rest = [mono[r] for r in range(4) if r not in (i, j)]
                key = (x, y, tuple(sorted(rest)))
                if key in seen: continue
                seen.add(key); lits.append(AND(Al[k][x], Be[k][y], G[k][tuple(sorted(rest))]))
        XOR_EQ(lits, 1 if mono in f else 0)
    sv = Cadical153(bootstrap_with=cl); r = sv.solve(); sv.delete(); return r
def vc(E, n):
    for k in range(n + 1):
        for C in itertools.combinations(range(n), k):
            if all(u in C or v in C for u, v in E): return k
res = []
for t in range(5):
    n = 4; E = list({tuple(sorted(rng.sample(range(n), 2))) for _ in range(rng.randint(2, 5))}); q = 2 * n
    f = {tuple(sorted((u, v, q - 1 - u, q - 1 - v))) for u, v in E}
    s = next(t2 for t2 in range(0, 5) if two_slice_ok(f, q, t2))
    res.append((E, vc(E, n), s)); print(f'(b) G = {E}: vc = {vc(E, n)}, S_(2,1,1) over F2 = {s} {"OK" if s == vc(E, n) else "MISMATCH"}', flush=True)
