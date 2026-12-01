"""Round 494: resumable FO -> SO -> fixed-form SAT over split dim-6 killer representatives of T1 + T2.
Progress file r494_<a>_<b>.done: one line per finished killer: key, #full-rank pi, #SO survivors, #SAT calls, result."""
import sys, time, os
from r492_split6 import fo_solutions, Tb, reps
from r493_fixed import so_test, fixed3
a, b, budget = sys.argv[1], sys.argv[2], float(sys.argv[3])
R = {k: {int(d): v for d, v in r.items()} for k, r in reps.items()}
fn = f'r494_{a}_{b}.done'
done = set(l.split('|')[0] for l in open(fn)) if os.path.exists(fn) else set()
S = Tb[a] | {m << 6 for m in Tb[b]}
t0 = time.time()
SHAPES = [tuple(map(int, s.split(","))) for s in sys.argv[4].split(";")] if len(sys.argv) > 4 else [(2, 4), (3, 3), (4, 2)]
for da, db in SHAPES:
    for K1 in R[a][da]:
        for K2 in R[b][db]:
            key = f'({da},{db}) K1={K1} K2={K2}'
            if key in done: continue
            if time.time() - t0 > budget: print('budget reached', flush=True); sys.exit(0)
            Sy, sols, full = fo_solutions(S, K1 + [k << 6 for k in K2])
            surv = [x for x in full if so_test(Sy, x)]
            res = 'UNSAT'; calls = 0; unk = 0
            for x in surv:
                r = fixed3(Sy, x, 100000); calls += 1
                if r == 'SAT': res = f'SAT (pi bits {x})'; break
                if r == 'UNK': unk += 1
            if unk and res == 'UNSAT': res = f'UNKNOWN ({unk} budget-outs at 1e5 conflicts)'
            line = f'{key}|full={len(full)} so_surv={len(surv)} sat_calls={calls}|{res}'
            open(fn, 'a').write(line + '\n'); print(line, flush=True)
            if res.startswith('SAT'): print('COUNTEREXAMPLE CANDIDATE', flush=True); sys.exit(0)
print('ALL DONE', flush=True)
