#!/usr/bin/env python3
"""Audit run 74: orbital constants C_P(H) of Lemma VLAM (R287, MILESTONE_B_FILTERS_CLAUDE.md Section 70), recomputed
from the definition: C_P = sum_{ab in E(P)} avg_{x in C_0} hom(P - ab; a -> 0, b -> x) / same with avg over x in S.
H = Cay(Z_p, Z_p^* minus the class C_0 of d-th powers); all connected graphs P on 3 and 4 vertices.
usage: python3 audit_r1211_vlam.py p d [p d ...]"""
import sys, itertools
from fractions import Fraction
def prim_root(p):
    fs = [q for q in range(2, p) if (p - 1) % q == 0 and all(q % r for r in range(2, int(q ** .5) + 1))]
    return next(g for g in range(2, p) if all(pow(g, (p - 1) // q, p) != 1 for q in fs))
def connected(v, E):
    seen = {0}; ch = True
    while ch:
        ch = False
        for a, b in E:
            if (a in seen) != (b in seen): seen |= {a, b}; ch = True
    return len(seen) == v
def patterns(v):
    pairs = list(itertools.combinations(range(v), 2)); out = {}
    for k in range(v - 1, len(pairs) + 1):
        for E in itertools.combinations(pairs, k):
            if not connected(v, E): continue
            key = min(tuple(sorted(tuple(sorted((s[a], s[b]))) for a, b in E)) for s in itertools.permutations(range(v)))
            out.setdefault(key, E)
    return list(out.values())
def hom(v, E, a, b, x, A, p):
    """homomorphisms of (P - ab) into H with a -> 0, b -> x; A[u][w] adjacency"""
    rest = [E2 for E2 in E if E2 != (a, b)]; free = [u for u in range(v) if u not in (a, b)]; tot = 0
    for img in itertools.product(range(p), repeat=len(free)):
        m = {a: 0, b: x}; m.update(zip(free, img))
        if all(A[m[u]][m[w]] for u, w in rest): tot += 1
    return tot
args = list(map(int, sys.argv[1:]))
for p, d in zip(args[::2], args[1::2]):
    g = prim_root(p); cls = [pow(g, i, p) for i in range(d)]      # class representatives
    C0 = {pow(g, d * e, p) for e in range((p - 1) // d)}
    A = [[(u != w and (u - w) % p not in C0) for w in range(p)] for u in range(p)]
    best = (0, None); bestroot = 0
    for v in (3, 4):
        for E in patterns(v):
            num = den = Fraction(0)
            for (a, b) in E:
                h = [hom(v, E, a, b, cls[i], A, p) for i in range(d)]
                num += h[0]; den += Fraction(sum(h[1:]), d - 1)
                if max(h[1:]): bestroot = max(bestroot, Fraction(h[0], max(h[1:])))
            c = num / den
            print("  p", p, "d", d, "pattern", E, "C_P = %.4f" % c)
            if c > best[0]: best = (c, E)
    print("p", p, "d", d, "max C_P = %.4f at" % best[0], best[1], " max rooted ratio non-edge / best edge class = %.4f" % bestroot, flush=True)
