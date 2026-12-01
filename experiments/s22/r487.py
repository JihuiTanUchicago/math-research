"""Round 487: direct-sum additivity of a-strength over F2 (square-free algebra), exact SAT.
a T = sum_{k<=t} (a l_k + A_k)(a m_k + B_k)  <=>  (L) T = sum l_k B_k + m_k A_k,  (S) sum A_k B_k = 0,
all in the square-free algebra F2[v]/(v_i^2). Fresh encoder (pysat/CaDiCaL), independent of the archive solver."""
import itertools, random, sys, time
from pysat.solvers import Cadical153
from pysat.formula import IDPool

def sat_decomp(T, n, t, timeout_conf=None, form_vars=None, fixed_forms=None, l1_fixed=None):
    global LAST_UNKNOWN; LAST_UNKNOWN = False
    """T: set of frozenset cubic monomials. Returns decomposition or None."""
    pool = IDPool(); cl = []
    pairs = list(itertools.combinations(range(n), 2))
    L = [[pool.id(('l',k,i)) for i in range(n)] for k in range(t)]
    M = [[pool.id(('m',k,i)) for i in range(n)] for k in range(t)]
    A = [{p: pool.id(('A',k,p)) for p in pairs} for k in range(t)]
    B = [{p: pool.id(('B',k,p)) for p in pairs} for k in range(t)]
    def AND(a, b):
        v = pool.id(('and', a, b))
        if ('done', v) not in pool.obj2id:
            pool.id(('done', v)); cl.extend([[-v, a], [-v, b], [v, -a, -b]])
        return v
    def XOR_EQ(lits, rhs):
        if not lits:
            if rhs: cl.append([])
            return
        cur = lits[0]
        for x in lits[1:]:
            y = pool.id(('x', cur, x))
            cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
        cl.append([cur] if rhs else [-cur])
    for c in itertools.combinations(range(n), 3):
        lits = []
        for k in range(t):
            for i in c:
                p = tuple(sorted(set(c) - {i}))
                lits.append(AND(L[k][i], B[k][p])); lits.append(AND(M[k][i], A[k][p]))
        XOR_EQ(lits, frozenset(c) in T)
    for c in itertools.combinations(range(n), 4):
        lits = []
        for k in range(t):
            for p in itertools.combinations(c, 2):
                q = tuple(sorted(set(c) - set(p)))
                lits.append(AND(A[k][p], B[k][q]))
        XOR_EQ(lits, 0)
    if form_vars is not None:
        for k in range(t):
            for i in range(n):
                if i not in form_vars: cl.append([-L[k][i]]); cl.append([-M[k][i]])
    if l1_fixed is not None:
        for i in range(n): cl.append([L[0][i] if l1_fixed >> i & 1 else -L[0][i]])
    if fixed_forms is not None:  # fixed_forms[k] = (l_k bitmask, m_k bitmask)
        for k,(lf,mf) in enumerate(fixed_forms):
            for i in range(n):
                cl.append([L[k][i] if lf>>i&1 else -L[k][i]]); cl.append([M[k][i] if mf>>i&1 else -M[k][i]])
    s = Cadical153(bootstrap_with=cl)
    if timeout_conf:
        s.conf_budget(timeout_conf); ok = s.solve_limited()
        if ok is None: LAST_UNKNOWN = True; s.delete(); return None
    else:
        ok = s.solve()
    model = set(x for x in s.get_model() if x > 0) if ok else None
    s.delete()
    if not ok: return None
    get = lambda v: 1 if v in model else 0
    return ([[get(x) for x in row] for row in L], [[get(x) for x in row] for row in M],
            [{p: get(v) for p, v in A[k].items()} for k in range(t)], [{p: get(v) for p, v in B[k].items()} for k in range(t)])

def check(T, n, dec):
    Ls, Ms, As, Bs = dec; lin = {}; quart = {}
    def add(d, m): d[m] = d.get(m, 0) ^ 1
    for l, m, A, B in zip(Ls, Ms, As, Bs):
        for i in range(n):
            for p in A:
                if m[i] and A[p] and i not in p: add(lin, frozenset((i,) + p))
                if l[i] and B[p] and i not in p: add(lin, frozenset((i,) + p))
        for p in A:
            for q in B:
                if A[p] and B[q] and not set(p) & set(q): add(quart, frozenset(p + q))
    return {k for k, v in lin.items() if v} == set(T) and not any(quart.values())

def strength(T, n, tmax=6):
    for t in range(0, tmax + 1):
        if t == 0:
            if not T: return 0, None
            continue
        d = sat_decomp(T, n, t)
        if d is not None:
            assert check(T, n, d), 'decomposition failed verification'
            return t, d
    return None, None

def shift(T, off): return {frozenset(i + off for i in m) for m in T}
def det3(off):
    v, x, u = [off + i for i in range(3)], [off + 3 + i for i in range(3)], [off + 6 + i for i in range(3)]
    return {frozenset((v[a], x[b], u[c])) for a, b, c in itertools.permutations(range(3))}

BUDGET = 2000000
LAST_UNKNOWN = False
if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'calib':
        C5 = set()
        for e in range(5):  # x_e u_e u_{e+1}: x vars 0..4, u vars 5..9
            C5.add(frozenset((e, 5 + e, 5 + (e + 1) % 5)))
        for name, T, n, want in [('xuv', {frozenset((0,1,2))}, 3, 1), ('det3', det3(0), 9, 2),
                                 ('C5', C5, 10, 3), ('det3+xuv', det3(0) | {frozenset((9,10,11))}, 12, 3)]:
            t0 = time.time(); s, d = strength(T, n)
            print(f'{name}: s = {s} (archive value {want}) {"OK" if s == want else "MISMATCH"}  {time.time()-t0:.1f}s', flush=True)
    elif mode == 'random':
        n1, n2, dens, trials, seed = map(float, sys.argv[2:7]); n1, n2, trials, seed = int(n1), int(n2), int(trials), int(seed)
        rng = random.Random(seed)
        for tr in range(trials):
            cubes1 = [frozenset(c) for c in itertools.combinations(range(n1), 3)]
            cubes2 = [frozenset(c) for c in itertools.combinations(range(n2), 3)]
            T1 = {c for c in cubes1 if rng.random() < dens}; T2 = {c for c in cubes2 if rng.random() < dens}
            t0 = time.time()
            s1, _ = strength(T1, n1); s2, _ = strength(T2, n2)
            if s1 + s2 < 2: print(f'trial {tr}: trivial s1={s1} s2={s2}', flush=True); continue
            T = T1 | shift(T2, n1)
            # additivity test: is there a decomposition with s1+s2-1 pairs?
            sub = sat_decomp(T, n1 + n2, s1 + s2 - 1, BUDGET) if s1 + s2 >= 2 else None
            unk = LAST_UNKNOWN if s1 + s2 >= 2 else False
            if sub is not None: assert check(T, n1 + n2, sub)
            print(f'trial {tr}: |T1|={len(T1)} |T2|={len(T2)} s1={s1} s2={s2} s1+s2-1 pairs: {"SAT -> COUNTEREXAMPLE" if sub else ("UNKNOWN(budget)" if unk else "UNSAT")}  {time.time()-t0:.1f}s', flush=True)
            if sub: print('T1', sorted(map(sorted, T1)), 'T2', sorted(map(sorted, T2)), flush=True)
