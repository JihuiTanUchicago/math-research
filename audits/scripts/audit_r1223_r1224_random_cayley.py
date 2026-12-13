#!/usr/bin/env python3
"""Audit run 192: independent replication (other seeds, own code) of the random Cayley computations of
MILESTONE_B_FILTERS_CLAUDE.md Sections 82, 83 (rounds 1223, 1224).  H = Cay(Z_N, A), A symmetric, each pair {s, -s}
in A with probability 1/2.  omega(H) = 1 + omega(N(0)); a non-edge difference s is saturated iff
omega(N(0) cap N(s)) >= omega(H) - 1.  For every difference: number of K_2, K_3, K_4 inside N(0) cap N(s); ratio to the
mean over edge differences.  Clique numbers by audits/scripts/audit_r1205_r1210_clique.c.
usage: python3 audit_r1223_r1224_random_cayley.py ./mc"""
import sys, random, subprocess, math
mc = sys.argv[1]
def w_of(vs, A, N):
    if not vs: return 0
    txt = "%d\n" % len(vs) + "\n".join("".join("1" if A[(a - b) % N] else "0" for b in vs) for a in vs) + "\n"
    return int(subprocess.run([mc], input=txt, capture_output=True, text=True).stdout.split()[-1])
def counts(vs, A, N):
    idx = {v: i for i, v in enumerate(vs)}; n = len(vs)
    adj = [sum(1 << j for j in range(n) if A[(vs[i] - vs[j]) % N]) for i in range(n)]
    k2 = k3 = k4 = 0
    for i in range(n):
        hi = adj[i] >> (i + 1) << (i + 1); m = hi
        while m:
            j = (m & -m).bit_length() - 1; m &= m - 1; k2 += 1
            c = hi & adj[j] >> (j + 1) << (j + 1)
            while c:
                l = (c & -c).bit_length() - 1; c &= c - 1; k3 += 1
                k4 += bin(hi & adj[j] & adj[l] >> (l + 1) << (l + 1)).count("1")
    return k2, k3, k4
gm = {"sat": [[], [], []], "uni": [[], [], []]}; nonempty = 0; hosts = 0
for N in (211, 251, 307):
    for seed in range(4):
        rng = random.Random(1000 * N + seed); A = [0] * N
        for s in range(1, (N + 1) // 2):
            if rng.random() < 0.5: A[s] = A[N - s] = 1
        N0 = [y for y in range(1, N) if A[y]]; w = 1 + w_of(N0, A, N); hosts += 1
        edge, non, sat = [], [], []
        for s in range(1, (N + 1) // 2):
            cn = [y for y in N0 if A[(y - s) % N]]; c = counts(cn, A, N)
            if A[s]: edge.append(c)
            else:
                non.append(c)
                if w_of(cn, A, N) >= w - 1: sat.append(c)
        me = [sum(c[i] for c in edge) / len(edge) for i in range(3)]
        un = [sum(c[i] for c in non) / len(non) / me[i] for i in range(3)]
        line = "N %d seed %d: omega %d, non-edge differences %d, saturated %d (fraction %.3f); uniform ratios K2 %.3f K3 %.3f K4 %.3f" % (
            N, seed, w, len(non), len(sat), len(sat) / len(non), *un)
        for i in range(3): gm["uni"][i].append(un[i])
        if sat:
            nonempty += 1
            sr = [sum(c[i] for c in sat) / len(sat) / me[i] for i in range(3)]
            for i in range(3): gm["sat"][i].append(sr[i])
            line += "; saturated ratios K2 %.3f K3 %.3f K4 %.3f (max single K4 %.3f)" % (*sr, max(c[2] for c in sat) / me[2])
        print(line, flush=True)
g = lambda xs: math.exp(sum(map(math.log, xs)) / len(xs))
print("hosts %d, nonempty saturated class %d" % (hosts, nonempty))
print("geometric means, saturated: K2 %.3f K3 %.3f K4 %.3f ; uniform non-edge: K2 %.3f K3 %.3f K4 %.3f" % (
    *[g(x) for x in gm["sat"]], *[g(x) for x in gm["uni"]]))
