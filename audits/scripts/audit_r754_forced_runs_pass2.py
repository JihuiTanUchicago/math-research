#!/usr/bin/env python3
"""Second AI audit, run 332 (row 26c-21ag, follow-up asked by pass 1): typed runs of H_c' next to rank-2 values,
exhaustive on ABSTRACT segments v_0 - h_1 - v_1 - ... - h_m - v_m of type-c groups (index of h_t = t; c-vector of
a cell is {t} or 0; rules of each h_t: carrier at t and the pairing rule). A cell is forced-out if it vanishes or
is bad (non-vanishing with b-vector exactly {s}, s the index of a type-b group outside the segment).
 mode A (two forced groups facing each other): the cell of h_1 at v_0 and the cell of h_m at v_m are forced-out,
        h_2 .. h_{m-1} have non-vanishing cells. Claim: no solution (m >= 2).
 mode B (forced toward a rank-2 value): v_0 is nonzero inside a plane {a, b} of rank-2 indices, the cell of h_m
        at v_m is forced-out, h_1 .. h_{m-1} have non-vanishing cells. Claim: no solution (m >= 1).
 control: same without the pairing rule: solutions must exist.
Coordinates: 1..m groups, m+1, m+2 = a, b, m+3 = s. Usage: python3 audit_r754_forced_runs_pass2.py"""
import sys
def count(m, mode, pairing=True):
    D = m + 4; a, b, s = 1 << (m + 1), 1 << (m + 2), 1 << (m + 3); n = 0
    # state: list of b-vectors v_0..v_m and flags c[t][0], c[t][1] (c of h_t's cell at v_{t-1}, v_t nonzero?)
    def okg(t, bl, cl, br, cr):
        i = 1 << t
        if not ((bl & i and cl) or (br & i and cr)): return False
        if pairing:
            for l in range(D):
                if l != t and ((bl >> l) & 1 and cl) != ((br >> l) & 1 and cr): return False
        return True
    def forced_out(bv, c): return bv == 0 or not c or bv == s
    def rec(t, vprev):
        nonlocal n
        if t > m: n += 1; return
        for bv in range(1 << D):
            for cl in (0, 1):
                for cr in (0, 1):
                    if not okg(t, vprev, cl, bv, cr): continue
                    first_forced = (mode == 'A' and t == 1)
                    if first_forced and not forced_out(vprev, cl): continue
                    if t == m and not forced_out(bv, cr): continue
                    if not first_forced and not (vprev and cl): continue          # cell at v_{t-1} non-vanishing
                    if t != m and not (bv and cr): continue                        # cell at v_t non-vanishing
                    rec(t + 1, bv)
    for v0 in range(1 << D):
        if mode == 'B' and (v0 == 0 or v0 & ~(a | b)): continue
        rec(1, v0)
    return n
for m in (1, 2, 3):
    print('m=%d  A: %d  B: %d   control without pairing  A: %d  B: %d' % (m, count(m, 'A') if m > 1 else -1, count(m, 'B'), count(m, 'A', False) if m > 1 and m < 3 else -1, count(m, 'B', False) if m < 3 else -1))
