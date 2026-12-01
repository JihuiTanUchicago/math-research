"""Round 500: 2+2, case (i): non-split dim-6 killers of T1 + T2 with zero reductions = 6-dim superspaces of split killers K1 + K2,
dims (a, b) in {(2,3), (3,2), (2,2)} (lambda = 2 on both sides). Bases up to Stab(T1) x Stab(T2) (r492 reps). FO -> SO -> (count survivors)."""
import sys, time, itertools
from r488 import rref
from r492_split6 import fo_solutions, Tb, reps
from r493_fixed import so_test, fixed3
a, b, shape, budget = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
da, db = map(int, shape.split(','))
RUN_SAT = len(sys.argv) > 5
PART, PARTS = (map(int, sys.argv[6].split('/')) if len(sys.argv) > 6 else (0, 1))
import os
DONEF = f'r501_{a}_{b}_{da}{db}.done'
import glob
DONE = set(l.split('|')[0] for f in glob.glob(f'r501_{a}_{b}_{da}{db}*.done') for l in open(f))
if PARTS > 1: DONEF = f'r501_{a}_{b}_{da}{db}.p{PART}.done'
R = {k: {int(d): v for d, v in r.items()} for k, r in reps.items()}
S = Tb[a] | {m << 6 for m in Tb[b]}
t0 = time.time(); stats = dict(K=0, fo_excl=0, so_excl=0, surv=0); survivors = []
def is_split(K):
    low = [v for v in range(1, 64) if len(rref(K + [v])) == len(K)]
    high = [v << 6 for v in range(1, 64) if len(rref(K + [v << 6])) == len(K)]
    return len(rref(low + high)) == 6 if (low or high) else False
for K1 in R[a][da]:
    for K2 in R[b][db]:
        base = rref(K1 + [k << 6 for k in K2]); need = 6 - len(base)
        seen = set()
        # superspaces: add `need` vectors outside, canonical by rref
        comp = [1 << i for i in range(12) if len(rref(base + [1 << i])) > len(base)]
        for extra in itertools.combinations(range(1, 1 << 12), need) if need == 1 else []:
            pass
        cands = []
        if need == 1:
            for w in range(1, 1 << 12):
                K = tuple(sorted(rref(base + [w])))
                if len(K) == 6 and K not in seen: seen.add(K); cands.append(list(K))
        else:
            # complete enumeration: w1, w2 in the span of the complement coordinates (each superspace = base + 2-dim subspace of it)
            pivots = {r.bit_length() - 1 for r in base}
            cc = [i for i in range(12) if i not in pivots]
            vecs = [sum(1 << cc[i] for i in range(len(cc)) if c >> i & 1) for c in range(1, 1 << len(cc))]
            for i1 in range(len(vecs)):
                for i2 in range(i1 + 1, len(vecs)):
                    K = tuple(sorted(rref(base + [vecs[i1], vecs[i2]])))
                    if len(K) == 6 and K not in seen: seen.add(K); cands.append(list(K))
        for ci, K in enumerate(cands):
            if ci % PARTS != PART: continue
            if is_split(K): continue
            key = str(K)
            if key in DONE: stats['K'] += 1; stats['resumed'] = stats.get('resumed', 0) + 1; continue
            if time.time() - t0 > budget: print('budget reached', stats, flush=True); sys.exit(0)
            stats['K'] += 1
            Sy, sols, full = fo_solutions(S, K)
            if not full: stats['fo_excl'] += 1; open(DONEF, 'a').write(key + '|FO\n'); continue
            sp = [x for x in full if so_test(Sy, x)]
            if not sp: stats['so_excl'] += 1; open(DONEF, 'a').write(key + '|SO\n'); continue
            stats['surv'] += 1; survivors.append(K)
            res_line = None
            if RUN_SAT:
                unk_k = 0
                for x in sp:
                    r = fixed3(Sy, x, 100000); stats['sat_calls'] = stats.get('sat_calls', 0) + 1
                    if r == 'SAT': stats['SAT'] = stats.get('SAT', 0) + 1; print('SAT FOUND on', K, x, flush=True); break
                    if r == 'UNK': stats['unk'] = stats.get('unk', 0) + 1; unk_k += 1
                open(DONEF, 'a').write(key + f'|so_pass={len(sp)}|unk={unk_k}\n')
print(f'{a}+{b} shape ({da},{db}) non-split zero-reduction superspaces: {stats} ({time.time()-t0:.1f}s)', flush=True)
print('survivor sample', survivors[:3])
