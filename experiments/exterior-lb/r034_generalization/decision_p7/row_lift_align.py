"""Align first-row blocks and retain mapped second-row triples, then deform exact partial lifts."""
import argparse
from collections import Counter
from itertools import permutations
from pathlib import Path
from random import Random

from row_lift_walk import check, eliminate, indices, lift, masks, seed, target
from verify import verify


def alignments():
    edges = {}
    for lam in (2, 3):
        owner = {v: b for b, triple in enumerate(target(lam, 0)) for v in indices(triple)}
        edges[lam] = [tuple(owner[v] for v in indices(triple)) for triple in target(lam, 1)]
    lookup = {frozenset(edge): b for b, edge in enumerate(edges[3])}
    for perm in permutations(range(7)):
        hits = [(i, lookup[key]) for i, edge in enumerate(edges[2])
                if (key := frozenset(perm[b] for b in edge)) in lookup]
        yield perm, hits


def aligned_seed(perm, hits):
    coord = {0: 0, 1: 1}
    src, dst = target(2, 0), target(3, 0)
    for i, j in hits:
        dest = target(3, 1)[j]
        for v in indices(target(2, 1)[i]):
            b = next(b for b, triple in enumerate(src) if triple >> v & 1)
            w, = indices(dest & dst[perm[b]])
            coord[v] = w
    used = set(coord.values())
    for i, j in enumerate(perm):
        left = [v for v in indices(src[i]) if v not in coord]
        right = [v for v in indices(dst[j]) if v not in used]
        coord.update(zip(left, right, strict=True))
    assert sorted(coord.values()) == list(range(23))
    return [{sum(1 << coord[v] for v in indices(m)) for m in f} for f in seed(2)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--steps', type=int, default=512)
    ap.add_argument('--rng', type=int, default=735)
    args = ap.parse_args()
    rng = Random(args.rng)
    choices = list(alignments())
    counts = Counter(len(hits) for _, hits in choices)
    best = max(counts)
    choices = [(p,h) for p,h in choices if len(h) == best]
    print('all block permutation overlaps', sorted(counts.items()), flush=True)
    pairs = masks(range(23), 2)
    quartics = {m:i for i,m in enumerate(masks(range(23), 4))}
    table = Counter()
    seen = set()
    record = 0
    for t in range(args.steps):
        if t % 8 == 0:
            perm, hits = rng.choice(choices)
            base = aligned_seed(perm, hits)
        else:
            side = t % 2
            _, kernel = eliminate(full[1-side::2], pairs, quartics)
            delta = rng.choice(kernel)
            for j in indices(delta):
                i, k = divmod(j, len(pairs))
                full[2*i+side].symmetric_difference_update([pairs[k]])
            check(full, 3, prior)
            base = [{m for m in f if not m & 2} for f in full]
        key = tuple(map(frozenset, base))
        dim, prior, full = lift(base, 3)
        assert prior.bit_count() >= best
        if key not in seen:
            seen.add(key)
            table[dim, prior.bit_count()] += 1
        if prior.bit_count() > record:
            record = prior.bit_count()
            witness = [(sorted(a),sorted(b)) for a,b in zip(full[::2],full[1::2])]
            if record == 7:
                path = Path('row-align-witness3.log')
                path.write_text('Verified SAT witness: ' + repr(witness) + '\n')
                verify(path, 3)
                break
            print('partial target mask', prior, 'verified products', witness, flush=True)
    print('rng', args.rng, 'steps requested', args.steps, 'distinct exact first rows', len(seen))
    print('extension dimension, largest liftable subset size, count', sorted(table.items()))

if __name__ == '__main__':
    main()
