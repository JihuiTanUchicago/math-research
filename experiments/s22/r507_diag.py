"""Round 507: case (ii) with c = 6 (a = b = 0): diagonal graph killers K = {v + theta(v)} with theta an isomorphism T1 -> T2. For T1 = T2 = T
(same representative) all such K form ONE orbit under Stab(T) x Stab(T) (theta -> g2 theta g1^{-1}), represented by theta = id, i.e.
K = <x_i + y_i>. For A+B there is none (A, B not isomorphic). FO -> SO -> fixed-form SAT on that K (both orientations are equal here)."""
import time
from r488 import rref, is_killer
import r488
from r492_split6 import fo_solutions, Tb
from r493_fixed import so_test, fixed3
for name in ('166656', '357120'):
    S = Tb[name] | {m << 6 for m in Tb[name]}
    K = sorted(rref([(1 << i) | (1 << (6 + i)) for i in range(6)]))
    r488.N = 12; assert is_killer(S, K)[0]
    t0 = time.time(); Sy, sols, full = fo_solutions(S, K)
    sp = [x for x in full if so_test(Sy, x)]
    res = {'UNSAT': 0, 'UNK': 0, 'SAT': 0}
    for x in sp:
        r = fixed3(Sy, x, 10**6); res[r] += 1
        if r == 'SAT': break
    print(f'{name}+{name} diagonal killer: FO solutions {len(sols)}, full rank {len(full)}, SO pass {len(sp)}, SAT {res} ({time.time()-t0:.0f}s)', flush=True)
