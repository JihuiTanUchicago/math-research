"""Round 537b: copy construction. For a 3-tensor T3 over F2 with slice rank sr, form T4 = sum T_abc x_a y_b z_c w_c.
Compare sr(T3) with prk(T4) (exact SAT). If prk(T4) = sr(T3) always, partition rank (d=4) inherits NP-hardness of slice rank (Blaeser et al.)."""
import itertools, random, sys, time
from pysat.solvers import Cadical153
from pysat.formula import IDPool
def ok_gen(T, k, n, types):
    pool = IDPool(); cl = []; P = []
    for t, (S1, S2) in enumerate(types):
        A = {i: pool.id(('A', t, i)) for i in itertools.product(range(n), repeat=len(S1))}
        B = {i: pool.id(('B', t, i)) for i in itertools.product(range(n), repeat=len(S2))}
        P.append((S1, S2, A, B))
    for c in itertools.product(range(n), repeat=k):
        lits = []
        for S1, S2, A, B in P:
            x, y = A[tuple(c[i] for i in S1)], B[tuple(c[i] for i in S2)]
            v = pool.id(('and', x, y)); cl.extend([[-v, x], [-v, y], [v, -x, -y]]); lits.append(v)
        cur = lits[0]
        for x in lits[1:]:
            y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
        cl.append([cur] if c in T else [-cur])
    s = Cadical153(bootstrap_with=cl); r = s.solve(); s.delete(); return r
def rank(T, k, n, splits, smax):
    for s in range(0 if not T else 1, smax + 1):
        if s == 0: return 0, ()
        for ty in itertools.combinations_with_replacement(range(len(splits)), s):
            if ok_gen(T, k, n, [splits[t] for t in ty]): return s, ty
    return None, None
S3 = [((0,), (1, 2)), ((1,), (0, 2)), ((2,), (0, 1))]
S4 = [((0,), (1, 2, 3)), ((1,), (0, 2, 3)), ((2,), (0, 1, 3)), ((3,), (0, 1, 2)), ((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); trials = int(sys.argv[3]); t0 = time.time(); done = bad = 0; st = {}
while done < trials and time.time() - t0 < 520:
    T3 = {c for c in itertools.product(range(n), repeat=3) if rng.random() < float(sys.argv[4])}
    if not T3: continue
    sr, ty3 = rank(T3, 3, n, S3, n)
    T4 = {(a, b, c, c) for a, b, c in T3}
    pr, ty4 = rank(T4, 4, n, S4, sr)
    done += 1; st[(sr, pr)] = st.get((sr, pr), 0) + 1
    if pr != sr: bad += 1; print(f'MISMATCH sr {sr} prk(copy) {pr} types {ty4} T3={sorted(T3)}', flush=True)
print(f'n={n}: {done} instances, mismatches {bad}; (sr, prk) counts {sorted(st.items())} ({time.time()-t0:.0f}s)')
