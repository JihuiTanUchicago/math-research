#!/usr/bin/env python3
"""Second AI audit, run 284 (2026-12-19): the cardinality claims of sections 32, 33 of
proofs/R034_GENERALIZATION_CLAUDE_01.md decided WITHOUT a SAT solver, by exhaustive enumeration.

Claim (section 32): at p = 7, lambda = 2, keeping the pure parts of LB34, the saving of one correction
(rank of the flattening 4 -> 3) needs four changed coefficients; three or fewer is impossible.

Model (header of experiments/a-strength/r393.py): base orbit products A_i = sum_a x_a l_{i,a} + P'_i,
B_i = sum_a x_a m_{i,a} + P_i; a row vector v_a = (l_{i,a}, m_{i,a})_i may be changed by an element of
K = {(l_i, m_i)_i : sum_i Tr(l_i P_i + m_i P'_i) = 0}; corrections = rank of the 21 x 30 matrix
N_{aa'} = sum_i Tr(l_{i,a} m_{i,a'} + l_{i,a'} m_{i,a}).  Here EVERY row may move (the SAT run allowed rows 0, 1).
A configuration with at most D changed coefficients is a set of rows, each with a nonzero element of K,
of total weight <= D.  usage: python3 this.py p D
"""
import sys
from itertools import combinations
p = int(sys.argv[1]); D = int(sys.argv[2]); k, rem = divmod(p, 3)
nW = 3*p
def y(i): return i % p
def z(i): return p + i % p
def w(i): return 2*p + i % p
def g(v, j=1):
    G, i = divmod(v, p); return G*p + (i + j*(1, 1, 2)[G]) % p
# bases: (lin part of A: dict row -> list of W vars, pure part of A = P' (list of pairs), lin part of B, pure part of B = P)
bases = []
for j in range(k + (1 if rem == 2 else 0)):
    r = 3*j; three = j < k
    lA = {r: [y(0), y(1)]}
    if three: lA[(r+2) % p] = [w(r+2)]
    lB = {r: [y(0), y(-1), w(r+2)], (r+1) % p: [w(r+1)]}
    bases.append((lA, [(y(0), z(r+1))], lB, [(y(0), z(r+2)), (z(r+1), w(r+2))]))
if rem == 1:
    bases.append(({3*k: [y(0)]}, [], {}, [(z(3*k), w(3*k))]))
nb = len(bases); NC = 2*nb*nW
def coord(i, side, v): return (2*i + side)*nW + v      # side 0 = l (in A), 1 = m (in B)
# classes of pair and triple monomials of W under g
def orb(vs):
    return min(tuple(sorted(g(v, j) for v in vs)) for j in range(p))
qid = {}; cid = {}
def qbit(s, t):
    if s == t: return 0
    return 1 << qid.setdefault(orb((s, t)), len(qid))
def cbit(a, b, c):
    if len({a, b, c}) < 3: return 0
    return 1 << cid.setdefault(orb((a, b, c)), len(cid))
# kernel functional of a single coordinate: l in A multiplies P (pure part of B); m in B multiplies P' (pure part of A)
ker = [0]*NC
for i, (lA, PA, lB, PB) in enumerate(bases):
    for v in range(nW):
        e = 0
        for (s, t) in PB: e ^= cbit(v, s, t)
        ker[coord(i, 0, v)] = e
        e = 0
        for (s, t) in PA: e ^= cbit(v, s, t)
        ker[coord(i, 1, v)] = e
# the rows of Q_p are covered by LB34 (sanity): sum_i Tr(l_a P + m_a P') = T_a
base = []
for a in range(p):
    vec = []
    for i, (lA, PA, lB, PB) in enumerate(bases):
        vec += [coord(i, 0, v) for v in lA.get(a, [])] + [coord(i, 1, v) for v in lB.get(a, [])]
    base.append(vec)
    e = 0
    for c in vec: e ^= ker[c]
    assert e == cbit(y(0), z(a), w(a)), a
# symmetric form S(c, c') on coordinates: Tr(l m' + l' m) inside one base
def Sc(c, d):
    i, r = divmod(c, 2*nW); j, s = divmod(d, 2*nW)
    if i != j: return 0
    sc, v = divmod(r, nW); sd, u = divmod(s, nW)
    return qbit(v, u) if sc != sd else 0
S = [[Sc(c, d) for d in range(NC)] for c in range(NC)]
nq = len(qid)
pairs = [(a, b) for a in range(p) for b in range(a+1, p)]
def Nmat(vecs):
    out = {}
    for (a, b) in pairs:
        e = 0
        for c in vecs[a]:
            Sr = S[c]
            for d in vecs[b]: e ^= Sr[d]
        out[(a, b)] = e
    return out
