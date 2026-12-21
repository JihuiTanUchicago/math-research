#!/usr/bin/env python3
"""Audit run 345 (pass 2 of row 26c-5u): proofs/STATUS_ROUTE_B_CLAUDE.md rounds 807 to 815; the item pass 1 (run 186)
named as the valuable test: the d = 5 verdicts over F_2 (R196) with an independent program.
Standard library + gcc. Programs: audits/scripts/audit_codim1_subrank_f2.c (written in this run from the definition of
the subrank: codimension-one restriction in the first leg, decoupled rows of C; no determinant of R186, no code of
experiments/s22) and audits/scripts/audit_subrank_decide.c (run 342; used only to validate the new program).

T1  validation of audit_codim1_subrank_f2.c against audit_subrank_decide.c: random 3 x 3 x 3 tensors (r = 2), random
    4 x 4 x 4 tensors (r = 3), the two d = 4 types of round 805 and the control of round 799.
T2  R196: Q(T_Z) >= 4 over F_2 decided for the ten d = 5 types of experiments/s22/r807_types.txt, with the enumerated leg being b, or c
    where it has 5 values, and also with the roles of the legs a and b exchanged (kernel vector u on the b-leg); positive controls with an induced 4-matching.
T3  data sentences of rounds 807, 808 on the ten types: class conditions (two cells per group, values in at most two
    cells, linear, connected, tight over Q), nu_ind = 3, every group deletion leaves nu_ind = 3, number of types with
    two single-cell c-values, 2-regularity of the three leg graphs for types 6 and 8, pairwise non-isomorphism.
Usage: python3 audits/scripts/audit_routeB_r807_815_pass2.py [n444]     (n444 = number of random 4 x 4 x 4 tensors, default 25)
"""
import itertools, os, random, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); S22 = os.path.join(HERE, '..', '..', 'experiments', 's22')
sys.path.insert(0, HERE)
from audit_routeB_r791_806_pass2 import connected, tight, decide
def nu_ind(H):
    best = 0
    for k in range(1, len({x[0] for x in H}) + 1):
        for S in itertools.combinations(H, k):
            if any(len({x[t] for x in S}) < k for t in range(3)): continue
            P = [{x[t] for x in S} for t in range(3)]
            if all(x in S or not all(x[t] in P[t] for t in range(3)) for x in H): best = k; break
    return best
def relabel(H, lp=(0, 1, 2)):
    H = [tuple(x[lp[t]] for t in range(3)) for x in H]
    m = [{v: i for i, v in enumerate(sorted({x[t] for x in H}))} for t in range(3)]
    return [tuple(m[t][x[t]] for t in range(3)) for x in H]
def decide_n(tensors, n, r):
    exe = os.path.join(HERE, 'audit_subrank_decide')
    if not os.path.exists(exe): subprocess.check_call(['gcc', '-O2', '-o', exe, os.path.join(HERE, 'audit_subrank_decide.c')])
    inp = ['2 %d %d %d %d ' % (n, n, n, r) + ' '.join(str(int((i, j, k) in set(H))) for i in range(n) for j in range(n) for k in range(n)) for H in tensors]
    return [int(x) for x in subprocess.run([exe], input='\n'.join(inp) + '\n', capture_output=True, text=True).stdout.split()]
def codim1(tensors, n=None):
    exe = os.path.join(HERE, 'audit_codim1_subrank_f2')
    subprocess.check_call(['gcc', '-O2', '-w', '-o', exe, os.path.join(HERE, 'audit_codim1_subrank_f2.c')])
    inp = []
    for H in tensors:
        nn = [n] * 3 if n else [1 + max(x[t] for x in H) for t in range(3)]
        inp.append('%d %d %d %d ' % (nn[0], nn[1], nn[2], len(H)) + ' '.join('%d %d %d' % x for x in H))
    out = subprocess.run([exe], input='\n'.join(inp) + '\n', capture_output=True, text=True).stdout.split('\n')
    return [tuple(int(y) for y in l.split()) for l in out if l.strip()]
def canon_small(H):
    """isomorphism invariant fine enough to separate the ten types, then exact test by search"""
    deg = lambda t, v: sum(1 for x in H if x[t] == v)
    return tuple(sorted(tuple(sorted(tuple(sorted(deg(t, x[t]) for x in H if x[s] == v)) for v in {x[s] for x in H})) for s in range(3) for t in range(3) if s != t))
def iso(H, K):
    """exact isomorphism of supports (permutations of legs and of values) by backtracking on cells"""
    for lp in itertools.permutations(range(3)):
        H2 = [tuple(x[lp[t]] for t in range(3)) for x in H]
        if sorted(len({x[t] for x in H2}) for t in range(3)) != sorted(len({x[t] for x in K}) for t in range(3)): continue
        def ext(i, maps, used):
            if i == len(H2): return True
            for y in K:
                if y in used: continue
                new = [dict(m) for m in maps]; ok = True
                for t in range(3):
                    if H2[i][t] in new[t]:
                        if new[t][H2[i][t]] != y[t]: ok = False; break
                    elif y[t] in new[t].values(): ok = False; break
                    else: new[t][H2[i][t]] = y[t]
                if ok and ext(i + 1, new, used | {y}): return True
            return False
        if ext(0, [{}, {}, {}], frozenset()): return True
    return False

