#!/usr/bin/env python3
"""Audit run 182: data statement of papers/strength_hardness_survey.tex, Section 4 (F034):
'product rank = tensor rank on all 255 nonzero 2x2x2 tensors over F_2', and tr <= 6 pr.
Product rank of T: least number of products of three linear forms (in all six variables x0,x1,y0,y1,z0,z1,
polynomial ring F_2[x,y,z]) summing to the cubic sum T_ijk x_i y_j z_k."""
import itertools
V = 6
monos = list(itertools.combinations_with_replacement(range(V), 3)); mi = {m: i for i, m in enumerate(monos)}
def prod3(a, b, c):
    r = 0
    for i in range(V):
        if a >> i & 1:
            for j in range(V):
                if b >> j & 1:
                    for k in range(V):
                        if c >> k & 1: r ^= 1 << mi[tuple(sorted((i, j, k)))]
    return r
P1 = set(prod3(a, b, c) for a, b, c in itertools.combinations_with_replacement(range(1, 64), 3))
def cubic(T):  # T: 8 bits, index 4i+2j+k
    r = 0
    for i in range(2):
        for j in range(2):
            for k in range(2):
                if T >> (4 * i + 2 * j + k) & 1: r ^= 1 << mi[tuple(sorted((i, 2 + j, 4 + k)))]
    return r
R1 = set()
for a in range(1, 4):
    for b in range(1, 4):
        for c in range(1, 4):
            t = 0
            for i in range(2):
                for j in range(2):
                    for k in range(2):
                        if (a >> i & 1) and (b >> j & 1) and (c >> k & 1): t |= 1 << (4 * i + 2 * j + k)
            R1.add(t)
tr = {}
for T in range(1, 256):
    if T in R1: tr[T] = 1
    elif any((T ^ r) in R1 for r in R1): tr[T] = 2
    elif any((T ^ r ^ r2) in R1 for r in R1 for r2 in R1): tr[T] = 3
    else: tr[T] = 4
pr = {}
for T in range(1, 256):
    f = cubic(T)
    if f in P1: pr[T] = 1
    elif any((f ^ p) in P1 for p in P1): pr[T] = 2
    else: pr[T] = 3 if tr[T] <= 3 else None
from collections import Counter
print('distinct products of three linear forms:', len(P1))
print('tensor rank distribution:', sorted(Counter(tr.values()).items()))
print('product rank distribution:', sorted(Counter(pr.values()).items()))
print('pr == tr on all 255:', all(pr[T] == tr[T] for T in tr))
