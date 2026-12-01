"""Round 504: FO -> SO -> fixed-form SAT on the orbit representatives of A+A shape (2,2) superspaces (r504_AA22_reps.json).
Budget 1e6 conflicts; on budget-out retry with the blocks swapped (equivalent instance, different encoding order)."""
import json, sys, time
from r488 import rref
from r492_split6 import fo_solutions, Tb
from r493_fixed import so_test, fixed3
reps_ = json.load(open('r504_AA22_reps.json'))
S = Tb['166656'] | {m << 6 for m in Tb['166656']}
def is_split(K):
    low = [v for v in range(1, 64) if len(rref(K + [v])) == len(K)]
    high = [v << 6 for v in range(1, 64) if len(rref(K + [v << 6])) == len(K)]
    return len(rref(low + high)) == 6
swap = lambda v: (v >> 6) | ((v & 63) << 6)
for K in reps_:
    t0 = time.time()
    if is_split(K): print(K, 'split (covered by rounds 492-495)', flush=True); continue
    Sy, sols, full = fo_solutions(S, K)
    if not full: print(K, 'FO excluded', flush=True); continue
    sp = [x for x in full if so_test(Sy, x)]
    if not sp: print(K, f'SO excluded ({len(full)} full-rank pi)', flush=True); continue
    res = {'UNSAT': 0, 'UNK': 0, 'SAT': 0}; unk_pis = []
    for x in sp:
        r = fixed3(Sy, x, 10**6); res[r] += 1
        if r == 'UNK': unk_pis.append(x)
        if r == 'SAT': print('SAT FOUND', K, x, flush=True); break
    if unk_pis:
        Ks = sorted(rref([swap(v) for v in K]))
        Sy2, _, full2 = fo_solutions(S, Ks)
        sp2 = [x for x in full2 if so_test(Sy2, x)]
        res2 = {'UNSAT': 0, 'UNK': 0, 'SAT': 0}
        for x in sp2:
            r = fixed3(Sy2, x, 10**6); res2[r] += 1
            if r == 'SAT': break
        print(K, f'SO pass {len(sp)}: {res}; swapped orientation (all {len(sp2)} SO-passing pi): {res2}', f'{time.time()-t0:.0f}s', flush=True)
    else:
        print(K, f'SO pass {len(sp)}: {res}', f'{time.time()-t0:.0f}s', flush=True)
