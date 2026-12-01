"""For each orbit representative of split dim-6 killers K1+K2 of T1+T2: FO solutions pi (alternating 6x6), number of full-rank ones."""
import json, itertools, time
import r488
from r488 import rref
reps = json.load(open('r492_killer_reps.json'))
REPS = {'166656': [(0,2,4),(0,2,5),(0,3,5),(1,2,5),(1,3,4)], '357120': [(0,4,5),(1,2,3)]}
Tb = {k: {sum(1 << a for a in m) for m in v} for k, v in REPS.items()}
def fo_solutions(S, K):
    r488.N = 12
    Sy = r488.to_y(S, r488.coords(K))
    C = [set() for _ in range(6)]
    for m in Sy:
        k = m & 63
        if bin(k).count('1') == 1: C[k.bit_length() - 1].add(m & ~63)
    pairs = list(itertools.combinations(range(6), 2)); idx = {}; vecs = []
    for j, k in pairs:
        pr = set()
        for a in C[j]:
            for b in C[k]:
                if not a & b: pr ^= {a | b}
        v = 0
        for m in pr: idx.setdefault(m, len(idx)); v |= 1 << idx[m]
        vecs.append(v)
    # null space of the 15 product vectors (linear algebra), then enumerate only the solution space
    basis = []                                  # (vec, tag) reduced rows
    kern = []
    for i, v in enumerate(vecs):
        tag = 1 << i
        for bv, bt in basis:
            if v >> (bv.bit_length() - 1) & 1: v ^= bv; tag ^= bt
        if v: basis.append((v, tag)); basis.sort(key=lambda z: -z[0])
        else: kern.append(tag)
    sols = []; full = []
    for c in range(1 << len(kern)):
        bits = 0
        for i in range(len(kern)):
            if c >> i & 1: bits ^= kern[i]
        tot = 0
        for i in range(15):
            if bits >> i & 1: tot ^= vecs[i]
        assert tot == 0
        sols.append(bits)
        rows = [0] * 6
        for i, (j, k) in enumerate(pairs):
            if bits >> i & 1: rows[j] |= 1 << k; rows[k] |= 1 << j
        if len(rref(rows)) == 6: full.append(bits)
    return Sy, sols, full
if __name__ == '__main__':
    for a, b in [('166656', '166656'), ('166656', '357120'), ('357120', '357120')]:
        S = Tb[a] | {m << 6 for m in Tb[b]}
        for da, db in ((2, 4), (3, 3), (4, 2)):
            for K1 in reps[a][str(da)]:
                for K2 in reps[b][str(db)]:
                    t0 = time.time(); _, sols, full = fo_solutions(S, K1 + [k << 6 for k in K2])
                    print(f'{a}+{b} ({da},{db}) K1={K1} K2={K2}: FO solutions {len(sols)}, full rank {len(full)} ({time.time()-t0:.1f}s)', flush=True)
