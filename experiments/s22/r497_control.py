"""Round 497: positive control for the non-split (zero-reduction) killer path of r488.decide: only non-split 4-dim superspaces of
K1 + <x> are kept; search random S = T + xuv with s(T) = 1 and lambda(T) = 2 for a 2-pair decomposition found there."""
import random, itertools, time
import r488
from r487 import strength
r488.N = 9; r488.ONLY_NONSPLIT = True
rng = random.Random(5); k = 0
while k < 6:
    T = {sum(1 << i for i in c) for c in itertools.combinations(range(6), 3) if rng.random() < 0.4}
    s, _ = strength({frozenset(i for i in range(6) if m >> i & 1) for m in T}, 6)
    if s != 1: continue
    lam = next(d for d in range(1, 7) if any(r488.is_killer(T, b)[0] for b in r488.subspaces(list(range(6)), d)))
    if lam != 2: continue
    k += 1; t0 = time.time()
    res, _, st = r488.decide(T | {7 << 6}, T)
    print(f'NON-SPLIT-ONLY control #{k}: s(T)=1 lambda=2, 2 pairs for T+xuv on non-split killers only: {res} k4={st["k4"]} ({time.time()-t0:.1f}s)', flush=True)
