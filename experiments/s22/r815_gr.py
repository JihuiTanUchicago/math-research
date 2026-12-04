# Round 815: point counts of V = {(x, y): T(x, y, .) = 0} for the single-clause R136 gadget, all 3 leg pairings,
# over F_2 and F_3; GR = n_x + n_y - dim V. Heuristic (counts), to see whether GR can equal nu_ind = 6.
import itertools, math
from r644_sat import build, support
from r811_gr import rank_mod
V, E = build(3, [(1, 2, 3)]); cells = support(V, E)
maps = [{v: i for i, v in enumerate(sorted({c[f] for c in cells}, key=str))} for f in range(3)]
H = [tuple(maps[f][c[f]] for f in range(3)) for c in cells]
dims = [len(m) for m in maps]; print('dims', dims, flush=True)
import sys
PS = [int(x) for x in sys.argv[1:]] or [2, 3]
for (a, b, c) in [(0, 1, 2)]:
    nx_, ny, nz = dims[a], dims[b], dims[c]
    for p in PS:
        if p ** nx_ > 900000: continue
        tot = 0
        for x in itertools.product(range(p), repeat=nx_):
            M = [[0] * ny for _ in range(nz)]
            for h in H: M[h[c]][h[b]] = (M[h[c]][h[b]] + x[h[a]]) % p
            tot += p ** (ny - rank_mod(M, p))
        print('legs', (a, b, c), 'p', p, 'n_x + n_y', nx_ + ny, 'log_p|V|', round(math.log(tot, p), 3), 'GR estimate', round(nx_ + ny - math.log(tot, p), 3), flush=True)
