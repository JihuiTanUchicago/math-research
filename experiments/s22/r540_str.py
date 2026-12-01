"""Round 540: exact strength over F2 (polynomial ring, homogeneous G_i*H_i, deg >= 1) of the copy polynomial
F = sum T_abc x_a y_b z_c w_c versus slice rank sr(T) and partition rank prk(C_1(T)) (= sr by R094)."""
import itertools, random, sys, time
from collections import defaultdict
from pysat.solvers import Cadical153
from pysat.formula import IDPool
exec(open('r537_copy.py').read().split('\nS3 =')[0])
S3 = [((0,), (1, 2)), ((1,), (0, 2)), ((2,), (0, 1))]
def monos(N, d): return list(itertools.combinations_with_replacement(range(N), d))
def mul(u, v): return tuple(sorted(u + v))
def str_ok(F, N, D, degs):
    pool = IDPool(); cl = []; contrib = defaultdict(list)
    for i, e in enumerate(degs):
        U, V = monos(N, e), monos(N, D - e)
        for u in U:
            for v in V:
                g, h = pool.id(('G', i, u)), pool.id(('H', i, v)); p = pool.id(('p', i, u, v))
                cl.extend([[-p, g], [-p, h], [p, -g, -h]]); contrib[mul(u, v)].append(p)
    for m in monos(N, D):
        lits = contrib[m]; want = m in F
        if not lits:
            if want: return False
            continue
        cur = lits[0]
        for x in lits[1:]:
            y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
        cl.append([cur] if want else [-cur])
    s = Cadical153(bootstrap_with=cl); r = s.solve(); s.delete(); return r
def strength(F, N, D, smax):
    for s in range(1, smax + 1):
        for degs in itertools.combinations_with_replacement(range(1, D // 2 + 1), s):
            if str_ok(F, N, D, degs): return s, degs
    return None, None
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); trials = int(sys.argv[3]); t0 = time.time(); st = defaultdict(int); done = 0
while done < trials and time.time() - t0 < 500:
    T3 = {c for c in itertools.product(range(n), repeat=3) if rng.random() < 0.5}
    if not T3: continue
    sr, _ = rank(T3, 3, n, S3, n)
    # variables: x_a -> a, y_b -> n+b, z_c -> 2n+c, w_c -> 3n+c
    f3 = {tuple(sorted((a, n + b, 2 * n + c))) for a, b, c in T3}
    F4 = {tuple(sorted((a, n + b, 2 * n + c, 3 * n + c))) for a, b, c in T3}
    s3, _ = strength(f3, 3 * n, 3, sr); s4, dg = strength(F4, 4 * n, 4, sr)
    s3 = s3 if s3 is not None else f'>{sr-1}' ; done += 1
    st[(sr, s3, s4)] += 1
    if s4 != sr: print(f'DIFF sr {sr} str(cubic) {s3} str(copy) {s4} degs {dg} T3={sorted(T3)}', flush=True)
print(f'n={n}: {done} instances; (sr, str cubic, str copy) counts {sorted(st.items(), key=str)} ({time.time()-t0:.0f}s)')
