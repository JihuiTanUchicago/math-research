"""Optimize individually liftable second-row monomials over block relabelings of a given seed."""
from collections import Counter, defaultdict
from itertools import permutations
from pathlib import Path

from row_lift_walk import CUBES, V, eliminate, indices, lift, seed
from row_lift_walk import target
from verify import verify


def run():
    forms = seed(2)
    basis, _ = eliminate([forms[i ^ 1] for i in range(14)], [1 << v for v in V], CUBES)
    src, dst = target(2, 0), target(3, 0)
    owner = {v:b for b, m in enumerate(src) for v in indices(m)}
    options = defaultdict(list)
    for triple, k in CUBES.items():
        if triple & 1:
            continue
        blocks = frozenset(owner[v] for v in indices(triple))
        if len(blocks) != 3:
            continue
        col = 1 << k
        while col and col.bit_length()-1 in basis:
            col ^= basis[col.bit_length()-1][0]
        if not col:
            options[blocks].append(triple)
    print('individually liftable triples on three distinct blocks', sum(map(len, options.values())))
    edges = target(3, 1)
    incidences = [[b for b,f in enumerate(dst) if f & e] for e in edges]
    hist = Counter()
    high = -1
    for perm in permutations(range(7)):
        opts = [options[frozenset(perm[b] for b in row)] for row in incidences]
        best = []
        def search(i, used, picked):
            nonlocal best
            if len(picked) > len(best):
                best = picked.copy()
            if len(picked) + len(edges)-i <= len(best):
                return
            for m in opts[i]:
                if not used & m:
                    search(i+1, used|m, picked+[(i,m)])
            search(i+1, used, picked)
        search(0, 0, [])
        hist[len(best)] += 1
        if len(best) <= high:
            continue
        high = len(best)
        # Match used slots, then biject all unused slots inside each block.
        coord = {0:0, 1:1}
        for i, m in best:
            for b in incidences[i]:
                u, = indices(src[perm[b]] & m)
                v, = indices(dst[b] & edges[i])
                coord[u] = v
        for b,j in enumerate(perm):
            left = [u for u in indices(src[j]) if u not in coord]
            right = [v for v in indices(dst[b]) if v not in coord.values()]
            coord.update(zip(left, right, strict=True))
        assert sorted(coord.values()) == list(range(23))
        base = [{sum(1 << coord[v] for v in indices(m)) for m in f} for f in forms]
        dim, mask, full = lift(base, 3)
        print('packing',high,'actual lift dimension',dim,'largest subset',mask.bit_count(),'mask',mask,flush=True)
        assert mask.bit_count() >= high
        if mask == 127:
            path = Path('row-pack-witness3.log')
            path.write_text('Verified SAT witness: ' + repr([(sorted(a),sorted(b)) for a,b in zip(full[::2],full[1::2])])+'\n')
            verify(path, 3)
            break
    print('permutation count by maximum disjoint packing',sorted(hist.items()))

if __name__ == '__main__':
    run()
