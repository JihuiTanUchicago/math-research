import itertools, time
from collections import Counter
import importlib.util
src = open('r527_chow.py').read().split('rng = random.Random')[0]; ns = {}; exec(src, ns)
cnt = Counter(); t0 = time.time()
cells = list(itertools.product(range(2), repeat=3))
for mask in range(1, 256):
    A = {cells[i] for i in range(8) if mask >> i & 1}
    f = {tuple(sorted((i, 2 + j, 4 + k))) for i, j, k in A}
    tr = next(s for s in range(1, 5) if ns['trank_ok'](A, 2, s))
    ch = next(s for s in range(1, tr + 1) if ns['chow_ok'](f, 6, s))
    cnt[(tr, ch)] += 1
print('all 255 nonzero 2x2x2 tensors over F2: (tensor rank, Chow rank) counts', dict(sorted(cnt.items())), f'{time.time()-t0:.0f}s')
