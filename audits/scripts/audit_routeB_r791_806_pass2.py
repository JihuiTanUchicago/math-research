#!/usr/bin/env python3
"""Audit run 344 (pass 2 of row 26c-5t): proofs/STATUS_ROUTE_B_CLAUDE.md rounds 791 to 806; the data sentences pass 1
(run 186) did not check. Standard library + gcc (audits/scripts/audit_subrank_decide.c, the exact decision of Q >= r
from the definition written in run 342; it shares no code with experiments/s22/r799_ff.py, r800_ffp.py).

T1  round 805: independent exhaustive enumeration of the class (4 a-values with two cells each, every b- and c-value in
    at most two cells, no two cells agreeing in two coordinates, connected, tight, nu_ind = 2): number of labeled
    supports, isomorphism types (permutations of legs and of values), identification with the polarized Segre support
    and with the support of <2,2,2>; split of the 30 sampled supports of r799_supports.txt.
    Tightness is decided exactly over Q (the repository uses a floating-point nullspace and random points).
T2  rounds 799, 800, 805: Q >= 3 decided exactly over F_2 for every support of the class and for the positive control;
    F_3 only on request (argument nF3 >= 1: seed-191 support, <2,2,2>, control; hours with this program, NOT run in run 344).
T3  round 803 (R189): number of zeros of S((a,b),(d,c)) = a c^T + d b^T over F_q, q = 2, 3, 5, against
    (2q^2 - 1)^2 + (q - 1)(q^2 - 1)^2 (dimension 5, geometric rank 8 - 5 = 3).
Usage: python3 audits/scripts/audit_routeB_r791_806_pass2.py [nF3]
"""
import itertools, os, subprocess, sys, time
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); S22 = os.path.join(HERE, '..', '..', 'experiments', 's22')
grp = lambda x: x // 2
def matchings(pts):
    if not pts: yield []; return
    a, rest = pts[0], pts[1:]
    yield from matchings(rest)
    for b in rest:
        if grp(b) != grp(a):
            for m in matchings([x for x in rest if x != b]): yield [(a, b)] + m
def labels(m):
    lab = {}; v = 0
    for a, b in m: lab[a] = lab[b] = v; v += 1
    for x in range(8):
        if x not in lab: lab[x] = v; v += 1
    return lab
def connected(H):
    comp = [{i} for i in range(len(H))]
    for i, j in itertools.combinations(range(len(H)), 2):
        if any(H[i][t] == H[j][t] for t in range(3)):
            ci = next(c for c in comp if i in c); cj = next(c for c in comp if j in c)
            if ci is not cj: ci |= cj; comp.remove(cj)
    return len(comp) == 1
