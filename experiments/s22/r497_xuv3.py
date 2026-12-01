"""Round 497: independent cross-check of s(xuv + x'u'v' + x''u''v'') >= 3 (R088, orbit 357120 plus xuv) by plain SAT (no killer analysis).
Gauge: Sp(4) acts transitively enough to put a nonzero form into slot l_1 (phi != 0 since S != 0); Stab(S) = GL3^3 x| S3 has 3 orbits on
nonzero forms (support in 1, 2 or 3 blocks), reps x, x + x', x + x' + x''. Remaining forms free."""
import sys, time
import r487
from r487 import sat_decomp, check
S = {frozenset((0, 1, 2)), frozenset((3, 4, 5)), frozenset((6, 7, 8))}
rep = {'1': 1 << 0, '2': (1 << 0) | (1 << 3), '3': (1 << 0) | (1 << 3) | (1 << 6)}[sys.argv[1]]
budget = int(sys.argv[2])
def solve():
    return sat_decomp(S, 9, 2, budget, l1_fixed=rep)
t0 = time.time(); d = solve()
print(f'l1 orbit {sys.argv[1]}: 2 pairs for three disjoint xuv: {"SAT -> CONTRADICTION" if d else ("UNKNOWN" if r487.LAST_UNKNOWN else "UNSAT")} ({time.time()-t0:.1f}s)', flush=True)
