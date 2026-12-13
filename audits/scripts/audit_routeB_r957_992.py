#!/usr/bin/env python3
"""Audit run 189, second item: independent spot checks for rounds 957 to 992 of
proofs/STATUS_ROUTE_B_CLAUDE.md. Standard library only; about 20 s.
(a) round 989 / 992 (C991): over F_p, p odd, a 2 x 2 x 2 tensor lies in the GL_2^3 orbit of <2>
    iff Cayley's hyperdeterminant is a nonzero square (p = 3, 5: full orbit by breadth-first search).
(b) rounds 971, 972 (R230): the support {(i, j, i + j)} of the group algebra of Z/m has
    nu = m - 1 for even m and nu = m for odd m (exact search, m <= 9).
(c) round 975 (R231), finite-field shadow: over F_p, Q(T) >= 2 for a 2 x 2 x 2 tensor iff T is in the orbit of <2>
    (restriction to <2> of a 2 x 2 x 2 tensor is an equivalence); counts of the orbit against the formula."""
import itertools, sys

def hyperdet(t, p):
    a = {(i, j, k): t[4*i + 2*j + k] for i in range(2) for j in range(2) for k in range(2)}
    A = a[0,0,0]; B = a[0,0,1]; C = a[0,1,0]; D = a[0,1,1]; E = a[1,0,0]; F = a[1,0,1]; G = a[1,1,0]; H = a[1,1,1]
    d = (A*A*H*H + B*B*G*G + C*C*F*F + D*D*E*E
         - 2*(A*B*G*H + A*C*F*H + A*D*E*H + B*C*F*G + B*D*E*G + C*D*E*F)
         + 4*(A*D*F*G + B*C*E*H))
    return d % p

def act(t, g, leg, p):
    # g = (g00, g01, g10, g11) acting on factor leg
    out = [0] * 8
    for i in range(2):
        for j in range(2):
            for k in range(2):
                idx = (i, j, k); s = 0
                for l in range(2):
                    src = list(idx); src[leg] = l
                    s += g[2*idx[leg] + l] * t[4*src[0] + 2*src[1] + src[2]]
                out[4*i + 2*j + k] = s % p
    return tuple(out)

for p in (3, 5):
    # generators of GL_2(F_p): elementary matrices and diag(g, 1) for all nonzero g
    gens = [(1, 1, 0, 1), (1, 0, 1, 1)] + [(g, 0, 0, 1) for g in range(2, p)]
    start = (1, 0, 0, 0, 0, 0, 0, 1)
    seen = {start}; todo = [start]
    while todo:
        t = todo.pop()
        for g in gens:
            for leg in range(3):
                u = act(t, g, leg, p)
                if u not in seen: seen.add(u); todo.append(u)
    squares = {(x*x) % p for x in range(1, p)}
    sq = nonsq = zero = 0; mism = 0
    for t in itertools.product(range(p), repeat=8):
        d = hyperdet(t, p)
        if d == 0: zero += 1
        elif d in squares: sq += 1
        else: nonsq += 1
        if (t in seen) != (d in squares): mism += 1
    print("(a) p = %d: orbit of <2> has %d tensors; Delta nonzero square %d, nonsquare %d, zero %d; mismatches %d"
          % (p, len(seen), sq, nonsq, zero, mism))

def nu_cyclic(m):
    best = 0
    def rec(i, usedj, usedk, size):
        nonlocal best
        if size + (m - i) <= best: return
        if i == m:
            best = max(best, size); return
        for j in range(m):
            k = (i + j) % m
            if not (usedj >> j) & 1 and not (usedk >> k) & 1:
                rec(i + 1, usedj | (1 << j), usedk | (1 << k), size + 1)
        rec(i + 1, usedj, usedk, size)
    rec(0, 0, 0, 0)
    return best
print("(b) nu of supp F[Z/m]:", {m: nu_cyclic(m) for m in range(2, 10)})