def rank(rows):
    rows = [[Fr(x) for x in r] for r in rows]; rk = 0
    for c in range(len(rows[0])):
        s = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if s is None: continue
        rows[rk], rows[s] = rows[s], rows[rk]
        for i in range(rk + 1, len(rows)):
            if rows[i][c]:
                f = rows[i][c] / rows[rk][c]; rows[i] = [x - f * y for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk
def tight(H):
    """injective labels on each leg with a + b + c = 0 on the cells exist over Q iff no e_v - e_v' (same leg) lies in the
    row space of the incidence matrix"""
    idx = {}
    for t in range(3):
        for v in sorted({x[t] for x in H}): idx[(t, v)] = len(idx)
    M = [[int(any(idx[(t, x[t])] == k for t in range(3))) for k in range(len(idx))] for x in H]; r0 = rank(M)
    for t in range(3):
        for v, w in itertools.combinations(sorted({x[t] for x in H}), 2):
            e = [0] * len(idx); e[idx[(t, v)]] = 1; e[idx[(t, w)]] = -1
            if rank(M + [e]) == r0: return False
    return True
def nu_ind(H):
    best = 0
    for k in range(1, 5):
        for S in itertools.combinations(H, k):
            if any(len({x[t] for x in S}) < k for t in range(3)): continue
            P = [{x[t] for x in S} for t in range(3)]
            if all(x in S or not all(x[t] in P[t] for t in range(3)) for x in H): best = k; break
    return best
def canon(H):
    best = None
    for lp in itertools.permutations(range(3)):
        H2 = [tuple(x[lp[t]] for t in range(3)) for x in H]
        v0 = sorted({x[0] for x in H2}); v1 = sorted({x[1] for x in H2})
        for p0 in itertools.permutations(range(len(v0))):
            m0 = dict(zip(v0, p0))
            for p1 in itertools.permutations(range(len(v1))):
                m1 = dict(zip(v1, p1)); m2 = {}; c = []
                for a, b, z in sorted((m0[x[0]], m1[x[1]], x[2]) for x in H2):   # (a, b) pairs are distinct
                    c.append((a, b, m2.setdefault(z, len(m2))))
                c = tuple(c)
                if best is None or c < best: best = c
    return best
def decide(tensors, p, r=3):
    exe = os.path.join(HERE, 'audit_subrank_decide')
    if not os.path.exists(exe): subprocess.check_call(['gcc', '-O2', '-o', exe, os.path.join(HERE, 'audit_subrank_decide.c')])
    inp = []
    for H in tensors:
        n = [1 + max(x[t] for x in H) for t in range(3)]; S = set(H)
        inp.append('%d %d %d %d %d ' % (p, n[0], n[1], n[2], r) + ' '.join(str(int((i, j, k) in S)) for i in range(n[0]) for j in range(n[1]) for k in range(n[2])))
    return [int(x) for x in subprocess.run([exe], input='\n'.join(inp) + '\n', capture_output=True, text=True).stdout.split()]

if __name__ == '__main__':
    nF3 = int(sys.argv[1]) if len(sys.argv) > 1 else 0; t0 = time.time()
    SEGRE = [(0,1,2),(0,3,1),(1,2,0),(1,1,3),(2,0,1),(2,2,2),(3,3,3),(3,0,0)]            # seed-191 support (round 782)
    POL = [(2 * 0 + i, 2 * 1 + j, 2 * i + j) for i in range(2) for j in range(2)] + \
          [(2 * 1 + j, 2 * 0 + i, 2 * i + j) for i in range(2) for j in range(2)]         # S((a,b),(d,c)) = a c^T + d b^T
    MM = [(2 * i + j, 2 * j + k, 2 * k + i) for i in range(2) for j in range(2) for k in range(2)]
    CTRL = [(0,0,0),(0,3,1),(1,1,1),(1,3,2),(2,2,2),(2,0,3),(3,1,3),(3,2,0)]
    cS, cP, cM = canon(SEGRE), canon(POL), canon(MM)
    print('T1 seed-191 support isomorphic to the support of S: %s ; to the support of <2,2,2>: %s' % (cS == cP, cS == cM))
    M = list(matchings(list(range(8)))); print('   partial matchings without a pair inside a group:', len(M))
    seen = set(); cls = []; lin = 0; bc = set()
    for mb in M:
        sb = set(map(frozenset, mb)); lb = labels(mb)
        for mc in M:
            if sb & set(map(frozenset, mc)): continue
            lc = labels(mc); H = tuple(sorted((grp(x), lb[x], lc[x]) for x in range(8)))
            if H in seen: continue
            seen.add(H); lin += 1
            if len(mb) < 2 or len(mc) < 2: pass
            if not connected(H) or nu_ind(H) != 2 or not tight(H): continue
            cls.append(H); bc.add((len({x[1] for x in H}), len({x[2] for x in H})))
    types = {}
    for H in cls: types.setdefault(canon(H), []).append(H)
    print('   labeled linear supports: %d ; connected, tight, nu_ind = 2: %d ; (number of b-values, c-values): %s' % (lin, len(cls), sorted(bc)))
    print('   isomorphism types: %d ; sizes %s ; Segre type present: %s ; <2,2,2> type present: %s'
          % (len(types), sorted(len(v) for v in types.values()), cS in types, cM in types))
    sup = [eval(l[:l.rfind(']') + 1]) for l in open(os.path.join(S22, 'r799_supports.txt')).read().splitlines() if l.strip()]
    cs = [canon(H) for H in sup]
    print('   r799_supports.txt: %d supports, %d Segre type, %d <2,2,2> type, %d other; all in the class: %s'
          % (len(sup), sum(c == cS for c in cs), sum(c == cM for c in cs), sum(c not in (cS, cM) for c in cs),
             all(connected(H) and tight(H) and nu_ind(H) == 2 for H in sup)))
    print('   controls: nu_ind(control of round 799) = %d, tight %s ; nu_ind(Segre) = %d ; nu_ind(<2,2,2>) = %d'
          % (nu_ind(CTRL), tight(CTRL), nu_ind(SEGRE), nu_ind(MM)))
    print('T2 exact Q >= 3 (audit_subrank_decide.c)'); t1 = time.time()
    res = decide(list(cls) + [CTRL], 2)
    print('   F_2: supports of the class with Q >= 3: %d of %d ; control: %d   (%.0f s)' % (sum(res[:-1]), len(cls), res[-1], time.time() - t1))
    if nF3 == 0: print('   F_3: skipped (default; one 4 x 4 x 4 tensor with r = 3 needs about 5 * 10^9 pairs (A, B): hours)')
    pick = [SEGRE, MM][:2] + [v[k] for v in types.values() for k in range(1, nF3)]; t1 = time.time()
    res = decide(pick + [CTRL], 3) if nF3 else None
    if nF3:
      print('   F_3: seed-191 support %d ; <2,2,2> %d ; %d further supports of the class with Q >= 3: %d ; control: %d   (%.0f s)'
            % (res[0], res[1], len(pick) - 2, sum(res[2:-1]), res[-1], time.time() - t1))
    print('T3 zeros of S over F_q: (q, brute force, formula)')
    for q in (2, 3, 5):
        V = list(itertools.product(range(q), repeat=2)); cnt = 0
        from collections import Counter
        R1 = Counter(tuple((a[i] * c[j]) % q for i in range(2) for j in range(2)) for a in V for c in V)
        R2 = Counter(tuple((-d[i] * b[j]) % q for i in range(2) for j in range(2)) for d in V for b in V)
        cnt = sum(n * R2[m] for m, n in R1.items())
        print('  ', (q, cnt, (2 * q * q - 1) ** 2 + (q - 1) * (q * q - 1) ** 2))
    print('time %.0f s' % (time.time() - t0))
