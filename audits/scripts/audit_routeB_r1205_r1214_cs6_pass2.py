#!/usr/bin/env python3
"""Audit run 352, row 26c-5zg (rounds 1205 to 1214), pass 2. Written from the definitions only.
H_p = Cay(Z_p, Z_p^* minus C_0), C_0 = sextic residues, p = 1 mod 12 (CS6 hosts of Section 64).
(1) clique number w(H_p) = independence number of GP(p, 6), by a maximum-independent-set search on the sparse graph
    (not the clique code of run 74); k = w + 1; K_k-saturation: the common neighbourhood of 0 and 1 in H_p contains a
    K_(k-2) (one non-edge suffices: the maps x -> a x + b, a in C_0, are automorphisms, transitive on non-edges).
(2) Auditor Lemma CM of run 74: codegree margin = max_{e != 0} (e, e) - (0, 0) - 2, against direct counts.
(3) Orbital constants C_P(H) of Lemma VLAM (R287) for P = K_3, K_4 (averages over ALL neighbours in the denominator).
Usage: python3 audit_routeB_r1205_r1214_cs6_pass2.py [primes ...]   (default 61 73 97)
"""
import sys
sys.setrecursionlimit(10000)
def prim_root(p):
    fs = [q for q in range(2, p) if (p - 1) % q == 0 and all(q % r for r in range(2, q))]
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fs): return g
def mis(adj, S):
    """size of a maximum independent set of the graph induced on bitmask S (adj: list of bitmasks)."""
    best = 0
    def rec(S, size):
        nonlocal best
        while True:
            if not S:
                if size > best: best = size
                return
            if size + bin(S).count("1") <= best: return
            # pick vertex of maximum degree in S; take degree <= 1 vertices greedily
            T = S; vmax = -1; dmax = -1; forced = -1
            while T:
                v = (T & -T).bit_length() - 1; T &= T - 1
                d = bin(adj[v] & S).count("1")
                if d <= 1: forced = v; break
                if d > dmax: dmax = d; vmax = v
            if forced >= 0:
                S &= ~(adj[forced] | (1 << forced)); size += 1; continue
            break
        rec(S & ~(adj[vmax] | (1 << vmax)), size + 1)
        rec(S & ~(1 << vmax), size)
    rec(S, 0); return best
for p in ([int(a) for a in sys.argv[1:]] or [61, 73, 97]):
    g = prim_root(p); cls = {}
    x = 1
    for i in range(p - 1): cls[x] = i % 6; x = x * g % p
    C0 = [x for x in range(1, p) if cls[x] == 0]
    gp = [sum(1 << ((v + c) % p) for c in C0) for v in range(p)]           # GP(p, 6): edges = differences in C_0
    full = (1 << p) - 1
    H = [full & ~gp[v] & ~(1 << v) for v in range(p)]
    w = mis(gp, full); k = w + 1
    W = H[0] & H[1]                                                         # 0 and 1 are non-adjacent in H (1 in C_0)
    sat = mis(gp, W) >= k - 2
    # codegrees and edges in the common neighbourhood, one representative per class
    cod = {}; edg = {}
    for c in range(6):
        xr = next(x for x in range(1, p) if cls[x] == c)
        cn = H[0] & H[xr]; cod[c] = bin(cn).count("1")
        edg[c] = sum(bin(H[v] & cn).count("1") for v in range(p) if cn >> v & 1) // 2
    cyc = [sum(1 for z in range(1, p - 1) if cls[z] == e and cls[z + 1] == e) for e in range(6)]
    cm_direct = max(cod[c] for c in range(1, 6)) - cod[0]
    cm_lemma = max(cyc[1:]) - cyc[0] - 2
    f = (p - 1) // 6
    cm_formula_ok = all(cod[c] == p - 2 - 2 * f + 2 * (c == 0) + cyc[(0 - c) % 6] for c in range(6))
    tm = max(edg[c] for c in range(1, 6)) - edg[0]
    CK3 = cod[0] / (sum(cod[c] for c in range(1, 6)) / 5.0)
    CK4 = edg[0] / (sum(edg[c] for c in range(1, 6)) / 5.0)
    print("p = %d (g = %d): w = %d, k = %d, w/sqrt(p) = %.2f, saturated %s; codegree margin %d (Lemma CM: %d, formula for all classes %s); "
          "rooted-edge margin %d; C_K3 = %.4f, C_K4 = %.4f" % (p, g, w, k, w / p ** 0.5, sat, cm_direct, cm_lemma, cm_formula_ok, tm, CK3, CK4))
