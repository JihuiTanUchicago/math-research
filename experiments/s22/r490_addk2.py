"""Round 490: strength of every GL6(F2)-orbit representative of cubics in 6 variables, and ADD-K2 s(T+xuv) = s(T)+1 for each."""
import numpy as np, itertools, time
from r487 import strength, sat_decomp, check
from r488 import decide
reps, counts = np.load('r490_reps.npy')
mons = [sum(1 << i for i in c) for c in itertools.combinations(range(6), 3)]
import sys
only = set(map(int, sys.argv[1:]))
for r, c in zip(reps.tolist(), counts.tolist()):
    if only and c not in only: continue
    T = {mons[k] for k in range(20) if r >> k & 1}
    fs = lambda P: {frozenset(i for i in range(9) if m >> i & 1) for m in P}
    s, d = strength(fs(T), 6)
    S = T | {7 << 6}
    t0 = time.time()
    if s == 0:
        line = 'T=0: s(xuv)=1 trivially'
    else:
        lower = sat_decomp(fs(S), 9, s) if s == 1 else None   # s = 2: structured check only (plain SAT does not finish)
        if lower is not None: assert check(fs(S), 9, lower)
        line = f's(T+xuv) <= {s}? ' + ('plain SAT: ' + ('SAT -> COUNTEREXAMPLE' if lower else 'UNSAT') if s == 1 else '')
        if s == 2 and lower is None:
            res = decide(S, T)[0]; line += f' | structured r488 check of 2 pairs: {res}'
    print(f'orbit size {c:6d} |T|={len(T)} T={sorted(tuple(i for i in range(6) if m>>i&1) for m in T)} s(T)={s}: {line} ({time.time()-t0:.1f}s)', flush=True)
