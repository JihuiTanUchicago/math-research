"""Positive control for so_test_gen with d = 4: on S = T + xuv with s(T) = 1 (2-pair decompositions exist), every (K, pi) for which the
fixed-form SAT finds a decomposition must pass SO."""
import random, itertools
import r488
from r487 import strength
from r498_linear import so_test_gen
r488.N = 9
rng = random.Random(11); k = 0; checked = 0; bad = 0
while k < 4:
    T = {sum(1 << i for i in c) for c in itertools.combinations(range(6), 3) if rng.random() < 0.4}
    s, _ = strength({frozenset(i for i in range(6) if m >> i & 1) for m in T}, 6)
    if s != 1: continue
    k += 1; S = T | {7 << 6}
    kill = [b for b in r488.subspaces(list(range(6)), 2) if r488.is_killer(T, b)[0]] + [b for b in r488.subspaces(list(range(6)), 3) if r488.is_killer(T, b)[0]]
    n = 0
    for K1 in kill:
        for K2 in ([[1 << 6]] if len(K1) == 3 else [[1 << 6, 1 << 7]]):
            K = sorted(r488.rref(K1 + K2)); Sy = r488.to_y(S, r488.coords(K))
            for bits in r488.fo_test(Sy, 4):
                r, dec, Ts = r488.fixed_test(Sy, bits, 10**6)
                if r == 'SAT':
                    checked += 1; ok = so_test_gen(Sy, bits, 4, 9); bad += (not ok); n += 1
            if n >= 10: break
        if n >= 10: break
print(f'SO d=4 control: {checked} (K, pi) with a true decomposition; SO wrongly excluded {bad}')
