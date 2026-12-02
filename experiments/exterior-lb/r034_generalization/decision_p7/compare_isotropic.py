"""Search for target-visible common isotropic triples on a sampled pure span."""
from itertools import combinations
from shared_cubic import target_rows, load_forms, vertices
from pathlib import Path
import json


def kernel(rows):
    basis = {}
    for row in rows:
        while row:
            pivot = row.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = row
                break
            row ^= basis[pivot]
    free = []
    for j in vertices:
        if j in basis:
            continue
        x = 1 << j
        for k in sorted(basis):
            if (basis[k] & x).bit_count() % 2:
                x |= 1 << k
        free.append(x)
    return free


def contract(cols, vector):
    result = 0
    while vector:
        v = vector & -vector
        result ^= cols[v.bit_length()-1]
        vector ^= v
    return result


def exterior(a, b):
    support = set()
    for i in vertices:
        if a >> i & 1:
            for j in vertices:
                if i != j and b >> j & 1:
                    support.symmetric_difference_update({(1 << i) | (1 << j)})
    return support


def triple(ab, c):
    result = set()
    for edge in ab:
        for j in vertices:
            if c >> j & 1 and not edge & (1 << j):
                result.symmetric_difference_update({edge | (1 << j)})
    return result


def small_vectors(basis):
    return sorted(set(basis) | {x ^ y for x, y in combinations(basis, 2)},
                  key=lambda v: (v.bit_count(), v))


def find(forms, rows):
    columns = []
    for form in forms:
        cols = [0] * 23
        for edge in form:
            u = edge & -edge
            v = edge ^ u
            cols[u.bit_length()-1] ^= v
            cols[v.bit_length()-1] ^= u
        columns.append(cols)
    for a in small_vectors([1 << j for j in vertices]):
        left = [contract(cols,a) for cols in columns]
        for b in small_vectors(kernel(left)):
            if b == a:
                continue
            right = [contract(cols,b) for cols in columns]
            ab = exterior(a,b)
            for c in kernel(left+right):
                support = triple(ab,c)
                if any(len(support & row) % 2 for row in rows):
                    return [a,b,c], sorted(support)
    return None


def emit_triple(directions, active, pair_index, forced_zero):
    """Test the three evaluations of each active pure form on this plane."""
    disjuncts = []
    for u, v in combinations(directions, 2):
        indices = []
        for edge in sorted(exterior(u,v)):
            low = edge & -edge
            indices.append(pair_index[low.bit_length()-1,(edge ^ low).bit_length()-1])
        for row in active:
            bits = [row[i] for i in indices if row[i] not in forced_zero]
            if bits:
                disjuncts.append(bits[0] if len(bits)==1 else "(xor "+" ".join(bits)+")")
    return "(assert (or "+" ".join(disjuncts)+"))" if disjuncts else "(assert false)"


if __name__ == "__main__":
    files = ["learn-plane10","learn-plane14","learn-replay10",
             "compare-common","compare-separate"]
    all_cuts = []
    for name in files:
        forms = load_forms(name+".jsonl")
        answer = find(forms, target_rows)
        if answer is None:
            print(name,"no triple in searched family",flush=True)
            continue
        abc,support = answer
        # Independent verification on actual exterior products.
        for form in forms:
            for j in vertices:
                bit = 1 << j
                assert sum((m | bit) in support for m in form if not m & bit) % 2 == 0
        print(name,"directions",abc,"cubic terms",len(support),flush=True)
        all_cuts.append(support)
    Path("compare-isotropic.json").write_text(json.dumps(all_cuts)+"\n")
