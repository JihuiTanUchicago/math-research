#!/usr/bin/env python3
"""Auditor script, pass 2 of proofs/R034_GENERALIZATION_CLAUDE_01.md sections 28 to 32.
Angle: the line "lambda = 2, p = 5, LB34 pure parts, r = 1: UNSAT" of section 30
("12 is optimal at p = 5 inside the class") decided WITHOUT a SAT solver.

This script builds the bilinear model of sections 28 / 30 for LB34 at p = 5
(own LB34 implementation imported from audit_r034_claude_sec28_32.py; nothing
from experiments/a-strength is imported) and writes the tables for the
exhaustive C search audit_r034_claude_sec30_pass2.c:

  row a has the vector v_a = b_a + sum_t c_{a,t} kappa_t in W^{2k} (k = 2,
  dim W = 15), c_a in F_2^dimK;   N_{aa'} = beta(v_a, v_a') as a vector over
  the orbit classes of pure quadratic monomials.

usage:  python3 audit_r034_claude_sec30_pass2.py [p] > tables.h
Checks printed to stderr.
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_r034_claude_sec28_32 import Ctx, lb34, expand, flatten_rank

p = int(sys.argv[1]) if len(sys.argv) > 1 else 5
C = Ctx(p)
prods, corr, xf = lb34(C)
assert expand(prods + corr) == C.Q()
seen = set(); reps = []
for A, B in prods:
    key = (frozenset(A), frozenset(B))
    if key in seen: continue
    for j in range(p): seen.add((C.gS(A, j), C.gS(B, j)))
    reps.append((A, B))
k = len(reps)
NW = 3 * p                       # W variables: bits p .. 4p-1
split = [(C.split(A), C.split(B)) for A, B in reps]   # ((linA, pureA), (linB, pureB))
# coordinates of W^{2k}: index (i, side, t) -> i*2*NW + side*NW + (t - p); side 0 = A, 1 = B
def coord(i, side, t): return i * 2 * NW + side * NW + (t - p)
DIM = 2 * k * NW
def lin_of(v, i, side):
    """the linear form (set of single-variable bitmasks) of block (i, side) of v"""
    return {1 << (p + u) for u in range(NW) if v >> (i * 2 * NW + side * NW + u) & 1}
base = []
for a in range(p):
    v = 0
    for i in range(k):
        for side in (0, 1):
            for m in split[i][side][0].get(a, ()):
                assert bin(m).count('1') == 1
                v |= 1 << coord(i, side, m.bit_length() - 1)
    base.append(v)

def mul(S, T):
    R = set()
    for m in S:
        for n in T:
            if m & n: continue
            R ^= {m | n}
    return R
def tr(S):
    R = set()
    for m in S:
        for j in range(p): R ^= {C.g(m, j)}
    return R
cls = {}
def classvec(S, table=cls):
    """S: g-invariant set of pure monomials -> bit vector over orbit classes"""
    S = set(S); v = 0
    while S:
        m = next(iter(S)); orb = {C.g(m, j) for j in range(p)}
        assert len(orb) == p and orb <= S, 'not a union of free orbits'
        S -= orb
        v ^= 1 << table.setdefault(min(orb), len(table))
    return v
# number of classes of pure quadratic monomials
allq = {(1 << s) | (1 << t) for s in range(p, 4 * p) for t in range(s + 1, 4 * p)}
classvec(allq); NCLS = len(cls)
def beta(u, v):
    R = set()
    for i in range(k):
        R ^= mul(lin_of(u, i, 0), lin_of(v, i, 1)); R ^= mul(lin_of(v, i, 0), lin_of(u, i, 1))
    return classvec(tr(R))
# kernel K of v -> sum_i Tr(v_{i,A} P_{B_i} + v_{i,B} P_{A_i})
ccls = {}
def deg1(v):
    R = set()
    for i in range(k):
        R ^= mul(lin_of(v, i, 0), split[i][1][1]); R ^= mul(lin_of(v, i, 1), split[i][0][1])
    return classvec(tr(R), ccls)
basis = {}; ker = []
for e in range(DIM):
    val = deg1(1 << e); comb = 1 << e
    while val:
        h = val.bit_length() - 1
        if h in basis: val ^= basis[h][0]; comb ^= basis[h][1]
        else: basis[h] = (val, comb); break
    if not val: ker.append(comb)
dK = len(ker)
print('p', p, 'k', k, 'dim W^{2k}', DIM, 'classes of pure quadrics', NCLS, 'dim K', dK, file=sys.stderr)

# tables
BB = [[beta(base[a], base[b]) for b in range(p)] for a in range(p)]
BK = [[beta(base[a], ker[t]) for t in range(dK)] for a in range(p)]
KK = [[beta(ker[t], ker[u]) for u in range(dK)] for t in range(dK)]
assert all(KK[t][t] == 0 for t in range(dK)) and all(BB[a][a] == 0 for a in range(p))
def Npred(cs):
    """matrix N_{aa'} predicted by the tables for kernel coordinates cs[a]"""
    out = {}
    for a in range(p):
        for b in range(a + 1, p):
            v = BB[a][b]
            for t in range(dK):
                if cs[a] >> t & 1: v ^= BK[b][t]
                if cs[b] >> t & 1: v ^= BK[a][t]
                for u in range(dK):
                    if cs[a] >> t & 1 and cs[b] >> u & 1: v ^= KK[t][u]
            out[(a, b)] = v
    return out
def rank(vs):
    bs = {}; r = 0
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in bs: v ^= bs[h]
            else: bs[h] = v; r += 1; break
    return r
def direct_rank(cs):
    """expand the orbit sum with changed linear parts, flattening rank of the residual"""
    newreps = [(set(A), set(B)) for A, B in reps]
    for a in range(p):
        for t in range(dK):
            if cs[a] >> t & 1:
                kv = ker[t]
                for i in range(k):
                    for side in (0, 1):
                        for u in range(NW):
                            if kv >> (i * 2 * NW + side * NW + u) & 1:
                                newreps[i][side].symmetric_difference_update({(1 << a) | (1 << (p + u))})
    allp = [(C.gS(A, j), C.gS(B, j)) for A, B in newreps for j in range(p)]
    R = expand(allp) ^ C.Q()
    assert all(C.xdeg(q) == 2 for q in R)
    return flatten_rank(C, R)[0]
r0 = rank(Npred([0] * p).values())
print('LB34 point: rank from tables', r0, '| direct flattening rank', direct_rank([0] * p), file=sys.stderr)
rnd = random.Random(7); agree = 0; hist = {}
for trial in range(300):
    cs = [rnd.randrange(1 << dK) if rnd.random() < 0.7 else 0 for _ in range(p)]
    a_, b_ = rank(Npred(cs).values()), direct_rank(cs)
    agree += a_ == b_; hist[b_] = hist.get(b_, 0) + 1
print('300 random kernel changes: table rank == direct flattening rank in', agree, '| rank histogram', sorted(hist.items()), file=sys.stderr)

# ---- single-row statements of section 31: only row a may change its linear part
def reduce_mod(v, bs):
    while v:
        h = v.bit_length() - 1
        if h in bs: v ^= bs[h]
        else: break
    return v
def span_basis(vs):
    bs = {}
    for v in vs:
        v = reduce_mod(v, bs)
        if v: bs[v.bit_length() - 1] = v
    return bs
target = r0 - 1
for a in range(p):
    F = span_basis([BB[b][c] for b in range(p) for c in range(b + 1, p) if a not in (b, c)])
    rho = len(F)
    if rho > target: verdict = 'impossible (fixed part already has rank %d)' % rho
    elif rho == target:
        # all N_{ab}(c) = BB[a][b] + sum_t c_t BK[b][t] must lie in F: one linear system in c
        others = [b for b in range(p) if b != a]
        sh = NCLS
        tgt = 0; cols = [0] * dK
        for b in others:
            tgt = (tgt << sh) | reduce_mod(BB[a][b], F)
            for t in range(dK): cols[t] = (cols[t] << sh) | reduce_mod(BK[b][t], F)
        bs = span_basis(cols)
        verdict = 'solvable' if reduce_mod(tgt, bs) == 0 else 'impossible (linear system mod the fixed span, %d unknowns, has no solution)' % dK
    else: verdict = 'NOT DECIDED here (fixed rank %d < target %d)' % (rho, target)
    print('single row', a, 'allowed to move, target rank', target, ':', verdict, file=sys.stderr)

# necessary condition for a set S of movable rows: the N_{bb'} with b, b' outside S are fixed,
# so their span must have rank <= target
from itertools import combinations
for size in (2, 3):
    if p > 11 and size == 3: continue
    surv = [S for S in combinations(range(p), size)
            if len(span_basis([BB[b][c] for b in range(p) for c in range(b + 1, p) if b not in S and c not in S])) <= target]
    print('movable row sets of size', size, ':', len(list(combinations(range(p), size))), 'sets,',
          len(surv), 'pass the fixed-rank filter (rank of the fixed part <= %d):' % target,
          surv if len(surv) <= 40 else '(%d sets, not listed)' % len(surv), file=sys.stderr)

# pairs S = {a, a'} of movable rows (section 31, p = 7: "among the 21 pairs exactly {0,1}
# and {3,5} work").  If the fixed part F has rank exactly target, a solution needs
# N_{ab}(c_a) in F and N_{a'b}(c_a') in F for all b outside S (two linear systems) and
# N_{aa'}(c_a, c_a') in F (bilinear, checked by enumeration of the two affine solution
# spaces when they are small).  Decides the pair completely in that case.
def affine_solutions(cols, tgt):
    """all-solutions description of sum_t c_t cols[t] = tgt: (particular, nullspace) or None"""
    bs = {}; nul = []
    for t, v in enumerate(cols):
        cm = 1 << t
        while v:
            h = v.bit_length() - 1
            if h in bs: v ^= bs[h][0]; cm ^= bs[h][1]
            else: bs[h] = (v, cm); break
        if not v: nul.append(cm)
    cm = 0; v = tgt
    while v:
        h = v.bit_length() - 1
        if h in bs: v ^= bs[h][0]; cm ^= bs[h][1]
        else: return None
    return cm, nul
def Nval(a, ca, b, cb):
    v = BB[a][b]
    for t in range(dK):
        if ca >> t & 1: v ^= BK[b][t]
        if cb >> t & 1: v ^= BK[a][t]
    ta = [t for t in range(dK) if ca >> t & 1]; tb = [u for u in range(dK) if cb >> u & 1]
    for t in ta:
        for u in tb: v ^= KK[t][u]
    return v
if p == 7:
    for S in combinations(range(p), 2):
        a, a2 = S
        F = span_basis([BB[b][c] for b in range(p) for c in range(b + 1, p) if b not in S and c not in S])
        if len(F) > target: print('pair', S, ': impossible (fixed rank %d)' % len(F), file=sys.stderr); continue
        if len(F) < target: print('pair', S, ': NOT DECIDED here (fixed rank %d < %d)' % (len(F), target), file=sys.stderr); continue
        sols = []
        for r_ in S:
            tgt = 0; cols = [0] * dK
            for b in range(p):
                if b in S: continue
                tgt = (tgt << NCLS) | reduce_mod(BB[r_][b], F)
                for t in range(dK): cols[t] = (cols[t] << NCLS) | reduce_mod(BK[b][t], F)
            sols.append(affine_solutions(cols, tgt))
        if sols[0] is None or sols[1] is None:
            print('pair', S, ': impossible (linear system of row %d has no solution)' % (a if sols[0] is None else a2), file=sys.stderr); continue
        (p0, n0), (p1, n1) = sols
        if len(n0) + len(n1) > 22:
            print('pair', S, ': NOT DECIDED here (solution spaces of dimension %d, %d)' % (len(n0), len(n1)), file=sys.stderr); continue
        # N_{aa'}(c, c') mod F is affine in c' for fixed c: solve instead of enumerating c'
        ok = False
        for s0 in range(1 << len(n0)):
            c = p0
            for t in range(len(n0)):
                if s0 >> t & 1: c ^= n0[t]
            const = reduce_mod(Nval(a, c, a2, p1), F)
            cols = [reduce_mod(Nval(a, c, a2, p1 ^ n) ^ Nval(a, c, a2, p1), F) for n in n1]
            if affine_solutions(cols, const) is not None: ok = True; break
        print('pair', S, ':', 'WORKS (rank <= %d reachable)' % target if ok else 'impossible', '(solution spaces of dimension %d, %d, searched completely)' % (len(n0), len(n1)), file=sys.stderr)

print('#define P %d\n#define DK %d\n#define NCLS %d' % (p, dK, NCLS))
print('static const unsigned BB[P][P] = {%s};' % ','.join('{' + ','.join(map(str, r)) + '}' for r in BB))
print('static const unsigned BK[P][DK] = {%s};' % ','.join('{' + ','.join(map(str, r)) + '}' for r in BK))
print('static const unsigned KK[DK][DK] = {%s};' % ','.join('{' + ','.join(map(str, r)) + '}' for r in KK))
