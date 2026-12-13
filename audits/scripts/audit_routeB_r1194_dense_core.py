#!/usr/bin/env python3
# Audit run 191 (second AI audit). Independent exact reimplementation of the dense-core search of
# proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 53 (round 1194, experiments/s41/r1194_dense_core.py), and a test of
# Conjecture DC stated there and in OPEN_PROBLEMS.md.
#
# Model (SPW, Sections 46, 47): part a of weight wa, q dense parts of weight w = (1 - wa)/q, density eps between a
# and a dense part, p between two dense parts, 0 inside a part. Rooted pattern R on roots v = 0, u = 1 and r extras,
# vu not an edge. Rooted densities: planted (v, u in a), host (v in a, u in a dense part b).
#
# Method (different from the author's float tables over all (q+1)^r labellings): labellings are grouped into classes
# under permutations of the dense parts (each extra is 'a' or a block of a set partition; in the host case one block
# may be the part b of u); the density is then an exact rational, and q enters only through falling factorials.
# Standard library only.  Usage:  python3 audit_routeB_r1194_dense_core.py           (r = 4, exhaustive, about 30 s)
#                                  python3 audit_routeB_r1194_dense_core.py 5 wheel   (q = 3: the 5-wheel with u on the rim)
#                                  python3 audit_routeB_r1194_dense_core.py 0 join    (family K_(q-2) join C_5, q = 2..6, brute force)
import sys, itertools
from fractions import Fraction as F

r = int(sys.argv[1]) if len(sys.argv) > 1 else 4
MODE = sys.argv[2] if len(sys.argv) > 2 else 'all'
nodes = r + 2
pairs = [(i, j) for i in range(nodes) for j in range(i + 1, nodes) if (i, j) != (0, 1)]
PI = {e: t for t, e in enumerate(pairs)}

def classes():
    """label classes of the extras: tuple of 'a' (= -1) or block index 0.. in restricted growth order"""
    out = []
    def rec(i, cur, nb):
        if i == r:
            out.append(tuple(cur)); return
        cur.append(-1); rec(i + 1, cur, nb); cur.pop()
        for b in range(nb + 1):
            cur.append(b); rec(i + 1, cur, max(nb, b + 1)); cur.pop()
    rec(0, [], 0)
    return out

def masks(lab_u, cl, bblock):
    """zero mask and eps mask of the pairs; labels: -1 = a, block index, bblock = block equal to the part of u (host)"""
    lab = [-1, lab_u] + list(cl)
    z = e = 0
    for (i, j), t in PI.items():
        li, lj = lab[i], lab[j]
        if li == -1 and lj == -1: z |= 1 << t
        elif li == -1 or lj == -1: e |= 1 << t
        elif li == lj: z |= 1 << t
    return z, e

CL = classes()
PLANTED = []   # (zmask, emask, number of a-extras, number of blocks)
HOST = []      # (zmask, emask, number of a-extras, number of blocks other than b)
for cl in CL:
    na = sum(1 for x in cl if x == -1); nb = (max(cl) + 1) if any(x >= 0 for x in cl) else 0
    z, e = masks(-1, cl, None); PLANTED.append((z, e, na, nb))
    # host: u in part b, encoded as an extra block index 99; either no block of the extras is b, or exactly one is
    z, e = masks(99, cl, None); HOST.append((z, e, na, nb, False))
    for b in range(nb):
        cl2 = tuple(99 if x == b else x for x in cl)
        z, e = masks(99, cl2, None); HOST.append((z, e, na, nb - 1, True))

def falling(q, c):
    x = 1
    for i in range(c): x *= (q - i)
    return x

def connected_with_vu(mask):
    adj = {i: set() for i in range(nodes)}
    adj[0].add(1); adj[1].add(0)
    for (i, j), t in PI.items():
        if mask >> t & 1: adj[i].add(j); adj[j].add(i)
    seen = {0}; st = [0]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    return len(seen) == nodes

UM = sum(1 << t for e, t in PI.items() if 1 in e)
PATS = [m for m in range(1, 1 << len(pairs)) if m & UM and connected_with_vu(m)] if MODE == 'all' else []
POP = {m: bin(m).count('1') for m in PATS}

def polys(mask):
    """planted and host densities as dicts key -> count; key = (na, n_eps_edges, nblocks[, uses_b])"""
    P = {}; H = {}
    for z, e, na, nb in PLANTED:
        if mask & z: continue
        k = (na, bin(mask & e).count('1'), nb); P[k] = P.get(k, 0) + 1
    for z, e, na, nb, ub in HOST:
        if mask & z: continue
        k = (na, bin(mask & e).count('1'), nb, ub); H[k] = H.get(k, 0) + 1
    return P, H

POLY = {}
POLY.update({m: polys(m) for m in PATS})

def dens(mask, q, wa, eps, p):
    w = (1 - wa) / q; ne = POP[mask]; P, H = POLY[mask]
    pl = sum(c * falling(q, nb) * wa**na * w**(r - na) * eps**k * p**(ne - k) for (na, k, nb), c in P.items())
    ho = sum(c * falling(q - 1, nb) * wa**na * w**(r - na) * eps**k * p**(ne - k) for (na, k, nb, ub), c in H.items())
    return pl, ho

