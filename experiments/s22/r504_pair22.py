"""Round 504: shape (2,2) for a pair (T1, T2): orbit reps of superspaces of K1 + K2' under Stab_T1(K1) x Stab_T2(K2) (x swap if T1 = T2),
then FO -> SO -> fixed-form SAT (1e6 budget) on non-split reps. Stabilizers from /tmp/stab{A,B}.pkl (full, by backtracking)."""
import pickle, random, sys, time, json, os
from r488 import rref
from r492_stab import act_form
from r492_split6 import fo_solutions, Tb, reps
from r493_fixed import so_test, fixed3
a, b = sys.argv[1], sys.argv[2]
ST = {'166656': pickle.load(open('/tmp/stabA.pkl', 'rb')), '357120': pickle.load(open('/tmp/stabB.pkl', 'rb'))}
K1 = sorted(rref(reps[a]['2'][0])); K2 = sorted(rref(reps[b]['2'][0]))
f1 = [g for g in ST[a] if sorted(rref([act_form(c, g) for c in K1])) == K1]
f2 = [g for g in ST[b] if sorted(rref([act_form(c, g) for c in K2])) == K2]
print(f'{a}+{b}: |Stab(K1)| = {len(f1)}, |Stab(K2)| = {len(f2)}', flush=True)
rng = random.Random(1); g1 = rng.sample(f1, 30); g2 = rng.sample(f2, 30)
act = lambda v, g, s: ((act_form(v & 63, g) if s == 0 else v & 63) | ((act_form(v >> 6, g) if s == 1 else v >> 6) << 6))
swap = lambda v: (v >> 6) | ((v & 63) << 6)
maps = [lambda v, g=g: act(v, g, 0) for g in g1] + [lambda v, g=g: act(v, g, 1) for g in g2] + ([swap] if a == b and K1 == K2 else [])
base = rref(K1 + [k << 6 for k in K2]); pivots = {r.bit_length() - 1 for r in base}; cc = [i for i in range(12) if i not in pivots]
vecs = [sum(1 << cc[i] for i in range(len(cc)) if c >> i & 1) for c in range(1, 1 << len(cc))]
supers = set(tuple(sorted(rref(base + [vecs[i], vecs[j]]))) for i in range(len(vecs)) for j in range(i + 1, len(vecs)))
left = set(supers); R = []
while left:
    K0 = left.pop(); R.append(list(K0)); fr = [K0]
    while fr:
        K = fr.pop()
        for f in maps:
            K2_ = tuple(sorted(rref([f(v) for v in K])))
            if K2_ in left: left.discard(K2_); fr.append(K2_)
print(f'superspaces {len(supers)}, orbit reps {len(R)}', flush=True)
if os.environ.get('DUMP'): json.dump(R, open(os.environ['DUMP'], 'w')); sys.exit(0)
S = Tb[a] | {m << 6 for m in Tb[b]}
def is_split(K):
    low = [v for v in range(1, 64) if len(rref(K + [v])) == len(K)]
    high = [v << 6 for v in range(1, 64) if len(rref(K + [v << 6])) == len(K)]
    return len(rref(low + high)) == 6
import os
BUDGET = int(os.environ.get('BUDGET', 10**6)); PART, PARTS = map(int, os.environ.get('PART', '0/1').split('/'))
SKIP = set()
if len(sys.argv) > 3 and os.path.exists(sys.argv[3]):
    for l in open(sys.argv[3]):
        if l.startswith('['): SKIP.add(l[:l.index(']') + 1])
for idx, K in enumerate(R):
    if str(K) in SKIP or idx % PARTS != PART: continue
    t0 = time.time()
    if is_split(K): print(K, 'split', flush=True); continue
    Sy, sols, full = fo_solutions(S, K)
    if not full: print(K, 'FO excluded', flush=True); continue
    sp = [x for x in full if so_test(Sy, x)]
    if not sp: print(K, f'SO excluded ({len(full)})', flush=True); continue
    print(K, f'SO pass {len(sp)} -> SAT phase', flush=True)
    res = {'UNSAT': 0, 'UNK': 0, 'SAT': 0}
    for x in sp:
        r = fixed3(Sy, x, BUDGET); res[r] += 1
        if r == 'SAT': print('SAT FOUND', K, x, flush=True); break
    print(K, f'SO pass {len(sp)}: {res} {time.time()-t0:.0f}s', flush=True)
