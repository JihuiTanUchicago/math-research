#!/usr/bin/env python3
"""Auditor script for proofs/R034_GENERALIZATION_CLAUDE_01.md, sections 28 to 32
(R045 to R049).  Independent of the repository's construct.py, r372.py, r390
to r393 (none of them is imported).  Python 3 standard library only.

Variables: x_a -> bit a, y_b -> bit p+b, z_c -> bit 2p+c, w_d -> bit 3p+d.
An element of the exterior algebra over F2 is a Python set of bitmask monomials.

modes:
  witness            verify every witness file quoted in sections 28 to 32
  lb34 [p ...]       LB34 (own implementation): residual flattening rank, dim K,
                     kernel invariance test, correction chain at p = 11
  four [p ...]       the four-monomial change of section 32 (p = 1 mod 3)
"""
import sys, json, re, random, os

HERE = os.path.dirname(os.path.abspath(__file__))
WDIR = os.path.join(HERE, '..', '..', 'experiments', 'a-strength')

def mul(A, B):
    R = set()
    for m in A:
        for n in B:
            if m & n: continue
            R ^= {m | n}
    return R

def expand(prods):
    S = {}
    for A, B in prods:
        for m in A:
            for n in B:
                if m & n: continue
                q = m | n
                if q in S: del S[q]
                else: S[q] = 1
    return set(S)