def edges(mask): return [e for e, t in PI.items() if mask >> t & 1]

def chi_Nu(mask):
    """chromatic number of the subgraph induced on N(u)"""
    E = edges(mask); Nu = sorted({a + b - 1 for (a, b) in E if 1 in (a, b)})
    EE = [(a, b) for (a, b) in E if a in Nu and b in Nu]
    for c in range(1, len(Nu) + 1):
        for col in itertools.product(range(c), repeat=len(Nu)):
            d = dict(zip(Nu, col))
            if all(d[a] != d[b] for a, b in EE): return c
    return 0

def q_colourable_without_v(mask, q):
    """is R - v properly q-colourable (all vertices in dense parts, u included)?"""
    E = [(a, b) for (a, b) in edges(mask) if a != 0]
    for col in itertools.product(range(q), repeat=nodes - 2):       # colour of u fixed to 0 by symmetry
        c = (0,) + col
        if all(c[a - 1] != c[b - 1] for a, b in E): return True
    return False

def forced_all_q_on_Nu(mask, q):
    """True iff every planted labelling of positive weight uses all q dense parts on N(u)"""
    E = edges(mask); Nu = sorted({a + b - 1 for (a, b) in E if 1 in (a, b)})
    if len(Nu) < q: return False
    for cl in CL:
        z, e = masks(-1, cl, None)
        if mask & z: continue
        nb = (max(cl) + 1) if any(x >= 0 for x in cl) else 0
        if nb > q: continue
        if len({cl[x - 2] for x in Nu}) < q: return False
    return True

def brute(nv, E, q, wa, eps, p, lab_u):
    """exact rooted density by backtracking over all labellings of the extras 2..nv-1 (0 = a, 1..q dense)"""
    w = (1 - wa) / q; lab = [0, lab_u] + [None] * (nv - 2)
    back = {x: [a + b - x for (a, b) in E if x in (a, b) and a + b - x < x] for x in range(nv)}
    def rec(x, wt):
        if x == nv: return wt
        tot = F(0)
        for l in range(q + 1):
            f = wa if l == 0 else w; ok = True
            for y in back[x]:
                ly = lab[y]
                if l == ly: ok = False; break
                f *= eps if (l == 0 or ly == 0) else p
            if ok:
                lab[x] = l; tot += rec(x + 1, wt * f)
        lab[x] = None
        return tot
    return rec(2, F(1))

if MODE == 'join':
    # R_q: clique K on q - 2 extras joined to the 5-cycle u - x1 - x2 - x3 - x4 - u; v adjacent to K, x1, x3, x4 (not x2).
    # Claim (auditor): planted/host = q w / wa + 2 q (eps/p)^q = (1 - wa)/wa + 2 q (eps/p)^q, and chi(R[N(u)]) = q - 1.
    for q in (2, 3, 4, 5, 6):
        K = list(range(2, q)); x1, x2, x3, x4 = q, q + 1, q + 2, q + 3; nv = q + 4
        E = [(a, b) for a in K for b in K if a < b] + [(a, c) for a in K for c in (1, x1, x2, x3, x4)]
        E += [(1, x1), (x1, x2), (x2, x3), (x3, x4), (1, x4)] + [(0, a) for a in K + [x1, x3, x4]]
        E = [tuple(sorted(e)) for e in E]
        for wa, eps, p in [(F(3, 10), F(3, 10), F(3, 5)), (F(3, 10), F(1, 10), F(7, 10)), (F(9, 20), F(1, 4), F(3, 5))]:
            pl = brute(nv, E, q, wa, eps, p, 0); ho = brute(nv, E, q, wa, eps, p, 1)
            pred = (1 - wa) / wa + 2 * q * (eps / p)**q
            print(f"q={q} ({nv - 2} extras, {len(E)} edges, C(q,2) = {q * (q - 1) // 2}) wa={wa} eps={eps} p={p}: planted/host = {pl / ho} = "
                  f"{float(pl / ho):.4f}; formula {float(pred):.4f}; equal: {pl / ho == pred}; N(u) = K_(q-2) joined to two non-adjacent vertices, chi = {q - 1}")
    sys.exit()
if MODE == 'wheel':
    assert r == 5
    # extras 2 = hub, rim cycle u(1) - 3 - 4 - 5 - 6 - u; hub adjacent to all rim vertices
    W = [(1, 2), (1, 3), (1, 6), (3, 4), (4, 5), (5, 6), (2, 3), (2, 4), (2, 5), (2, 6)]
    for extra, name in [([], "v isolated"), ([(0, 4)], "v ~ one rim vertex"), ([(0, 2)], "v ~ hub")]:
        m = sum(1 << PI[e] for e in W + extra); POP[m] = bin(m).count('1'); POLY[m] = polys(m)
        for wa, eps, p in [(F(3, 10), F(3, 10), F(3, 5)), (F(1, 5), F(3, 10), F(3, 5)), (F(1, 10), F(1, 4), F(3, 5)),
                           (F(1, 20), F(1, 10), F(3, 5))]:
            pl, ho = dens(m, 3, wa, eps, p)
            print(f"q=3 5-wheel, u on the rim, {name}, {POP[m]} edges: wa={wa} eps={eps} p={p}: planted/host = "
                  f"{float(pl / ho):.4f}; chi(R[N(u)]) = {chi_Nu(m)}; R - v 3-colourable: {q_colourable_without_v(m, 3)}")
    sys.exit()
