"""Round 490: GL6(F2)-orbits on cubics of the square-free algebra E in 6 variables (= Lambda^3 F2^6), exhaustive over all 2^20 cubics.
Each generator (transposition, 6-cycle, transvection v0 -> v0 + v1) acts F2-linearly on the 20 coefficients; orbits by label propagation."""
import itertools, numpy as np
from r488 import substitute
N6 = 6
mons = [sum(1 << i for i in c) for c in itertools.combinations(range(N6), 3)]
midx = {m: k for k, m in enumerate(mons)}
def gen_matrix(img):                 # img[i] = image linear form of v_i (bitmask over 6 vars)
    cols = []
    for m in mons:
        P = substitute({m}, img + [1 << i for i in range(N6, 9)])
        cols.append(sum(1 << midx[q] for q in P))
    return cols                      # cols[k] = image of basis cubic k as 20-bit vector
def apply_all(cols):
    lo = np.zeros(1 << 10, dtype=np.int64); hi = np.zeros(1 << 10, dtype=np.int64)
    for x in range(1 << 10):
        a = b = 0
        for k in range(10):
            if x >> k & 1: a ^= cols[k]; b ^= cols[10 + k]
        lo[x] = a; hi[x] = b
    X = np.arange(1 << 20, dtype=np.int64)
    return lo[X & 1023] ^ hi[X >> 10]
ident = [1 << i for i in range(N6)]
gens = []
t = ident[:]; t[0], t[1] = t[1], t[0]; gens.append(t)
c = [1 << ((i + 1) % N6) for i in range(N6)]; gens.append(c)
c5 = [1 << ((i + 5) % N6) for i in range(N6)]; gens.append(c5)
tv = ident[:]; tv[0] = 0b11; gens.append(tv)
maps = [apply_all(gen_matrix(g)) for g in gens]
label = np.arange(1 << 20, dtype=np.int64)
while True:
    old = label.copy()
    for M in maps:
        np.minimum.at(label, M, label)       # label[g(x)] <= label[x]
        label = np.minimum(label, label[M])  # label[x] <= label[g(x)]
    label = label[label]                     # pointer jumping
    if np.array_equal(old, label): break
reps, counts = np.unique(label, return_counts=True)
print('orbits:', len(reps), 'sizes:', sorted(counts.tolist()), 'sum', counts.sum())
np.save('r490_reps.npy', np.stack([reps, counts]))
