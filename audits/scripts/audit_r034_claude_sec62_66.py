#!/usr/bin/env python3
"""Auditor script for proofs/R034_GENERALIZATION_CLAUDE_01.md, sections 62 to 66.
(1) The counterexample to the paragraph 'Groups U, V (proved)' of section 63:
    with Gamma_W = W the U-group has combinations with zero non-yzw part and a
    nonzero yzw-part.
(2) The classes {t, u0, w} are not private as soon as |Gamma_W| >= 2.
(3) Reduction lemma of section 63 on random P: (i), (ii) (validity forces the
    non-sharing monomials to be symmetric translates of m0) and (iii) (deleting
    them does not change the covered rows).
usage: audit_r034_claude_sec62_66.py p lam [trials]
Python 3 standard library only; independent of r424.py to r426.py."""
import sys, random
sys.dont_write_bytecode = True
p, lam = int(sys.argv[1]), int(sys.argv[2]); trials = int(sys.argv[3]) if len(sys.argv) > 3 else 300
sh = (1, 1, lam % p)
var = lambda G, i: G * p + i % p
def act(v, j): G = v // p; return G * p + (v % p + j * sh[G]) % p
def canon(vs): return min(tuple(sorted(act(v, j) for v in vs)) for j in range(p))
isyzw = lambda C: tuple(v // p for v in C) == (0, 1, 2)
V = range(3 * p)
monos = [(var(G, i), var(H, j)) for G, H in ((0, 1), (0, 2), (1, 2)) for i in range(p) for j in range(p)]
rows = [canon((var(0, 0), var(1, a), var(2, a))) for a in range(p)]
def E(P, t):
    v = set()
    for m in P:
        if t not in m: v ^= {canon(m + (t,))}
    return v
def covered(m0, P):
    gr = {canon(m0 + (t,)) for t in V if t not in m0}
    basis = {}
    for t in V:
        v = E(P, t) - gr
        while v:
            h = min(v)
            if h in basis: v ^= basis[h]
            else: basis[h] = v; break
    out = set()
    for a, r in enumerate(rows):
        v = {r} - gr
        while v:
            h = min(v)
            if h in basis: v ^= basis[h]
            else: break
        if not v: out.add(a)
    return out
def valid(m0, P):
    s = set()
    for m in P:
        if not set(m) & set(m0): s ^= {canon(m + m0)}
    return not s
for (GU, GV) in ((0, 1), (0, 2), (1, 2)):
    GW = 3 - GU - GV; u0, v0 = var(GU, 0), var(GV, 0); m0 = (u0, v0)
    # (1) counterexample
    P = [(u0, var(GW, j)) for j in range(p)] + [(v0, var(GW, 1))]
    assert valid(m0, P)
    k = 1; t1, t2 = act(u0, k), act(u0, -k)
    comb = E(P, t1) ^ E(P, t2)
    assert comb and all(isyzw(C) for C in comb), comb
    gr = {canon(m0 + (t,)) for t in V if t not in m0}
    assert not comb & gr
    print('type %d%d: P = u0.(sum of all w) + v0 w1: E_{g u0} + E_{g^-1 u0} has no non-yzw class and yzw-part of weight %d (not grounded); rows covered: %s'
          % (GU, GV, len(comb), sorted(covered(m0, P))))
    # (2) non-private classes for Gamma_W = {w, g^f w}
    w = var(GW, 0); f = 2; w2 = act(w, f)
    c1 = canon((act(u0, -f), u0, w)); c2 = canon((act(u0, f), u0, w2))
    assert c1 == c2
    print('    [g^-f u0, u0, w] = [g^f u0, u0, g^f w]: the U^2W classes of E_t are not private when Gamma_W contains w and g^f w')
    # (3) reduction lemma
    random.seed(p * 100 + lam * 10 + GU + GV)
    share = [m for m in monos if set(m) & set(m0) and m != m0]
    nons = [m for m in monos if not set(m) & set(m0)]
    # (i), (ii): the signature classes [m m0] of non-sharing monomials coincide only for g^f m0, g^-f m0
    from collections import defaultdict
    d = defaultdict(list)
    for m in nons: d[canon(m + m0)].append(m)
    tr = lambda j: tuple(sorted((act(u0, j), act(v0, j))))
    for L in d.values():
        assert len(L) <= 2
        if len(L) == 2: assert any({tuple(sorted(L[0])), tuple(sorted(L[1]))} == {tr(j), tr(-j)} for j in range(1, p)), L
    npairs = sum(1 for L in d.values() if len(L) == 2)
    assert npairs == (p - 1) // 2
    hist = {}
    for _ in range(trials):
        P = random.sample(share, random.randint(1, 8))
        F = random.sample(range(1, (p - 1) // 2 + 1), random.randint(1, (p - 1) // 2))
        P2 = P + [tr(j) for j in F] + [tr(-j) for j in F]
        assert valid(m0, P2)
        c = covered(m0, P); assert c == covered(m0, P2)
        hist[len(c)] = hist.get(len(c), 0) + 1
    print('    reduction lemma: non-sharing monomials cancel only in the %d pairs g^f m0, g^-f m0; deleting them never changes the rows (%d trials, rows histogram %s)' % (npairs, trials, dict(sorted(hist.items()))))
