"""Round 506: settle ONE B+B (2,2) orbit representative: FO -> SO -> fixed-form SAT per pi, in the given orientation (0) or with the two
blocks swapped (1; an equivalent instance). Per-pi log: r506_rep<i>_o<orient>.log lines 'pi_index pi_bits result'. Resumable."""
import json, sys, time, os
from r488 import rref
from r492_split6 import fo_solutions, Tb
from r493_fixed import so_test, fixed3
i, orient, budget, deadline = int(sys.argv[1]), int(sys.argv[2]), int(float(sys.argv[3])), float(sys.argv[4])
R = json.load(open('r506_BB22_reps.json')); K = R[i]
swap = lambda v: (v >> 6) | ((v & 63) << 6)
if orient: K = sorted(rref([swap(v) for v in K]))
S = Tb['357120'] | {m << 6 for m in Tb['357120']}
Sy, sols, full = fo_solutions(S, K)
sp = [x for x in full if so_test(Sy, x)]
log = f'r506_rep{i}_o{orient}.log'
logw = log + os.environ.get('PART', '')
import glob
done = {int(l.split()[0]): l.split()[2] for f in glob.glob(log + '*') for l in open(f)}
t0 = time.time()
print(f'rep {i} {R[i]} orient {orient}: full-rank {len(full)}, SO pass {len(sp)}, already logged {len(done)}', flush=True)
for j, x in enumerate(sp):
    if j in done and done[j] != 'UNK': continue
    if j % int(os.environ.get('PARTS', 1)) != int(os.environ.get('PART', 0)): continue
    if time.time() - t0 > deadline: break
    r = fixed3(Sy, x, budget)
    open(logw, 'a').write(f'{j} {x} {r}\n')
    if r == 'SAT': print('SAT FOUND', flush=True); break
res = {}
for f in glob.glob(log + '*'):
    for l in open(f): j, x, r = l.split(); res[int(j)] = r
cnt = {k: sum(1 for v in res.values() if v == k) for k in ('UNSAT', 'UNK', 'SAT')}
print(f'rep {i} orient {orient}: logged {len(res)}/{len(sp)} {cnt}', flush=True)