print(f"r = {r}: {len(PATS)} connected rooted patterns (connectivity counted with vu), {len(CL)} planted label classes, "
      f"{len(HOST)} host label classes")
print("--- (1) Section 53 reproduced exactly")
for q, wa, eps, p in [(4, F(3, 10), F(1, 4), F(3, 5)), (4, F(3, 10), F(3, 10), F(3, 5)), (6, F(3, 10), F(3, 10), F(7, 10))]:
    best = (F(0), None); ninf = 0; nviol = 0; chis = {}
    for m in PATS:
        pl, ho = dens(m, q, wa, eps, p)
        if ho == 0:
            ninf += pl > 0; continue
        ra = pl / ho
        if ra > best[0]: best = (ra, m)
        if ra > 1:
            nviol += 1; c = chi_Nu(m); chis[c] = chis.get(c, 0) + 1
    print(f"q={q} wa={wa} eps={eps} p={p}: host density 0 and planted > 0: {ninf}; max finite ratio {best[0]} = "
          f"{float(best[0]):.4f} at {edges(best[1])}; patterns with ratio > 1: {nviol}, chromatic number of R[N(u)]: {chis}")
print("--- (2) Conjecture DC for other (q, wa), eps <= p/2: violators with chi(R[N(u)]) < q")
for q, wa, eps, p in [(2, F(3, 10), F(3, 10), F(3, 5)), (2, F(1, 5), F(3, 10), F(3, 5)), (2, F(1, 10), F(1, 4), F(3, 5)),
                      (3, F(3, 10), F(3, 10), F(3, 5)), (3, F(1, 5), F(3, 10), F(3, 5)), (3, F(1, 10), F(1, 4), F(3, 5)),
                      (3, F(1, 20), F(3, 10), F(3, 5)),
                      (4, F(1, 5), F(3, 10), F(3, 5)), (4, F(1, 10), F(3, 10), F(3, 5)), (4, F(1, 20), F(1, 10), F(3, 5)),
                      (5, F(1, 20), F(3, 10), F(3, 5))]:
    nviol = 0; bad = []; best = (F(0), None); ncol = 0
    for m in PATS:
        pl, ho = dens(m, q, wa, eps, p)
        if ho == 0: continue
        ra = pl / ho
        if ra > best[0]: best = (ra, m)
        if ra > 1:
            nviol += 1; ncol += q_colourable_without_v(m, q)
            if chi_Nu(m) < q: bad.append((ra, POP[m], m))
    line = (f"q={q} wa={wa} eps={eps} p={p}: max ratio {float(best[0]):.4f}; ratio > 1: {nviol}; "
            f"of these with chi(R[N(u)]) < q: {len(bad)}; with R - v q-colourable (auditor variant DC' fails): {ncol}")
    if bad:
        notforced = sum(1 for ra, ne, m in bad if not forced_all_q_on_Nu(m, q))
        ra, ne, m = min(bad, key=lambda t: (t[1], -t[0]))
        line += (f" (labels of N(u) not even forced by the whole pattern to use all q parts: {notforced});\n"
                 f"      fewest edges: {ne} edges, ratio {ra} = {float(ra):.4f}, edges {edges(m)}, "
                 f"chi(R[N(u)]) = {chi_Nu(m)}, forced by the whole pattern: {forced_all_q_on_Nu(m, q)}")
        ra, ne, m = max(bad)
        line += f"\n      largest ratio: {float(ra):.4f}, {ne} edges, edges {edges(m)}, chi(R[N(u)]) = {chi_Nu(m)}"
    print(line)
if r == 4:
    print("--- (3) hand example (q = 2): u ~ x1, x2; path x1 - y - z - x2; v ~ y, z.  Closed form w^2 p^2 / (wa (wa eps^2 + w p^2))")
    m = sum(1 << PI[e] for e in [(1, 2), (1, 3), (2, 4), (4, 5), (3, 5), (0, 4), (0, 5)])
    for wa, eps, p in [(F(3, 10), F(3, 10), F(3, 5)), (F(1, 5), F(3, 10), F(3, 5)), (F(1, 5), F(1, 10), F(3, 5))]:
        pl, ho = dens(m, 2, wa, eps, p); w = (1 - wa) / 2
        cf = w * w * p * p / (wa * (wa * eps * eps + w * p * p))
        print(f"   wa={wa} eps={eps} p={p}: exact ratio {pl / ho} = {float(pl / ho):.4f}; closed form {float(cf):.4f}; "
              f"chi(R[N(u)]) = {chi_Nu(m)}")
