"""Auditor script, run 207 (audit pass 45), 2026-12-13.  python3 audit_r1665_r1684_pass45_c1497.py < list
Input: the lines '   BEST failure: codes a0 a1 a2 a3 ...' printed by './diag B all' (the 199 normal forms at d = 4 for which
no coordinate t satisfies 3 |Z_t| >= |Z|, i.e. the counterexamples to C1497).
(1) Brute-force recount of |Z| and |Z_t| from the definition (pairs (x, z), no rank computation).
(2) GL-invariant version of the step: a hyperplane U and a vector u outside U; Z_(U,u) = {(x, z) in U^2 : B(x, z) in {0, u}}
    (delete the coordinate of u in a basis consisting of u and a basis of U).  Is 3 |Z_(U,u)| >= |Z| for some (U, u)?"""
import sys, itertools
d = 4; P = [(i, j) for i in range(d) for j in range(i + 1, d)]
def bval(codes, x, z):
    r = 0
    for k in range(d):
        b = (x >> k & 1) & (z >> k & 1)
        for t, (i, j) in enumerate(P):
            if codes[k] >> t & 1: b ^= ((x >> i & 1) & (z >> j & 1)) ^ ((x >> j & 1) & (z >> i & 1))
        r |= b << k
    return r
par = lambda v: bin(v).count('1') & 1
bad_coord = 0; inv_fail = 0; n = 0; best_hist = {}
for line in sys.stdin:
    if 'BEST failure: codes' not in line: continue
    codes = [int(v) for v in line.split('codes')[1].split('|')[0].split()]
    if len(codes) != 4: continue
    n += 1
    tab = [[bval(codes, x, z) for z in range(16)] for x in range(16)]
    Z = sum(tab[x][z] == 0 for x in range(16) for z in range(16))
    zt = [sum((tab[x][z] & ~(1 << t)) == 0 for x in range(16) for z in range(16) if not (x >> t & 1) and not (z >> t & 1)) for t in range(d)]
    if 3 * max(zt) >= Z: bad_coord += 1
    best = 0
    for h in range(1, 16):                      # U = {x : h . x = 0}
        U = [x for x in range(16) if not par(h & x)]
        for u in range(1, 16):
            if not par(h & u): continue
            best = max(best, sum(tab[x][z] in (0, u) for x in U for z in U))
    key = (Z, max(zt), best); best_hist[key] = best_hist.get(key, 0) + 1
    if 3 * best < Z: inv_fail += 1
print('forms read %d; coordinate step holds after all (should be 0): %d; GL-invariant step fails: %d' % (n, bad_coord, inv_fail))
print('(|Z|, max_t |Z_t|, max_(U,u) |Z_(U,u)|): count', dict(sorted(best_hist.items())))
