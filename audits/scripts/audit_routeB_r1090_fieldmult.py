#!/usr/bin/env python3
"""Audit run 189, fourth item: independent check of rounds 1090, 1091 (R239) of
proofs/STATUS_ROUTE_B_CLAUDE.md over F_2: Q_{F_2}(Mult_K) = ceil(n/2) for K = F_{2^n}, n = 2, 3, 4,
by the restriction criterion written out from the definition:
  Q(Mult_A) >= r  iff  there are x_1..x_r, y_1..y_r in A with x_i y_i linearly independent modulo
  U = span{x_i y_j : i != j}   (then functionals phi_k with phi_k(x_i y_j) = [i = j = k] exist, and conversely).
Normalisation used: multiplying all x_i by a unit u maps witnesses to witnesses, so x_1 = 1 (K is a field).
Standard library only; about 40 s."""
import itertools, sys, random

POLY = {2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101}

def mul(a, b, n):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a >> n: a ^= POLY[n]
    return r

def reduce_basis(vecs):
    basis = []   # list of (pivot bit, vector)
    for v in vecs:
        for pb, b in basis:
            if v >> pb & 1: v ^= b
        if v: basis.append((v.bit_length() - 1, v))
    return basis

def indep_mod(diag, basis):
    """are the vectors diag independent modulo the span of basis ?"""
    basis = list(basis)
    for v in diag:
        for pb, b in basis:
            if v >> pb & 1: v ^= b
        if not v: return False
        basis.append((v.bit_length() - 1, v))
    return True

def witness(xs, ys, T):
    r = len(xs)
    off = [T[xs[i]][ys[j]] for i in range(r) for j in range(r) if i != j]
    return indep_mod([T[xs[i]][ys[i]] for i in range(r)], reduce_basis(off))

for n in (2, 3, 4):
    q = 1 << n
    T = [[mul(a, b, n) for b in range(q)] for a in range(q)]
    res = {}
    for r in range(1, n + 1):
        found = None
        for xs in itertools.product(range(1, q), repeat=r - 1):
            xs = (1,) + xs
            if len(set(xs)) < r: continue
            for ys in itertools.product(range(1, q), repeat=r):
                if witness(xs, ys, T): found = (xs, ys); break
            if found: break
        res[r] = found
        if not found: break
    Q = max(r for r in res if res[r])
    print("n = %d: Q_F2(Mult F_%d) = %d (ceil(n/2) = %d); witness %s; no witness of size %d (exhaustive, x_1 = 1)"
          % (n, q, Q, (n + 1) // 2, res[Q], Q + 1))

# n = 5: lower bound 3 only (round 1091: 'F_32 reaches ceil(n/2) over F_2' although |F| < ceil(n/2))
n = 5; q = 32
T = [[mul(a, b, n) for b in range(q)] for a in range(q)]
rng = random.Random(1091); found = None; tries = 0
while not found and tries < 400000:
    tries += 1
    xs = (1,) + tuple(rng.randrange(1, q) for _ in range(2)); ys = tuple(rng.randrange(1, q) for _ in range(3))
    if witness(xs, ys, T): found = (xs, ys)
print("n = 5: witness of size 3 over F_2:", found, "after", tries, "random tries (upper bound 3 not checked here)")
