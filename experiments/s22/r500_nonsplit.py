"""Round 500: 2+2, case (i): non-split dim-6 killers of T1 + T2 with zero reductions = 6-dim superspaces of split killers K1 + K2,
dims (a, b) in {(2,3), (3,2), (2,2)} (lambda = 2 on both sides). Bases up to Stab(T1) x Stab(T2) (r492 reps). FO -> SO -> (count survivors)."""
import sys, time, itertools
from r488 import rref
from r492_split6 import fo_solutions, Tb, reps
from r493_fixed import so_test
a, b, shape, budget = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
da, db = map(int, shape.split(','))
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
            for w1 in range(1, 1 << 12):
                B1 = rref(base + [w1])
                if len(B1) < 5: continue
                for w2 in range(w1 + 1, 1 << 12):
                    K = tuple(sorted(rref(B1 + [w2])))
                    if len(K) == 6 and K not in seen: seen.add(K); cands.append(list(K))
                if time.time() - t0 > budget / 3: break
        for K in cands:
            if is_split(K): continue
            stats['K'] += 1
            Sy, sols, full = fo_solutions(S, K)
            if not full: stats['fo_excl'] += 1; continue
            if not any(so_test(Sy, x) for x in full): stats['so_excl'] += 1; continue
            stats['surv'] += 1; survivors.append(K)
            if time.time() - t0 > budget: break
print(f'{a}+{b} shape ({da},{db}) non-split zero-reduction superspaces: {stats} ({time.time()-t0:.1f}s)', flush=True)
print('survivor sample', survivors[:3])
