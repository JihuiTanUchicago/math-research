#!/usr/bin/env python3
"""Second AI audit, run 330 (pass 2 of rounds 714 to 729): input side of the censuses of rounds 721 / 722.
Counts, for d = 4 and d = 5: b-matchings up to the symmetry of the group structure (orbit representatives)
times all c-matchings; supports that are linear and connected (cells joined when they share an a-, b- or
c-value); among them those without a perfect induced matching (brute force over the 2^d selections).
Claimed in the proof file: d = 4: 10 orbits, 3321 connected linear, 1745 without PIM;
                           d = 5: 16 orbits, 64341 connected linear, 43095 without PIM.
The SAT / propagation side (which no-PIM supports have a pattern) is NOT reproduced here.
Usage: python3 -u audit_r721_r722_counts_pass2.py 4|5"""
import sys, itertools
from audit_r708_r713_pass2 import matchings, orbit_reps, support, is_pim
d = int(sys.argv[1]); ms = matchings(d); reps = orbit_reps(d, ms)
conn = nopim = 0
for mb in reps:
    for mc in ms:
        s = support(d, mb, mc)
        if s is None: continue
        Z = s[0]; par = list(range(2 * d))
        def f(x):
            while par[x] != x: par[x] = par[par[x]]; x = par[x]
            return x
        for u in range(d): par[f(2 * u)] = f(2 * u + 1)
        for u, v in mb + mc: par[f(u)] = f(v)
        if len({f(x) for x in range(2 * d)}) > 1: continue
        conn += 1
        G = [[z for z in Z if z[0] == p] for p in range(d)]
        if not any(is_pim(Z, pk) for pk in itertools.product(*G)): nopim += 1
print('d = %d: matchings %d, b-orbits %d, connected linear supports %d, without PIM %d' % (d, len(ms), len(reps), conn, nopim))