if __name__ == '__main__':
    n444 = int(sys.argv[1]) if len(sys.argv) > 1 else 25; random.seed(345); t0 = time.time()
    # T1
    def rnd(n, m): return random.sample(list(itertools.product(range(n), repeat=3)), m)       # values may be missing
    S3 = [rnd(3, random.randint(1, 14)) for _ in range(1500)]
    a, b = [x[0] for x in codim1(S3, 3)], decide_n(S3, 3, 2)
    print('T1 3 x 3 x 3, r = 2: %d random tensors (1 to 14 cells), agreement %s, Q >= 2 in %d' % (len(S3), a == b, sum(a)))
    SEGRE = [(0,1,2),(0,3,1),(1,2,0),(1,1,3),(2,0,1),(2,2,2),(3,3,3),(3,0,0)]
    MM = [(2 * i + j, 2 * j + k, 2 * k + i) for i in range(2) for j in range(2) for k in range(2)]
    CTRL = [(0,0,0),(0,3,1),(1,1,1),(1,3,2),(2,2,2),(2,0,3),(3,1,3),(3,2,0)]
    S4 = [SEGRE, MM, CTRL] + [rnd(4, random.randint(3, 9)) for _ in range(n444)]
    a, b = [x[0] for x in codim1(S4, 4)], decide_n(S4, 4, 3)
    print('   4 x 4 x 4, r = 3: Segre type, <2,2,2>, control, %d random tensors (3 to 9 cells): agreement %s; values (Segre, <2,2,2>, control) = %s; Q >= 3 in %d of the random ones   (%.0f s)'
          % (n444, a == b, a[:3], sum(a[3:]), time.time() - t0))
    # T2
    types = [eval(l) for l in open(os.path.join(S22, 'r807_types.txt')).read().splitlines() if l.strip()]
    print('T2 r807_types.txt: %d types; numbers of (a, b, c) values: %s' % (len(types), [tuple(len({x[t] for x in H}) for t in range(3)) for H in types]))
    jobs = []; tag = []
    for k, H in enumerate(types):
        for lp, name in (((0, 1, 2), 'b (u on leg a)'), ((0, 2, 1), 'c (u on leg a)'), ((1, 0, 2), 'a (u on leg b)')):
            K = relabel(H, lp)
            if 1 + max(x[1] for x in K) <= 5: jobs.append(K); tag.append((k + 1, name))
    C1 = [(g, g, g) for g in range(4)] + [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (4, 4, 4), (4, 0, 4)]
    C2 = [(g, g, g) for g in range(4)] + [(0, 1, 4), (1, 0, 5), (2, 3, 4), (3, 2, 5), (4, 4, 0), (4, 0, 1)]
    t1 = time.time(); res = codim1(jobs + [C1, C2])
    for (k, name), x in zip(tag, res): print('   type %2d, enumerated leg %-16s: Q >= 4: %d   (pairs (u, B): %d, with all V_j != 0: %d)' % (k, name, x[0], x[1], x[2]))
    print('   types with Q >= 4 over F_2: %d of %d ; controls (nu_ind = %d, %d): %s   (%.0f s)'
          % (len({k for (k, _), x in zip(tag, res) if x[0]}), len(types), nu_ind(C1), nu_ind(C2), [x[0] for x in res[-2:]], time.time() - t1))
    # T3
    ok_class = all(all(sum(1 for x in H if x[0] == g) == 2 for g in range(5)) and
                   all(sum(1 for x in H if x[t] == v) <= 2 for t in (1, 2) for v in {x[t] for x in H}) and
                   all(sum(x[t] == y[t] for t in range(3)) <= 1 for x, y in itertools.combinations(H, 2)) and
                   connected(H) and tight(H) for H in types)
    print('T3 class conditions (two cells per group, b- and c-values in at most two cells, linear, connected, tight over Q): %s' % ok_class)
    print('   nu_ind of the ten types: %s' % [nu_ind(H) for H in types])
    print('   nu_ind after deleting one group (5 deletions per type): %s' % sorted({nu_ind([x for x in H if x[0] != g]) for H in types for g in range(5)}))
    single = [sum(1 for v in {x[2] for x in H} if sum(1 for x in H if x[2] == v) == 1) for H in types]
    print('   number of single-cell c-values per type: %s ; types with two: %d' % (single, sum(s == 2 for s in single)))
    def two_reg(H, s, t):
        E = {(x[s], x[t]) for x in H}
        return len(E) == 10 and all(sum(1 for e in E if e[0] == v) == 2 for v in {x[s] for x in H}) and all(sum(1 for e in E if e[1] == v) == 2 for v in {x[t] for x in H})
    print('   types whose three leg graphs are 2-regular on 5 + 5 vertices: %s' % [k + 1 for k, H in enumerate(types) if all(two_reg(H, s, t) for s, t in ((0, 1), (0, 2), (1, 2)))])
    print('   isomorphic pairs among the ten types: %s' % [(i + 1, j + 1) for i, j in itertools.combinations(range(10), 2) if canon_small(types[i]) == canon_small(types[j]) and iso(types[i], types[j])])
    print('total %.0f s' % (time.time() - t0))
