"""Stronger SO5 control: planted rank-5 decompositions; for the TRUE hyperplane P = <l2,m2,l3,m3>, every FO5 solution pi for which the
fixed-form SAT (budget 1e6) finds a decomposition must pass SO5."""
import random, itertools
import r488
from r488 import rref, mul_lin
from r510_rank5 import fo5, sat5, N
from r511_so5 import so5_passes
r488.N = N
rng = random.Random(21); rq = lambda: {(1 << a) | (1 << b) for a, b in itertools.combinations(range(N), 2) if rng.random() < 0.15}
cert = passed = 0
for t in range(4):
    while True:
        F = [rng.randrange(1, 1 << N) for _ in range(5)]
        if len(rref(F)) == 5: break
    m1, l2, m2, l3, m3 = F; R1, R2, X = rq(), rq(), rq()
    T = mul_lin(R1, m1) ^ mul_lin(R2 ^ X, l2) ^ mul_lin(R1, m2) ^ mul_lin(R1, l3) ^ mul_lin(X, m3)
    K = sorted(rref(F)); P = sorted(rref([l2, m2, l3, m3]))
    mm, good = fo5(T, K, P)
    for bits in good:
        r = sat5(T, mm, P, bits, 10**6); print('  pi', bits, r, flush=True)
        if r == 'SAT':
            cert += 1; passed += so5_passes(T, mm, P, bits) is not False
    print(f'instance {t}: FO5 solutions on true P {len(good)}; certified {cert}, SO5 passed {passed}', flush=True)
print(f'SO5 control: {passed}/{cert} SAT-certified (P, pi) pass SO5')