def rank(vals, cap=99):
    basis = []
    for v in vals:
        for b in basis: v = min(v, v ^ b)
        if v:
            basis.append(v)
            if len(basis) > cap: return len(basis)
    return len(basis)
N0 = Nmat(base); r0 = rank(N0.values())
print("p", p, "bases", nb, "coordinates", NC, "invariant quadric classes seen", nq, "LB34 rank", r0, "(k + 2 =", k+2, ")")
target = r0 - 1
# positive control: closed form of section 33 (p = 1 mod 3) / section 34 (p = 2 mod 3)
ctrl = [list(v) for v in base]
def tog(a, c):
    if c in ctrl[a]: ctrl[a].remove(c)
    else: ctrl[a].append(c)
if rem == 1:
    tog(0, coord(0, 0, y(0))); tog(0, coord(0, 1, w(2))); tog(0, coord(nb-1, 0, w(3*k))); tog(1, coord(nb-1, 1, y(0)))
else:
    for c in (coord(0, 0, y(0)), coord(0, 0, y(1)), coord(0, 1, y(-1)), coord(0, 1, w(2)), coord(nb-1, 0, w(0))): tog(0, c)
    tog(3, coord(1, 0, y(0))); tog(3, coord(1, 1, w(5))); tog(p-2, coord(nb-1, 1, y(0)))
nchg = sum(len(set(ctrl[a]) ^ set(base[a])) for a in range(p))
for a in range(p):
    e = 0
    for c in set(ctrl[a]) ^ set(base[a]): e ^= ker[c]
    assert e == 0
print("positive control: closed form changes", nchg, "coefficients, all row changes in K, rank", rank(Nmat(ctrl).values()))
# kernel elements of weight <= D
kel = {1: [], 2: [], 3: []}
for wt in range(1, min(D, 3)+1):
    for cs in combinations(range(NC), wt):
        e = 0
        for c in cs: e ^= ker[c]
        if e == 0: kel[wt].append(cs)
print("elements of K of weight 1, 2, 3:", len(kel[1]), len(kel[2]), len(kel[3]))
# tables: effect of toggling coordinate c in row a on N_{a a'} (first order), against the base rows
L = [[0]*p for _ in range(NC)]
for c in range(NC):
    for a in range(p):
        e = 0
        for d in base[a]: e ^= S[c][d]
        L[c][a] = e
def shift(cs, j):
    out = []
    for c in cs:
        q, v = divmod(c, nW); out.append(q*nW + g(v, j))
    return tuple(sorted(out))
def canonical(cs): return cs == min(shift(cs, j) for j in range(p))
def test(groups):
    """groups: list of (row, coords)"""
    N = dict(N0)
    for (a, cs) in groups:
        for b in range(p):
            if b == a: continue
            e = 0
            for c in cs: e ^= L[c][b]
            key = (a, b) if a < b else (b, a)
            N[key] ^= e
    for x in range(len(groups)):
        for yv in range(x+1, len(groups)):
            a, cs = groups[x]; b, ds = groups[yv]
            e = 0
            for c in cs:
                for d in ds: e ^= S[c][d]
            key = (a, b) if a < b else (b, a)
            N[key] ^= e
    return rank(N.values(), cap=target)
count = 0; hits = []
def run(groups):
    global count
    count += 1
    if test(groups) <= target: hits.append(groups)
# the simultaneous translation of all rows is a symmetry: the first group is taken canonical
for wt in range(1, D+1):
    for cs in kel.get(wt, []):
        if not canonical(cs): continue
        for a in range(p): run([(a, cs)])
if D >= 2:
    for w1 in range(1, D):
        for w2 in range(1, D - w1 + 1):
            for cs in kel[w1]:
                if not canonical(cs): continue
                for ds in kel[w2]:
                    for a in range(p):
                        for b in range(p):
                            if a == b: continue
                            if w1 == w2 and (a, cs) > (b, ds) and canonical(ds): continue
                            run([(a, cs), (b, ds)])
if D >= 3:
    for cs in kel[1]:
        if not canonical(cs): continue
        for ds in kel[1]:
            for es in kel[1]:
                if ds > es: continue
                for a in range(p):
                    for b in range(p):
                        if b == a: continue
                        for c in range(p):
                            if c == a or c == b: continue
                            if ds == es and b > c: continue
                            run([(a, cs), (b, ds), (c, es)])
print("configurations tested (up to simultaneous translation, some counted twice):", count)
print("configurations with rank <=", target, ":", len(hits))
for h in hits[:10]: print("  ", h)
