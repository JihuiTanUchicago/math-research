#!/usr/bin/env python3
"""Audit run 75: a monotone test on VTW blow-ups that uses twins to MOVE the planted pair (twin transfer).
  f_{u,v}(X) = OR over u' of ( x_{u'v} AND [codeg_X(u, u') >= theta] ),  u, v fixed vertices.
Twins u' of u (same blob) have codegree about p^2 deg(H) B, the largest possible, so for p in a window at the lower
end of [p0, p1] the certified u' are exactly the twins.  If (u, v) is of planted type, f(X) = 0 and each of the B
planted-type pairs (u', v), u' in blob(u), turns f on.  The script draws (labels, p, X), and computes the exact
LOWER bound for the discrepancy given X:  [f(X) = 0] * #{certified u' with (u', v) of planted type} / n_pl.
It prints Delta * n_H * disc, the constant C needed in the host-domination target disc <= C / (Delta n_H).
usage: audit_vtw_twin_transfer.py n S(comma list, half of the connection set) B samples seed
Standard library only."""
import sys, random
def main():
    n = int(sys.argv[1]); S0 = [int(x) for x in sys.argv[2].split(',')]; B = int(sys.argv[3]); T = int(sys.argv[4])
    random.seed(int(sys.argv[5]))
    S = set(S0) | set((-s) % n for s in S0)
    A = [[1 if (b - a) % n in S else 0 for b in range(n)] for a in range(n)]
    deg = len(S); cods = sorted(set(sum(A[0][t] * A[x][t] for t in range(n)) for x in range(1, n)))
    m = n * B; p0, p1 = 0.4, 0.6
    npl = (n * (n - 1 - deg) // 2) * B * B; nH = (n * deg // 2) * B * B
    print(f"host C_{n}({sorted(S)}) deg {deg}, codegrees of distinct label pairs {cods}; B {B}, m {m}, n_pl {npl}, n_H {nH}")
    thetas = [int(c * deg * B) for c in (0.12, 0.14, 0.16, 0.18, 0.20, 0.22)]
    acc = {th: 0.0 for th in thetas}; typ = 0
    for _ in range(T):
        lab = [i // B for i in range(m)]; random.shuffle(lab)
        p = p0 + (p1 - p0) * random.random()
        blobs = [[] for _ in range(n)]
        for i, l in enumerate(lab): blobs[l].append(i)
        adj = [0] * m
        for a in range(n):
            for b in range(a + 1, n):
                if not A[a][b]: continue
                for x in blobs[a]:
                    for y in blobs[b]:
                        if random.random() < p:
                            adj[x] |= 1 << y; adj[y] |= 1 << x
        u, v = 0, 1
        planted_uv = (lab[u] != lab[v] and not A[lab[u]][lab[v]])
        typ += planted_uv
        cod = [bin(adj[u] & adj[w]).count('1') for w in range(m)]
        cod[u] = bin(adj[u]).count('1')
        for th in thetas:
            cert = [w for w in range(m) if cod[w] >= th and w != v]
            if any((adj[v] >> w) & 1 for w in cert): continue          # f(X) = 1
            flips = sum(1 for w in cert if lab[w] != lab[v] and not A[lab[w]][lab[v]])
            acc[th] += flips / npl
    print(f"  samples {T}, fraction with (u, v) of planted type {typ / T:.3f}")
    for th in thetas:
        d = acc[th] / T
        print(f"  theta {th} ({th / (deg * B):.2f} deg B): disc >= {d:.3e};  Delta n_H disc >= {(p1 - p0) * nH * d:.3f};  C(m,2) disc >= {m * (m - 1) / 2 * d:.3f}")
main()
