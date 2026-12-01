"""ADD-K2 on random 6-variable cubics T with s(T)=2: is s(T + xuv) = 3?  (t=2 on 9 variables, budgeted SAT)"""
import random, itertools, time, sys
import r487
from r487 import sat_decomp, strength, check
seed = int(sys.argv[1]); rng = random.Random(seed); done = 0
while done < int(sys.argv[2]):
    T = {frozenset(c) for c in itertools.combinations(range(6), 3) if rng.random() < 0.5}
    s, _ = strength(T, 6)
    if s != 2: continue
    S = T | {frozenset((6, 7, 8))}
    t0 = time.time(); d = sat_decomp(S, 9, 2, 3000000)
    if d is not None: assert check(S, 9, d)
    res = 'SAT -> COUNTEREXAMPLE' if d else ('UNKNOWN(budget)' if r487.LAST_UNKNOWN else 'UNSAT')
    print(f'seed {seed} #{done}: |T|={len(T)} s(T)=2, 2 pairs for T+xuv: {res}  {time.time()-t0:.1f}s', flush=True)
    if d: print(sorted(map(sorted, T)), flush=True)
    done += 1