class Ctx:
    def __init__(s, p, lam=2):
        s.p = p; s.lam = lam; s.xm = (1 << p) - 1
    def v(s, g, i): return 1 << ('xyzw'.index(g) * s.p + i % s.p)
    def Q(s, rows=None):
        p = s.p
        return {s.v('x', a) | s.v('y', b) | s.v('z', a + b) | s.v('w', a + s.lam * b)
                for a in (range(p) if rows is None else rows) for b in range(p)}
    def g(s, m, j=1):
        p = s.p; out = 0
        for b in range(4 * p):
            if m >> b & 1:
                G = b // p; sh = (0, 1, 1, s.lam)[G]
                out |= 1 << (G * p + (b % p + j * sh) % p)
        return out
    def gS(s, S, j=1): return frozenset(s.g(m, j) for m in S)
    def xdeg(s, m): return bin(m & s.xm).count('1')
    def parse(s, t):
        m = 0
        for g_, i in re.findall(r'([xyzw])(\d+)', t): m |= s.v(g_, int(i))
        return m
    def name(s, m):
        return ''.join('xyzw'[b // s.p] + str(b % s.p) for b in range(4 * s.p) if m >> b & 1)
    def split(s, S):
        """(linear part: dict row -> set of W-variable bitmasks, pure part: frozenset)"""
        lin = {}; pure = set()
        for m in S:
            d = s.xdeg(m)
            if d == 0: pure.add(m)
            elif d == 1: lin.setdefault((m & s.xm).bit_length() - 1, set()).add(m & ~s.xm)
            else: raise ValueError('x-degree 2 monomial in an orbit factor')
        return lin, frozenset(pure)

def flatten_rank(C, R):
    """R: set of monomials, all of x-degree 2.  Rank of (x-pair) x (pure quadric)."""
    rows = {}
    for q in R:
        assert C.xdeg(q) == 2
        rows.setdefault(q & C.xm, set()).symmetric_difference_update({q & ~C.xm})
    pid = {}; basis = {}
    for xs, S in rows.items():
        v = 0
        for c in S: v ^= 1 << pid.setdefault(c, len(pid))
        while v:
            h = v.bit_length() - 1
            if h in basis: v ^= basis[h]
            else: basis[h] = v; break
    return len(basis), rows

def is_correction(C, A, B):
    da = {C.xdeg(m) for m in A}; db = {C.xdeg(m) for m in B}
    return (da == {2} and db == {0}) or (da == {0} and db == {2})

# ---------------------------------------------------------------- LB34
def lb34(C):
    """LB34 with s = 1 (proofs/R034_GENERALIZATION_01.md, Step 2).  Returns
    (orbit products as list of (A, B) sets, corrections as list of (xi, E))."""
    p = C.p; assert C.lam == 2
    x = lambda i: C.v('x', i); y = lambda i: C.v('y', i); z = lambda i: C.v('z', i); w = lambda i: C.v('w', i)
    def AB(r, b, three=True):
        A = {x(r) | y(b), x(r) | y(b + 1), y(b) | z(r + 1 + b)}
        if three: A ^= {x(r + 2) | w(r + 2 * b + 2)}
        B = {x(r) | y(b), x(r) | y(b - 1), x(r) | w(r + 2 * b + 2), x(r + 1) | w(r + 2 * b + 1),
             y(b) | z(r + 2 + b), z(r + 1 + b) | w(r + 2 * b + 2)}
        return A, B
    def D(h):
        R = set()
        for b in range(p): R ^= {y(b) | w(2 * b + h + 1)}; R ^= {y(b) | w(2 * b + h - 1)}
        return R
    J = set()
    for d in range(p): J ^= {w(d) | w(d + 1)}
    k, e = divmod(p, 3); prods = []; xf = {}
    def add(key, i, j): xf.setdefault(key, set()).symmetric_difference_update({x(i) | x(j)})
    for j in range(k):
        r = 3 * j
        prods += [AB(r, b) for b in range(p)]
        add(('D', r), r, r + 1); add(('D', r + 3), r, r + 2); add(('J',), r + 1, r + 2)
    if e == 2:
        r = 3 * k
        prods += [AB(r, b, False) for b in range(p)]
        add(('D', r), r, r + 1)
    elif e == 1:
        a = 3 * k
        prods += [({x(a) | y(b)}, {z(a + b) | w(a + 2 * b)}) for b in range(p)]
    corr = [(xq, J if key[0] == 'J' else D(key[1])) for key, xq in sorted(xf.items())]
    return prods, corr, xf

def kernel_dim(C, bases):
    """bases: list of (P', P) (pure part of A, pure part of B).  dim of
    K = {(l_i, m_i)_i in W^{2k} : sum_i Tr(l_i P_i + m_i P'_i) = 0}."""
    p = C.p; cid = {}; basis = {}; n = 0; dep = []
    def tr(S):
        R = set()
        for m in S:
            for j in range(p): R ^= {C.g(m, j)}
        return R
    for i, (Pp, P) in enumerate(bases):
        for side, pure in ((0, P), (1, Pp)):
            for t in range(p, 4 * p):
                n += 1
                T = tr({q | (1 << t) for q in pure if not q >> t & 1})
                v = 0
                for c in T: v ^= 1 << cid.setdefault(c, len(cid))
                comb = {(i, side, t)}
                while v:
                    h = v.bit_length() - 1
                    if h in basis: v ^= basis[h][0]; comb ^= basis[h][1]
                    else: basis[h] = (v, comb); break
                if not v: dep.append(comb)
    return n - len(basis), dep

def mode_lb34(ps):
    rnd = random.Random(5)
    for p in ps:
        C = Ctx(p); prods, corr, xf = lb34(C)
        full = expand(prods + corr) == C.Q()
        R = expand(prods) ^ C.Q()
        nonx2 = sum(1 for q in R if C.xdeg(q) != 2)
        rk, rows = flatten_rank(C, R)
        # one base per g-orbit
        seen = set(); bases = []; reps = []
        for A, B in prods:
            key = (frozenset(A), frozenset(B))
            if key in seen: continue
            for j in range(p): seen.add((C.gS(A, j), C.gS(B, j)))
            bases.append((C.split(A)[1], C.split(B)[1])); reps.append((A, B))
        dK, ker = kernel_dim(C, bases)
        # kernel invariance: change random rows by random kernel elements, check that the
        # residual of the orbit sum keeps x-degree exactly 2.
        ok = True
        for trial in range(20):
            newreps = [(set(A), set(B)) for A, B in reps]
            for _ in range(rnd.randrange(1, 6)):
                a = rnd.randrange(p); comb = rnd.choice(ker)
                for (i, side, t) in comb:
                    newreps[i][side].symmetric_difference_update({(1 << a) | (1 << t)})
            allp = [(C.gS(A, j), C.gS(B, j)) for A, B in newreps for j in range(p)]
            R2 = expand(allp) ^ C.Q()
            ok &= all(C.xdeg(q) == 2 for q in R2)
        print('p', p, '| LB34 expands to Q_p:', full, '| orbit bases', len(bases), '| orbit products', len(prods),
              '| LB34 corrections', len(corr), '| residual terms not of x-degree 2:', nonx2,
              '| flattening rank', rk, '| dim K', dK, '| 20 random kernel changes keep x-degree 2:', ok, flush=True)
        if p == 11:
            print('   correction chain at p = 11 (x-quadric of each LB34 correction):')
            for key, xq in sorted(xf.items()):
                print('    ', key, sorted(tuple(b for b in range(p) if m >> b & 1) for m in xq))

# ---------------------------------------------------------------- witnesses
FILES = [  # (file, lambda, p, products claimed, registry id, rows allowed to move or None)
 ('witness_r391_lam2_p11_48.json', 2, 11, 48, 'R045', None),
 ('witness_r392_lam3_p11_56.json', 3, 11, 56, 'R046', None),
 ('witness_r393_lam2_p7_24.json', 2, 7, 24, 'R047', None),
 ('witness_r393_lam3_p7_24.json', 3, 7, 24, 'R047', None),
 ('witness_r393_lam2_p13_70.json', 2, 13, 70, 'R047', None),
 ('witness_r393_lam2_p17_108.json', 2, 17, 108, 'R048', None),
 ('witness_r393_lam3_p13_76.json', 3, 13, 76, 'R048', None),
 ('witness_r393_lam2_p13_70_rows01.json', 2, 13, 70, 'R048', {0, 1}),
 ('witness_r393_lam2_p19_140.json', 2, 19, 140, 'R049', {0, 1}),
 ('witness_r393_lam2_p23_192.json', 2, 23, 192, 'R049', {0, 3, 21}),
 ('witness_r393_lam2_p29_300.json', 2, 29, 300, 'R049', {0, 3, 27}),
 ('witness_r393_lam2_p31_352.json', 2, 31, 352, 'R049', {0, 1}),
 ('witness_r393_lam2_p37_494.json', 2, 37, 494, 'R049', {0, 1}),
 ('witness_r393_lam2_p41_588.json', 2, 41, 588, 'R049', {0, 3, 39}),
 ('witness_r393_lam2_p43_660.json', 2, 43, 660, 'R049', {0, 1}),
 ('witness_r393_lam3_p17_120.json', 3, 17, 120, 'R049', None),
 ('witness_r393_lam2_p11_48.json', 2, 11, 48, 'R049 (file name pattern of section 32)', {0, 3, 9}),
]

def mode_witness():
    for fn, lam, p, n, rid, allowed in FILES:
        path = os.path.join(WDIR, fn)
        if not os.path.exists(path):
            print(fn, ': FILE NOT IN THE REPOSITORY', '(' + rid + ')'); continue
        d = json.load(open(path)); C = Ctx(d['p'], d['lambda'])
        F = [({C.parse(t) for t in A}, {C.parse(t) for t in B}) for A, B in d['products']]
        hdr = d['p'] == p and d['lambda'] == lam
        quad = all(bin(m).count('1') == 2 for A, B in F for m in A | B)
        eq = expand(F) == C.Q()
        corr = [(A, B) for A, B in F if is_correction(C, A, B)]
        orb = [(A, B) for A, B in F if not is_correction(C, A, B)]
        keys = {(frozenset(A), frozenset(B)) for A, B in orb}
        closed = all((C.gS(A), C.gS(B)) in keys for A, B in orb)
        k = len(keys) // p
        msg = '%s | %s | header ok %s | products %d (claimed %d) | all factors quadratic %s | expansion equals Q_p: %s | orbit products %d = %d x p, closed under g: %s | corrections %d' % (
            fn, rid, hdr, len(F), n, quad, eq, len(orb), k, closed, len(corr))
        if lam == 2:
            L, _, _ = lb34(C)
            ref = {}
            for A, B in L:
                la, pa = C.split(A); lb, pb = C.split(B); ref[(pa, pb)] = (la, lb)
            mine = {}
            for A, B in orb:
                la, pa = C.split(A); lb, pb = C.split(B); mine[(pa, pb)] = (la, lb)
            same = set(ref) == set(mine) and len(mine) == len(orb)
            msg += ' | pure parts equal LB34: %s' % same
            if same:
                moved = set(); delta = 0
                for key in ref:
                    for side in (0, 1):
                        for a in range(p):
                            dd = ref[key][side].get(a, set()) ^ mine[key][side].get(a, set())
                            if dd: moved.add(a); delta += len(dd)
                msg += ' | rows whose linear parts differ from LB34: %s | changed monomials per orbit: %s' % (
                    sorted(moved), delta / p)
                if allowed is not None: msg += ' | inside the stated rows %s: %s' % (sorted(allowed), moved <= allowed)
        print(msg, flush=True)

# ---------------------------------------------------------------- section 32, four monomials
def mode_four(ps):
    for p in ps:
        C = Ctx(p); prods, corr, _ = lb34(C); k, e = divmod(p, 3)
        assert e == 1
        x = lambda i: C.v('x', i); y = lambda i: C.v('y', i); z = lambda i: C.v('z', i); w = lambda i: C.v('w', i)
        a = 3 * k; hits = []; tested = 0
        for j in range(k):
            r = 3 * j
            for e_ in range(p):
              for (X0, X1) in ((0, 1),):
                new = []
                for idx, (A, B) in enumerate(prods):
                    A = set(A); B = set(B); b = idx % p; blk = idx // p
                    if blk == j:      # P' = y_b z_{r+1+b}, P = y_b z_{r+2+b} + z_{r+1+b} w_{r+2b+2}
                        A ^= {x(X0) | y(b)}; B ^= {x(X0) | w(r + 2 * b + 2)}
                    if blk == k:      # P = z_{a+b} w_{a+2b}, P' = 0
                        A ^= {x(X0) | w(a + 2 * b)}; B ^= {x(X1) | y(b + e_)}
                    new.append((A, B))
                R = expand(new) ^ C.Q(); tested += 1
                if any(C.xdeg(q) != 2 for q in R): print('   NOT in the kernel: triple', j, 'e', e_); continue
                rk, _ = flatten_rank(C, R)
                if rk < len(corr): hits.append((j, e_, rk))
        print('p', p, '| LB34 corrections', len(corr), '| candidates tested', tested,
              '| (triple index j, shift e, new rank) with rank below LB34:', hits, flush=True)

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'witness'
    args = [int(a) for a in sys.argv[2:]]
    if mode == 'witness': mode_witness()
    elif mode == 'lb34': mode_lb34(args or [5, 7, 11, 13, 17, 19, 23])
    elif mode == 'four': mode_four(args or [7, 13])
