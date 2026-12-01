"""Positive control: planted rank-5 decomposition (A1)(a m1 + B1) + (a l2 + A2)(a m2 + B2) + (a l3 + A3)(a m3 + B3) with
A1 = R1, B1 = R2, A2 = R1, B2 = R2 + X, A3 = X, B3 = R1 ((S) = R1R2 + R1R2 + R1X + XR1 = 0). FO5 must keep the true (P, pi) and SAT find it."""
import random, itertools
import r488
from r488 import rref, mul_lin
from r510_rank5 import process, N
r488.N = N
rng = random.Random(4); rq = lambda: {(1 << a) | (1 << b) for a, b in itertools.combinations(range(N), 2) if rng.random() < 0.15}
found = 0
for t in range(3):
    while True:
        F = [rng.randrange(1, 1 << N) for _ in range(5)]
        if len(rref(F)) == 5: break
    m1, l2, m2, l3, m3 = F; R1, R2, X = rq(), rq(), rq()
    T = mul_lin(R1, m1) ^ mul_lin(R2 ^ X, l2) ^ mul_lin(R1, m2) ^ mul_lin(R1, l3) ^ mul_lin(X, m3)
    stats = dict(killers=1, fo5_excl=0, sat_calls=0, SAT=0, UNSAT=0, UNK=0)
    process(T, sorted(rref(F)), 10**5, stats); found += stats['SAT'] > 0
    print('control', t, stats, flush=True)
print(f'rank-5 control: {found}/3 planted decompositions found')
