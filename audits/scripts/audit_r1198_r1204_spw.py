#!/usr/bin/env python3
"""Audit run 73: MILESTONE_B_FILTERS_CLAUDE.md Sections 57 to 63 (rounds 1198 to 1204).
Modes:
  rec  : example E2 against the recursion step of Lemma REC (R285): D = OR of all pairs inside V0, |V0| = r
         (single-pair terms, pairwise disjoint: Delta_0 = 0, Pi_0 = 0, kappa_0 = 1, bottom constant C_edge = 1),
         exact group constant C(level 0) = planted creation rate / Russo-weighted host pivotal rate.
  add  : example E1 against Lemma ADD (R286): D = [deg_W(u) >= t] OR [deg_W(v) >= t] OR x_uv (stars and one pair),
         one level; rigorous bounds, valid for all p in [p0, p1], on n*disc (below), n*host pivotal rate (above),
         n*Err (above), in exact rational arithmetic.
  vtw  : recheck of the circulant examples of Sections 61 and 63 (saturation, codegree and rooted-triangle margins).
Python 3 standard library only.  Usage: python3 audit_r1198_r1204_spw.py rec|add|vtw
"""
import sys
from fractions import Fraction as F
from math import comb, factorial
from itertools import combinations

def compositions(n, k):
    if k == 1:
        yield (n,); return
    for i in range(n + 1):
        for rest in compositions(n - i, k - 1):
            yield (i,) + rest

def rec(q=4, wa=F(3, 10), rho=F(1, 2), p=F(3, 5)):
    w = (1 - wa) / q; eps = rho * p
    norm = 2 * wa * (1 - wa) * rho + (1 - wa) ** 2 * (1 - F(1, q))
    print(f"E2: q={q} w_a={wa} rho={rho} p={p}; C_UNI={float(2*max(1,1/rho)/(wa*(1-wa))):.2f}; C_edge=1; Delta=Pi=0")
    for r in range(2, 15):
        planted = F(0); host = F(0); wmin = None; wmax = None
        for c in compositions(r, q + 1):
            n0 = c[0]; d = c[1:]
            mult = factorial(r)
            for x in c: mult //= factorial(x)
            wt = mult * wa ** n0 * w ** (r - n0)
            sd = n0 * (r - n0)                       # sparse-dense pairs
            dd = sum(d[i] * d[j] for i in range(q) for j in range(i + 1, q))
            none = (1 - eps) ** sd * (1 - p) ** dd  # Pr[D = 0 | L]
            wmin = none if wmin is None else min(wmin, none); wmax = none if wmax is None else max(wmax, none)
            planted += wt * comb(n0, 2) * none
            # Russo pivotal: all other pairs absent
            if sd: host += wt * sd * rho * none / (1 - eps)
            if dd: host += wt * dd * none / (1 - p)
        C0 = (planted / wa ** 2) / (host / norm)
        print(f"  r={r:2d}  n*disc={float(planted/wa**2):.4e}  n*host={float(host/norm):.4e}  C(level 0)={float(C0):10.3f}"
              f"  omega={float(wmax/wmin):.3e}")

def binpmf(n, a, k): return comb(n, k) * a ** k * (1 - a) ** (n - k)
def bin_lt(n, a, t): return sum(binpmf(n, a, k) for k in range(0, t))
def bin_ge(n, a, t): return 1 - bin_lt(n, a, t)

