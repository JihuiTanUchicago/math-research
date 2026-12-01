"""Round 520: check S_{d-1,1}(f) = hs(supp f) over F_2 (formal polynomials, squares allowed in the g_i) for the Brand-Kaski-Wang
hitting-set construction with d = 3: f = sum_i X^{S_i'}, S_i' = S_i + {q+1-i}, sets in a linear extension of Gale order (antichain).
Exact S_{2,1} by SAT: f = sum_{k<=s} l_k g_k, l_k linear, g_k quadratic (all monomials x_j x_l, j <= l)."""
import itertools, random, sys
from pysat.solvers import Cadical153
from pysat.formula import IDPool
def slice_ok(f, q, s):
    pool = IDPool(); cl = []
    Q2 = [(j, l) for j in range(q) for l in range(j, q)]
    L = [[pool.id(('l', k, x)) for x in range(q)] for k in range(s)]
    G = [{m: pool.id(('g', k, m)) for m in Q2} for k in range(s)]
    def AND(x, y):
        v = pool.id(('and', x, y)); cl.extend([[-v, x], [-v, y], [v, -x, -y]]); return v
    def XOR_EQ(lits, rhs):
        if not lits:
            if rhs: cl.append([])
            return
        cur = lits[0]
        for x in lits[1:]:
            y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
        cl.append([cur] if rhs else [-cur])
    for mono in itertools.combinations_with_replacement(range(q), 3):
        lits = []
        for k in range(s):
            for pos in set(range(3)):
                x = mono[pos]; rest = tuple(sorted(mono[:pos] + mono[pos + 1:]))
                # each distinct factorization x * rest counted once per distinct x value
            for x in set(mono):
                rest = list(mono); rest.remove(x); rest = tuple(sorted(rest))
                lits.append(AND(L[k][x], G[k][rest]))
        XOR_EQ(lits, 1 if mono in f else 0)
    sv = Cadical153(bootstrap_with=cl); ok = sv.solve(); sv.delete(); return ok
def hs(sets, n):
    for k in range(0, n + 1):
        for H in itertools.combinations(range(n), k):
            if all(set(H) & S for S in sets): return k
def gale_key(S):  # sort sets so that the augmented family is an antichain (BKW: linear extension of Gale order)
    return tuple(sorted(S))
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
for trial in range(6):
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 5; m = rng.randint(3, 5)
    sets = []
    while len(sets) < m:
        S = frozenset(rng.sample(range(n), 2))
        if S not in sets: sets.append(S)
    sets.sort(key=gale_key)
    q = n + m
    aug = [tuple(sorted(set(S) | {q - 1 - i})) for i, S in enumerate(sets)]   # 0-indexed version of q+1-i
    f = set(aug)
    h = hs([set(S) for S in sets], n); ha = hs([set(a) for a in aug], q)
    s = next(t for t in range(0, 6) if slice_ok(f, q, t))
    print(f'trial {trial}: sets {[sorted(S) for S in sets]}: hs(original) = {h}, hs(augmented) = {ha}, S_(2,1)(f) over F2 = {s} {"OK" if s == h else "MISMATCH"}', flush=True)
