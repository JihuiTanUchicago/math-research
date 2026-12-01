"""Positive control for FO -> SO -> fixed-form SAT on a dim-6 killer: planted 3-pair decomposition with 6 independent forms.
A1 = B2 = P, A2 = B1 = Q, A3 = B3 = R makes (S) hold (PQ + QP = 0, R^2 = 0 in E over F2)."""
import random, itertools, time
import r488
from r488 import rref, mul_lin
from r493_fixed import so_test, fixed3
from r492_split6 import fo_solutions
r488.N = 12
NOSO = len(__import__("sys").argv) > 2
rng = random.Random(int(__import__('sys').argv[1]))
def rquad():
    return {(1 << a) | (1 << b) for a, b in itertools.combinations(range(12), 2) if rng.random() < 0.15}
for trial in range(4):
    while True:
        forms = [rng.randrange(1, 1 << 12) for _ in range(6)]
        if len(rref(forms)) == 6: break
    l1, m1, l2, m2, l3, m3 = forms
    P, Q, R = rquad(), rquad(), rquad()
    T = set()
    for f, q in ((l1, Q), (m1, P), (l2, P), (m2, Q), (l3, R), (m3, R)): T ^= mul_lin(q, f)
    K = sorted(rref(forms))
    Sy, sols, full = fo_solutions(T, K)
    t0 = time.time(); so_pass = full if NOSO else [b for b in full if so_test(Sy, b)]
    found = 'n/a'
    for b in so_pass:
        if fixed3(Sy, b) == 'SAT': found = 'SAT found'; break
    else:
        found = 'NOT FOUND (pipeline error)'
    print(f'control {trial}: |T|={len(T)} FO full-rank {len(full)}, SO pass {len(so_pass)}, fixed-form: {found} ({time.time()-t0:.1f}s)', flush=True)