def add(q=4, wa=F(3, 10), rho=F(1, 10), p0=F(11, 20), p1=F(13, 20)):
    w = (1 - wa) / q
    norm = 2 * wa * (1 - wa) * rho + (1 - wa) ** 2 * (1 - F(1, q))
    CU = 2 * max(1, 1 / rho) / (wa * (1 - wa)) / (1 - p1)      # generous: C_UNI / (1 - p1)
    Cstar = norm / (rho * wa * (1 - wa))
    print(f"E1: q={q} w_a={wa} rho={rho} p in [{p0},{p1}]; C_edge=1, C_star<={float(Cstar):.2f}, "
          f"generous constant C_UNI/(1-p1)={float(CU):.1f}")
    a0 = lambda p: (1 - wa) * rho * p                 # u sparse: Pr[u ~ w]
    a1 = lambda p: wa * rho * p + (1 - wa - w) * p    # u dense
    for h in (50, 100, 200, 400):
        t = (3 * h) // 20
        # lower bound on n*disc (only the planted pair uv, both gates fail), for all p <= p1
        disc_lb = 1 - 2 * bin_ge(h, a0(p1), t)
        # upper bound on n*host pivotal rate, all p in [p0, p1]:
        #  j = uv host (an endpoint dense, its gate fails): <= 2 (1 - wa) Pr[Bin(h, a1(p0)) < t]
        #  j = uw or vw (2h pairs, beta <= 1): deg_{W-w} = t - 1:
        #       <= wa Pr[Bin(h-1, a0(p1)) >= t-1] + (1 - wa) Pr[Bin(h-1, a1(p0)) <= t-1]
        host_ub = (2 * (1 - wa) * bin_lt(h, a1(p0), t)
                   + 2 * h * (wa * bin_ge(h - 1, a0(p1), t - 1) + (1 - wa) * bin_lt(h - 1, a1(p0), t))) / norm
        # upper bound on n*Err: ALL planted creations of star terms (with multiplicity) + uv created with a gate on
        err_ub = 2 * bin_ge(h, a0(p1), t) + 2 * h * comb(h - 1, t - 1) * a0(p1) ** (t - 1)
        rhs = CU * host_ub + err_ub
        print(f"  h={h:3d} t={t:2d}: n*disc >= {float(disc_lb):.6f};  n*host_piv <= {float(host_ub):.3e};  "
              f"n*Err <= {float(err_ub):.3e};  C*host+Err <= {float(rhs):.3e};  ADD violated: {disc_lb > rhs}")

def circ(n, S):
    S = set(S) | {(-s) % n for s in S}
    return [set((v + s) % n for s in S) for v in range(n)]
def clique_number(adj, n):
    best = 0
    def ext(R, P):
        nonlocal best
        if len(R) > best: best = len(R)
        if len(R) + len(P) <= best: return
        P = sorted(P)
        for i, v in enumerate(P):
            ext(R + [v], set(P[i + 1:]) & adj[v])
    ext([0], set(adj[0]))        # vertex-transitive: a maximum clique through 0
    return best
def has_clique(adj, verts, size):
    if size == 0: return True
    verts = sorted(verts)
    for i, v in enumerate(verts):
        if len(verts) - i < size: return False
        if has_clique(adj, set(verts[i + 1:]) & adj[v], size - 1): return True
    return False
def vtw():
    for n, S in [(17, [1,2,3,4,5,8]), (18, [1,2,4,5,6,7,9]), (13, [1,2,3,5]), (31, [1,2,3,4,6,8,12,14,15]),
                 (33, [2,3,4,6,7,10,11,12,14,16]), (35, [2,5,6,7,8,9,11,13,15,16,17])]:
        adj = circ(n, S); om = clique_number(adj, n); k = om + 1
        non = [j for j in range(1, n) if j not in adj[0]]
        sat = all(has_clique(adj, adj[0] & adj[j], k - 2) for j in non)
        cod = lambda j: len(adj[0] & adj[j])
        tri = lambda j: sum(1 for x, y in combinations(sorted(adj[0] & adj[j]), 2) if y in adj[x])
        cm = max(cod(j) for j in adj[0]) - max(cod(j) for j in non)
        tm = max(tri(j) for j in adj[0]) - max(tri(j) for j in non)
        print(f"  C_{n}({S}): omega={om}, k={k}, K_k-saturated={sat}, codegree margin={cm}, triangle margin={tm}")

if __name__ == "__main__":
    {"rec": rec, "add": add, "vtw": vtw}[sys.argv[1]]()
