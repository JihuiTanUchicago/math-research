#!/usr/bin/env python3
"""Second AI audit, run 332 (pass 2 of row 26c-21af): the LOCAL statements of rounds 751 to 753 (Lemma S2, Lemma S
in the form used, 'at most one degenerate cell', R168 Steps 1 to 4) tested exhaustively on the ABSTRACT owner
pair, written from the statements only (no support sampler, no solver of an earlier run).
Model: three groups with two cells each: p (SDR index 0, rank 2, plane {0, 1}), p' = q_p (index 1, rank 2, plane
{1, 2}), q' = q_p' (index 2, typed b or c). Coordinates 3 .. D-1 stand for indices of groups outside the model.
ALL sharing patterns among the six cells are enumerated: a matching on the cells for the b-values and one for the
c-values (value degree <= 2), partners in different groups, no two cells sharing both values (linear support).
For each pattern ALL support patterns of the value vectors are enumerated that satisfy, for each of the three
groups, case zeroing, the diagonal carrier at the indices of the case and the off-diagonal pairing rule. Values
held by one model cell may be shared with outside groups, whose rules are not imposed: a relaxation, so what
holds for all model solutions holds for all reduced solutions with exactly such a pair (and for any reduced
solution containing such a triple of groups, for the statements that mention only these groups).
Checks (counters must be 0 unless marked info):
 F1      a rank-2 cell vanishes
 S2      a value shared by p and p' has support != {1}
 deg2    p has two degenerate cells (support of b or c exactly {1}); deg2p: p' has two (support exactly {2})
 lemS    b_x = {1} but not (c_y = {0} and 1 in c_x), and dually
 st1a    p has no degenerate cell and shares a value with p'
 st1b    p has no degenerate cell and q' (non-vanishing cells, right type) joins a value of p to a value of p'
 st1c    x degenerate and y shares a value with p'
 st1d    x degenerate and q' (non-vanishing cells) joins a value of y to a value of p'
 st2     through-contact of w with x (q' joins the f-value of w to the f-value of x, non-vanishing cells) but the
         f-vector of w is not {1, 2};   st2b: q' of type b joins c_w to c_x but c_x is not {1} (and dually)
 qvan    killer configuration in which a cell of q' on the through side vanishes (info: then the killer is only
         structural; pass 1 claims this cannot occur)
 C1      two killers;   C2  shape of w-bar wrong (through side {2}, direct side {1, 2}; w: direct {1}, through {1, 2})
 st4x    killer and a non-vanishing cell of q' shares the direct-side value of w-bar (cross contact)
 kk      killer with both sides direct or both through
Usage: python3 audit_r751_r753_ownerpair_pass2.py [D]     (default D = 4; add 'nopair' for the control)"""
import itertools, sys
D = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 4
PAIR = 'nopair' not in sys.argv
FULL = (1 << D) - 1
edges = [(a, b) for a in range(6) for b in range(a + 1, 6) if a // 2 != b // 2]
def matchings(es, used=frozenset()):
    yield ()
    for n, e in enumerate(es):
        if e[0] in used or e[1] in used: continue
        for m in matchings(es[n + 1:], used | set(e)): yield (e,) + m
MS = list(matchings(edges))
def classes(m):
    cl = list(range(6))
    for a, b in m: cl[b] = a
    return cl
def ok(b1, c1, b2, c2, S):
    for l in S:
        if not ((b1 & c1) | (b2 & c2)) >> l & 1: return False
    if PAIR:
        for j in range(D):
            for k in range(D):
                if j != k and ((b1 >> j) & (c1 >> k) & 1) != ((b2 >> j) & (c2 >> k) & 1): return False
    return True
from collections import Counter
st = Counter()
def run(tq):
    plane = {0: 0b011, 1: 0b110}
    for mb in MS:
        for mc in MS:
            if set(mb) & set(mc): continue
            st['patterns'] += 1
            cl = (classes(mb), classes(mc))
            def allowed(f, v):
                m = FULL
                for c in range(6):
                    if cl[f][c] != v: continue
                    g = c // 2
                    if g < 2: m &= plane[g]
                    elif (tq == 'b') == (f == 0): m &= 0b100
                return m
            keys = []
            for g in range(3):
                for c in (2 * g, 2 * g + 1):
                    for f in (0, 1):
                        k = (f, cl[f][c])
                        if k not in keys: keys.append((f, cl[f][c]))
            # order: values first met in group 0, then 1, then 2; check group g when its last value is set
            last = {}
            for g in range(3):
                last[g] = max(keys.index((f, cl[f][c])) for c in (2 * g, 2 * g + 1) for f in (0, 1))
            val = {}
            S = {0: (0, 1), 1: (1, 2), 2: (2,)}
            def rec(n):
                if n == len(keys):
                    check(tq, cl, val); return
                f, v = keys[n]; m = allowed(f, v)
                s = m
                while True:
                    val[(f, v)] = s
                    good = True
                    for g in range(3):
                        if last[g] == n:
                            a, b = 2 * g, 2 * g + 1
                            if not ok(val[(0, cl[0][a])], val[(1, cl[1][a])], val[(0, cl[0][b])], val[(1, cl[1][b])], S[g]): good = False
                    if good: rec(n + 1)
                    if s == 0: break
                    s = (s - 1) & m
                del val[(f, v)]
            rec(0)
def check(tq, cl, val):
    st['sol'] += 1
    V = lambda c, f: val[(f, cl[f][c])]
    sh = lambda a, b, f: cl[f][a] == cl[f][b]
    nonvan = lambda c: V(c, 0) != 0 and V(c, 1) != 0
    if not all(nonvan(c) for c in range(4)): st['F1'] += 1; return
    for a in (0, 1):
        for b in (2, 3):
            for f in (0, 1):
                if sh(a, b, f):
                    st['shared(info)'] += 1
                    if V(a, f) != 2: st['S2'] += 1
    deg = [c for c in (0, 1) if 2 in (V(c, 0), V(c, 1))]
    degp = [c for c in (2, 3) if 4 in (V(c, 0), V(c, 1))]
    if len(deg) == 2: st['deg2'] += 1
    if len(degp) == 2: st['deg2p'] += 1
    for x in (0, 1):
        y = 1 - x
        for f in (0, 1):
            if V(x, f) == 2 and not (V(y, 1 - f) == 1 and V(x, 1 - f) & 2): st['lemS'] += 1
    # through: q' joins the f-value of cell a to the f-value of cell b (q' type c for f = b-values, type b for c-values)
    def through(a, b, f, need_nonvan=True):
        if (tq == 'c') != (f == 0): return False
        for u, u2 in ((4, 5), (5, 4)):
            if sh(u, a, f) and sh(u2, b, f) and (not need_nonvan or (nonvan(4) and nonvan(5))): return True
        return False
    if not deg:
        st['p_nodeg(info)'] += 1
        if any(sh(a, b, f) for a in (0, 1) for b in (2, 3) for f in (0, 1)): st['st1a'] += 1
        if any(through(a, b, f) for a in (0, 1) for b in (2, 3) for f in (0, 1)): st['st1b'] += 1
        return
    if len(deg) != 1: return
    x = deg[0]; y = 1 - x; st['p_onedeg(info)'] += 1
    if any(sh(y, b, f) for b in (2, 3) for f in (0, 1)): st['st1c'] += 1
    if any(through(y, b, f) for b in (2, 3) for f in (0, 1)): st['st1d'] += 1
    kill = []
    for w in (2, 3):
        for f in (0, 1):
            if through(w, x, f):
                st['through(info)'] += 1
                if V(w, f) != 6: st['st2'] += 1
                if V(x, f) != 2: st['st2b'] += 1
        how = []
        for f in (0, 1):
            if sh(w, x, f): how.append('d')
            elif through(w, x, f, False): how.append('t')
            else: how.append(None)
        if None in how: continue
        kill.append(w); st['killers(info)'] += 1
        if how[0] == how[1]: st['kk'] += 1; continue
        ft = how.index('t'); fd = 1 - ft
        if not (nonvan(4) and nonvan(5)): st['qvan'] += 1
        wb = 5 - w
        if not (V(wb, ft) == 4 and V(wb, fd) == 6 and V(w, fd) == 2 and V(w, ft) == 6): st['C2'] += 1
        if any(nonvan(u) and sh(u, wb, fd) for u in (4, 5)): st['st4x'] += 1
        if 4 in (V(wb, 0), V(wb, 1)): st['wbar_degenerate(info)'] += 1
    if len(kill) > 1: st['C1'] += 1
for tq in 'bc': run(tq)
print('D =', D, 'pairing' if PAIR else 'NO PAIRING (control)')
for k in sorted(st): print('  %-22s %d' % (k, st[k]))
