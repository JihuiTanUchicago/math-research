import random, time
from r493_fixed import *
S = Tb['166656'] | {m << 6 for m in Tb['357120']}
K = reps['166656']['3'][0] + [k << 6 for k in reps['357120']['3'][2]]
Sy, sols, full = fo_solutions(S, K)
rng = random.Random(0); t0 = time.time(); p = 0
smp = rng.sample(full, 100)
for bits in smp: p += so_test(Sy, bits)
print('SO pass', p, '/ 100', f'{time.time()-t0:.1f}s')
