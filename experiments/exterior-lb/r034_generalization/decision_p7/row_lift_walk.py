"""Sample exact first-row factorizations and solve their x1 lift by binary elimination."""
import argparse
from collections import Counter
from itertools import combinations
from pathlib import Path
from random import Random

from verify import verify


def masks(values, degree):
    return [sum(1 << i for i in group) for group in combinations(values, degree)]


V = [0, *range(2, 23)]
PAIRS = masks(V, 2)
CUBES = {m: i for i, m in enumerate(masks(V, 3))}
QUARTS = {m: i for i, m in enumerate(masks(V, 4))}


def indices(bits):
    while bits:
        low = bits & -bits
        yield low.bit_length() - 1
        bits ^= low


def column(factor, mono, index):
    return sum(1 << index[m | mono] for m in factor if not m & mono)


def reduce_vector(col, source, basis):
    while col:
        pivot = col.bit_length() - 1
        if pivot not in basis:
            break
        val, label = basis[pivot]
        col ^= val
        source ^= label
    return col, source


def eliminate(forms, monos, index):
    basis = {}
    kernel = []
    for i, f in enumerate(forms):
        for j, m in enumerate(monos):
            col, src = reduce_vector(column(f, m, index), 1 << (i * len(monos) + j), basis)
            if col:
                basis[col.bit_length() - 1] = col, src
            else:
                kernel.append(src)
    return basis, kernel


def target(lam, r):
    return [(1 << (2+b)) | (1 << (9+(b+r)%7)) | (1 << (16+(lam*b+r)%7)) for b in range(7)]


def seed(lam):
    # Both slopes use the same first-row recipe.
    out = []
    h = pow(lam, -1, 7)
    for b in range(7):
        y, z, w = 1 << (2+b), 1 << (9+b), 1 << (16+(lam*b)%7)
        u = 1 << (9+(b+1-h)%7)
        out.extend([{y | w, 1 | u}, {w | u, 1 | z}])
    return out


def lift(forms, lam):
    singles = [1 << v for v in V]
    basis, _ = eliminate([forms[i ^ 1] for i in range(14)], singles, CUBES)
    # Reduce each target to a common quotient representative, retaining lifts.
    projected = []
    for t in target(lam, 1):
        val, label = 1 << CUBES[t], 0
        for p in sorted(basis, reverse=True):
            if val >> p & 1:
                val ^= basis[p][0]
                label ^= basis[p][1]
        projected.append((val, label))
    valid = {}
    for mask in range(128):
        val = label = 0
        for i in indices(mask):
            val ^= projected[i][0]
            label ^= projected[i][1]
        if not val:
            valid[mask] = label
    best = max(valid, key=int.bit_count)
    recovered = [set(f) for f in forms]
    for k in indices(valid[best]):
        i, j = divmod(k, len(V))
        recovered[i].add(2 | singles[j])
    check(recovered, lam, best)
    return len(valid).bit_length()-1, best, recovered


def check(forms, lam, subset):
    expected = {1 | t for t in target(lam, 0)}
    expected.update(2 | target(lam, 1)[i] for i in indices(subset))
    actual = set()
    for a, b in zip(forms[::2], forms[1::2]):
        for x in a:
            for y in b:
                if not x & y:
                    actual.symmetric_difference_update([x | y])
    assert expected == actual


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('lam', type=int, choices=[2, 3])
    ap.add_argument('--steps', type=int, default=128)
    ap.add_argument('--rng', type=int, default=735)
    args = ap.parse_args()
    lam = args.lam
    rng = Random(args.rng)
    table = Counter()
    seen = set()
    for t in range(args.steps):
        if t % 8 == 0:
            forms = seed(lam)
        else:
            side = t % 2
            _, kernel = eliminate(forms[1-side::2], PAIRS, QUARTS)
            delta = rng.choice(kernel)
            for j in indices(delta):
                i, k = divmod(j, len(PAIRS))
                forms[2*i+side].symmetric_difference_update([PAIRS[k]])
        key = tuple(map(frozenset, forms))
        if key in seen:
            continue
        seen.add(key)
        check(forms, lam, 0)
        dim, mask, recovered = lift(forms, lam)
        table[dim, mask.bit_count()] += 1
        if mask == 127:
            witness = [(sorted(a), sorted(b)) for a,b in zip(recovered[::2],recovered[1::2])]
            path = Path(f'row-lift-witness{lam}.log')
            path.write_text('Verified SAT witness: ' + repr(witness) + '\n')
            verify(path, lam)
            break
    print('lambda', lam, 'rng', args.rng, 'distinct exact first rows', len(seen))
    print('extension dimension, largest liftable subset size, count', sorted(table.items()))
    print('complete lifts', sum(n for (_, size), n in table.items() if size == 7))

if __name__ == '__main__':
    main()
