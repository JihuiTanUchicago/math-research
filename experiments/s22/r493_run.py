"""Round 493: split dim-6 killers of T1 + T2: FO -> SO (K-graded second order, linear) -> fixed-form SAT (Sp(6) gauge)."""
import sys, time, json
import r488
from r488 import subspaces, is_killer, rref
from r492_split6 import fo_solutions, Tb, reps
from r493_fixed import so_test, fixed3
def run(name, T1, T2, R1, R2):
    S = T1 | {m << 6 for m in T2}
    tot = dict(killers=0, fo_excl=0, so_excl=0, sat_calls=0, unk=0)
    for da, db in ((2, 4), (3, 3), (4, 2)):
        for K1 in R1[da]:
            for K2 in R2[db]:
                tot['killers'] += 1
                Sy, sols, full = fo_solutions(S, K1 + [k << 6 for k in K2])
                if not full: tot['fo_excl'] += 1; continue
                surv = [b for b in full if so_test(Sy, b)]
                print(f'  ({da},{db}) K1={K1} K2={K2}: FO full-rank {len(full)}, SO survivors {len(surv)}', flush=True)
                if not surv: tot['so_excl'] += 1; continue
                for b in surv:
                    r = fixed3(Sy, b); tot['sat_calls'] += 1
                    if r == 'SAT': print(f'{name}: SAT on K1={K1} K2={K2}', tot, flush=True); return 'SAT', tot
                    if r == 'UNK': tot['unk'] += 1
    res = 'UNSAT on all split dim-6 killers' if tot['unk'] == 0 else 'UNKNOWN'
    print(f'{name}: {res}', tot, flush=True); return res, tot
if __name__ == '__main__':
    R = {k: {int(d): v for d, v in r.items()} for k, r in reps.items()}
    if sys.argv[1] == 'control':
        r488.N = 6
        C = {sum(1 << a for a in m) for m in [(0, 1, 5), (0, 2, 4), (1, 2, 3)]}   # orbit 468720, s = 1
        RC = {d: [K for K in subspaces(list(range(6)), d) if is_killer(C, K)[0]] for d in (2, 3, 4)}
        t0 = time.time(); run('CONTROL A + C(468720), s <= 3', Tb['166656'], C, R['166656'], RC); print(f'{time.time()-t0:.1f}s')
    else:
        a, b = sys.argv[1], sys.argv[2]
        t0 = time.time(); run(f'{a}+{b}', Tb[a], Tb[b], R[a], R[b]); print(f'{time.time()-t0:.1f}s')
