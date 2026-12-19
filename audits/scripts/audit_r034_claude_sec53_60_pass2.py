#!/usr/bin/env python3
"""Auditor program, pass 2 of proofs/R034_GENERALIZATION_CLAUDE_01.md sections 53 to 60 (run 288).
Written from the statements; shares no code with audit_r034_claude_sec53_60.py (pass 1), with the
run 287 C program, or with the author's r417 to r423.

    python3 audit_r034_claude_sec53_60_pass2.py p lam [elim]

Variables v = G p + i (G = 0, 1, 2 for y, z, w); g shifts i by (1, 1, lam).  P' = a + b with a one of
three representatives (y0 z0, y0 w0, z0 w0) and b any other cross monomial; P = c + d, c != d,
unordered, with Tr(P P') = 0 (equal signatures).  Generators E'_t = [t a] + [t b], E_t = [t c] + [t d]
(a term is absent when t divides the monomial).  All generators have weight <= 2, so the span is
described exactly by a graph with ground: a vector v is in the span iff every component without a
weight-one generator carries an even number of points of v.  'elim' compares the row count with
literal F2 elimination on every configuration (small p only).

Asserted on EVERY configuration, in both roles (P' or P as the disjoint pair):
  R059       at most 2 rows
  Lemma Z    both pairs of equal type: 0 rows
  Lemma E    disjoint pair of equal type A: the other pair has type A, A (strong form), 0 rows
  Lemma M    one pair of equal type, one of different types: each covered row has its pi_E-component
             meeting L_D
  Step 1     disjoint pair of different types: P = P', family (A) or family (B), nothing else
  Step 2     family (A): the yzw-part of the span is exactly <g1, g2, h, h'> with the explicit h, h'
  Step 3     family (B): the yzw-part of the span is exactly <K, Q>
"""
import sys
from collections import defaultdict
p = int(sys.argv[1]); lam = int(sys.argv[2]); ELIM = len(sys.argv) > 3
n = 3 * p; sh = (1, 1, lam % p)
def tr(v, j): G, i = divmod(v, p); return G * p + (i + j * sh[G]) % p
TR = [[tr(v, j) for v in range(n)] for j in range(p)]
# cubic classes
cls = {}; yzw = []
for a in range(n):
    for b in range(a + 1, n):
        for c in range(b + 1, n):
            if (a, b, c) in cls: continue
            k = len(yzw); yzw.append(len({a // p, b // p, c // p}) == 3)
            for j in range(p):
                T = TR[j]; cls[tuple(sorted((T[a], T[b], T[c])))] = k
def C3(a, b, c): return cls[tuple(sorted((a, b, c)))]
rows = set(C3(0, p + a, 2 * p + a) for a in range(p)); assert len(rows) == p
monos = [(a, b) for a in range(n) for b in range(a + 1, n) if a // p != b // p]
mid = {m: i for i, m in enumerate(monos)}
def M(u, v): return mid[(u, v) if u < v else (v, u)]
nm = len(monos)
ct = [[None if t in m else C3(t, m[0], m[1]) for t in range(n)] for m in monos]
typ = [(m[0] // p, m[1] // p) for m in monos]
line = [frozenset(ct[i][t] for t in range((3 - sum(typ[i])) * p, (3 - sum(typ[i])) * p + p)) for i in range(nm)]
SHINV = [pow(s, p - 2, p) for s in sh]
def qkey(a, b, c, d):
    best = None
    for v in (a, b, c, d):
        G, i = divmod(v, p); T = TR[(-i * SHINV[G]) % p]
        k = tuple(sorted((T[a], T[b], T[c], T[d])))
        if best is None or k < best: best = k
    return best
def shares(x, y): return bool(set(monos[x]) & set(monos[y]))

def graph(pairs):
    """components of the generator graph; returns (find, grounded roots, comp -> classes)."""
    par = {}
    def find(x):
        par.setdefault(x, x)
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    gr = []
    for (m1, m2) in pairs:
        c1, c2 = ct[m1], ct[m2]
        for t in range(n):
            x, y = c1[t], c2[t]
            if x is None and y is None: continue
            if x is None: gr.append(y); find(y)
            elif y is None: gr.append(x); find(x)
            elif x != y: par[find(x)] = find(y)
            # x == y: zero generator
    groots = set(find(g) for g in gr)
    comp = defaultdict(set)
    for x in list(par): comp[find(x)].add(x)
    return groots, comp
def elim_rows(pairs):
    basis = {}
    for (m1, m2) in pairs:
        for t in range(n):
            v = 0
            for m in (m1, m2):
                if ct[m][t] is not None: v ^= 1 << ct[m][t]
            while v:
                h = v.bit_length() - 1
                if h in basis: v ^= basis[h]
                else: basis[h] = v; break
    k = 0
    for r in rows:
        v = 1 << r
        while v:
            h = v.bit_length() - 1
            if h in basis: v ^= basis[h]
            else: break
        k += (v == 0)
    return k
cnt = defaultdict(int); hist = defaultdict(int)
def yzw_structure(groots, comp):
    G = set(); multi = []
    for r, S in comp.items():
        Y = frozenset(x for x in S if yzw[x])
        if r in groots: G |= Y
        elif len(Y) >= 2: multi.append(Y)
    return G, sorted(multi, key=sorted)
def idx(v): return v % p
def analyse(a, b, c, d, nrows, groots, comp):
    """a, b disjoint (the pair pi0 of this role); c, d the other pair."""
    if typ[a] == typ[b]:
        assert typ[c] == typ[d] == typ[a], ("Lemma E", monos[a], monos[b], monos[c], monos[d])
        assert nrows == 0; cnt["disjoint equal type (Lemma E, Z): 0 rows"] += 1; return
    S = (set(typ[a]) & set(typ[b])).pop()
    a_s = [v for v in monos[a] if v // p == S][0]; a_al = [v for v in monos[a] if v // p != S][0]
    b_s = [v for v in monos[b] if v // p == S][0]; b_be = [v for v in monos[b] if v // p != S][0]
    if {c, d} == {a, b}:
        assert nrows <= 1; cnt["Step 1: P = P'"] += 1; cnt["Step 1: P = P', rows %d" % nrows] += 1; return
    m1, m2, m3 = M(a_s, b_be), M(a_al, b_s), M(a_al, b_be)
    assert c in (m1, m2, m3) and d in (m1, m2, m3), ("Step 1", monos[a], monos[b], monos[c], monos[d])
    G, multi = yzw_structure(groots, comp)
    if {c, d} == {m1, m2}:
        u, u2, al, be = a_s, b_s, a_al, b_be
        f0 = ((idx(u) - idx(u2)) * SHINV[S]) % p; assert f0 != 0 and TR[f0][u2] == u
        g1, g2 = C3(be, u, al), C3(be, u2, al)
        h = frozenset((C3(TR[f0][be], u2, al), C3(TR[p - f0][be], u, al)))
        h2 = frozenset((C3(TR[f0][al], u2, be), C3(TR[p - f0][al], u, be)))
        assert g1 != g2 and len(h) == 2 and len(h2) == 2 and not (h & h2) and not ({g1, g2} & (h | h2))
        assert G == {g1, g2}, ("Step 2 grounded", monos[a], monos[b])
        assert multi == sorted([h, h2], key=sorted), ("Step 2 h, h'", monos[a], monos[b], multi)
        assert nrows == len(rows & {g1, g2}) <= 1
        assert g1 in line[m3] and g2 in line[m3]
        cnt["Step 1: family (A)"] += 1; cnt["family (A), rows %d" % nrows] += 1
    else:
        x = (set(monos[c]) & set(monos[d])).pop()
        if x == a_al: a1, a2, bY, bZ = a_al, a_s, b_s, b_be
        else: assert x == b_be; a1, a2, bY, bZ = b_be, b_s, a_s, a_al
        K, Q = C3(a1, bY, bZ), C3(a1, a2, bZ)
        assert K != Q and G == {K, Q}, ("Step 3 span", monos[a], monos[b], monos[c], monos[d])
        assert multi == [], ("Step 3 extra", multi)
        assert nrows == len(rows & {K, Q}) <= 1 and K in line[M(a1, bZ)] and Q in line[M(a1, bZ)]
        cnt["Step 1: family (B)"] += 1; cnt["family (B), rows %d" % nrows] += 1
def lemmaM(E, D, covered):
    e1, e2 = E; T = 3 - sum(typ[e1]); par = {}
    def find(x):
        par.setdefault(x, x)
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for t in range(T * p, T * p + p): par[find(ct[e1][t])] = find(ct[e2][t])
    LD = line[D[0]] | line[D[1]]
    comp = defaultdict(set)
    for x in list(par): comp[find(x)].add(x)
    for r in covered:
        S = comp[find(r)] if r in par else {r}
        assert S & LD, ("Lemma M", monos[E[0]], monos[E[1]], monos[D[0]], monos[D[1]])
total = 0
for G0, G1 in ((0, 1), (0, 2), (1, 2)):
    a = M(G0 * p, G1 * p); A = monos[a]
    for b in range(nm):
        if b == a: continue
        B = monos[b]; groups = defaultdict(list)
        for m in range(nm):
            X = monos[m]; s = set()
            if X[0] not in A and X[1] not in A: s ^= {qkey(X[0], X[1], A[0], A[1])}
            if X[0] not in B and X[1] not in B: s ^= {qkey(X[0], X[1], B[0], B[1])}
            groups[frozenset(s)].append(m)
        dis0 = not shares(a, b)
        for L in groups.values():
            for i in range(len(L)):
                for j in range(i + 1, len(L)):
                    c, d = L[i], L[j]; total += 1
                    groots, comp = graph(((a, b), (c, d)))
                    croots = groots
                    cov = []
                    for r, S in comp.items():
                        if r in croots: cov += [x for x in S if x in rows]
                    nrows = len(cov); hist[nrows] += 1
                    assert nrows <= 2, ("R059", A, B, monos[c], monos[d])
                    if ELIM: assert elim_rows(((a, b), (c, d))) == nrows
                    dis1 = not shares(c, d); e0 = typ[a] == typ[b]; e1 = typ[c] == typ[d]
                    if e0 and e1: assert nrows == 0; cnt["equal/equal types (Lemma Z): 0 rows"] += 1
                    if e0 != e1:
                        cnt["mixed equal/different, rows %d" % nrows] += 1
                        if e0: lemmaM((a, b), (c, d), cov)
                        else: lemmaM((c, d), (a, b), cov)
                    if dis0: analyse(a, b, c, d, nrows, groots, comp)
                    if dis1: analyse(c, d, a, b, nrows, groots, comp)
                    if not dis0 and not dis1: cnt["both pairs share (R058), rows %d" % nrows] += 1
                    if nrows == 2: assert not dis0 and not dis1
print("p = %d, lambda = %d: %d configurations, rows histogram %s, 0 violations%s" % (p, lam, total, dict(sorted(hist.items())), " (elimination compared on every configuration)" if ELIM else ""))
for k in sorted(cnt): print("   %-48s %d" % (k, cnt[k]))
q = 12 * p * (p - 1)
assert cnt["Step 1: P = P'"] == q and cnt["Step 1: family (A)"] == q and cnt["Step 1: family (B)"] == 2 * q
print("   Step 1 counts equal 12p(p-1), 12p(p-1), 24p(p-1) = %d, %d, %d (both roles counted)" % (q, q, 2 * q))
