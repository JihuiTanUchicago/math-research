"""Obtain and check a separating functional on a coordinate projection."""
from itertools import combinations


def dual(left, target, vertices):
    pairs = [sum(1 << v for v in t) for t in combinations(vertices, 2)]
    quads = [sum(1 << v for v in t) for t in combinations(vertices, 4)]
    pivots = {}
    for j, q in enumerate(quads):
        row = 0
        for k, m in enumerate(pairs):
            if m & q != m:
                continue
            for i, factor in enumerate(left):
                if q ^ m in factor:
                    row |= 1 << (i * len(pairs) + k)
        trace = 1 << j
        while row:
            pivot = row.bit_length()-1
            if pivot not in pivots:
                pivots[pivot] = row, trace
                break
            other, previous = pivots[pivot]
            row ^= other
            trace ^= previous
        if not row:
            support = [w for h,w in enumerate(quads) if trace >> h & 1]
            if len(target.intersection(support)) % 2:
                return support
    return []


def cut(support, left, target, pairs, names):
    if len(target.intersection(support)) % 2 != 1:
        raise ValueError("functional must evaluate to one on this target")
    index = {sum(1 << v for v in pair): k for k,pair in enumerate(pairs)}
    terms = []
    for i, factor in enumerate(left):
        for m in index:
            coeffs = [q ^ m for q in support if q & m == m]
            if coeffs:
                if factor is not None:
                    assert sum(s in factor for s in coeffs) % 2 == 0
                bits = [names[i][index[s]] for s in coeffs]
                terms.append(bits[0] if len(bits)==1 else "(xor "+" ".join(bits)+")")
    return "(assert (or "+" ".join(terms)+"))"


def sparse_basis(left, right):
    """Apply elementary changes of basis that shorten both lists in total."""
    while True:
        gain, best = 0, None
        for i in right:
            for j in right:
                if i == j:
                    continue
                saved = (left[j].bit_count() + right[i].bit_count()
                         - (left[j]^left[i]).bit_count() - (right[i]^right[j]).bit_count())
                if saved > gain:
                    gain, best = saved, (i,j)
        if best is None:
            return
        i,j = best
        left[j] ^= left[i]
        right[i] ^= right[j]


def exact_pairing(support, target, pairs, names, shear=False):
    """Factor the matrix by row elimination and assert the full dual equation."""
    if not support:
        raise ValueError("empty functional")
    rhs = len(target.intersection(support)) % 2
    masks = [sum(1 << v for v in pair) for pair in pairs]
    support = set(support)
    basis = {}
    left_masks = {}
    for j, m in enumerate(masks):
        row = sum(1 << k for k, s in enumerate(masks) if not m & s and (m | s) in support)
        while row:
            p = row.bit_length()-1
            left_masks[p] = left_masks.get(p,0) | (1 << j)
            if p not in basis:
                basis[p] = row
                break
            row ^= basis[p]

    if shear:
        sparse_basis(left_masks,basis)

    def parity(mask, variables):
        parts = [v for k,v in enumerate(variables) if mask >> k & 1]
        return parts[0] if len(parts)==1 else "(xor " + " ".join(parts) + ")"

    terms = []
    for a,b in zip(names["a"],names["b"]):
        for p,row in basis.items():
            terms.append("(and "+parity(left_masks[p],a)+" "+parity(row,b)+")")
    value="(xor "+" ".join(terms)+")"
    return "(assert "+(value if rhs else "(not "+value+")")+")"
