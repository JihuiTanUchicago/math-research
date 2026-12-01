"""Positive control: on S = T + xuv with s(T) = 1, lambda(T) = 2, every rank-3 slot choice where the fixed-form SAT finds a 2-pair
decomposition must pass SO3."""
import random, itertools
import r488
from r487 import strength
from r499_so3 import so3_passes
r488.N = 9
rng = random.Random(5); k = 0; checked = bad = und = 0
while k < 4:
    T = {sum(1 << i for i in c) for c in itertools.combinations(range(6), 3) if rng.random() < 0.4}
    s, _ = strength({frozenset(i for i in range(6) if m >> i & 1) for m in T}, 6)
    if s != 1: continue
    if next(d for d in range(1, 7) if any(r488.is_killer(T, b)[0] for b in r488.subspaces(list(range(6)), d))) != 2: continue
    k += 1; S = T | {7 << 6}
    for K1 in [b for b in r488.subspaces(list(range(6)), 2) if r488.is_killer(T, b)[0]]:
        K = sorted(r488.rref(K1 + [1 << 6]))
        for slots in r488.forms_for_rank(K):
            r, dec, Ts = r488.fixed_v(S, slots, 200000)
            if r == 'SAT':
                checked += 1; p = so3_passes(S, slots)
                if p is None: und += 1
                elif not p: bad += 1
    print(f"after T #{k}: checked {checked} bad {bad} und {und}", flush=True)
print(f"SO3 control: {checked} rank-3 slot choices with a true decomposition; SO3 wrongly excluded {bad}; undecided {und}")
