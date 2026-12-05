#!/usr/bin/env python3
"""Auditor checks (run 52) for R081 (proofs/LOWER_BOUND_PROGRAM_CLAUDE_01.md,
round 468): commutative relative construction.  Standard library only
(the author's r468.py needs sympy, absent here).

  crit     the commutative ideal criterion: every generator of U' times every
           quadratic monomial is a combination of criterion monomials
  guards   steps 4 and 5 with indeterminate coefficients: expand
           sum_i (A_i + y u_i + z u'_i + al_i yz)(B_i + y v_i + z v'_i + be_i yz)
           with u_i, u'_i, v_i, v'_i generic linear forms in ALL local
           variables other than y, z (s = 2 blocks), list every monomial
           outside the criterion together with its coefficient, and check
           the table of step 4 and the reading of step 5
  forward  forward direction for every satisfying assignment of four
           3-CNFs (clause blocks and Boolean blocks, integer coefficients);
           also the two facts used by R086 (round 480): the factors F_i, G_i
           have disjoint variable supports and Q_* - sum F_i G_i is
           multilinear (asserted for every assignment)
Polynomials: dict {sorted tuple of names: integer}.  Names starting with '#'
are coefficient indeterminates.
"""
import sys, itertools
sys.dont_write_bytecode = True

def add(f, g, c=1):
    h = dict(f)
    for m, v in g.items():
        w = h.get(m, 0) + c * v
        if w: h[m] = w
        else: h.pop(m, None)
    return h
def mul(f, g):
    h = {}
    for m, v in f.items():
        for n, w in g.items():
            k = tuple(sorted(m + n)); h[k] = h.get(k, 0) + v * w
    return {k: v for k, v in h.items() if v}
def V(n): return {(n,): 1}
def S(*fs):
    h = {}
    for f in fs: h = add(h, f)
    return h
def sc(f, c): return {m: c * v for m, v in f.items() if c * v}

GUARD = ['p', 'q', 'pp', 'qq', 'r', 's', 'rr', 'ss']
OUT = ['a', 'b', 'c', 'd']
def kind(v):
    if v[0] == '#': return 'sym'
    if v in ('y', 'z'): return 'yz'
    if v.startswith('anc'): return 'anc'
    return 'out' if v.rstrip('0123456789') in OUT else 'guard'
def blk(v): return v[len(v.rstrip('0123456789')):]
def nm(v): return v.rstrip('0123456789')

def criterion(m):
    """m: tuple of variable names (no symbols). True iff m is one of the
    monomials listed in the commutative ideal criterion."""
    ks = [kind(v) for v in m]
    if 'anc' in ks and ('y' in m or 'z' in m): return True
    if any(m.count(v) >= 2 and kind(v) != 'anc' for v in m): return True
    if ks.count('out') >= 2: return True
    st = set(m)
    for v in m:
        i = blk(v)
        if nm(v) == 'p' and ({'a' + i, 'b' + i} & st): return True
        if nm(v) == 'r' and ({'c' + i, 'd' + i} & st): return True
        if nm(v) == 'rr' and 'y' in st: return True
        if nm(v) == 'pp' and 'z' in st: return True
    return False

def local_vars(s):
    return [n + str(i) for i in range(s) for n in OUT + GUARD]

def crit():
    s = 2; anc = ['anc%d' % j for j in range(3)]
    loc = local_vars(s) + ['y', 'z']; allv = loc + anc
    gens = []
    for i in map(str, range(s)):
        gens += [('a' + i, 'c' + i), ('a' + i, 'd' + i), ('b' + i, 'c' + i), ('b' + i, 'd' + i)]  # monomials of D
        gens += [('p' + i, 'a' + i), ('p' + i, 'b' + i), ('r' + i, 'c' + i), ('r' + i, 'd' + i), ('y', 'rr' + i), ('z', 'pp' + i)]
    gens += [('y', w) for w in anc] + [('z', w) for w in anc] + [(v, v) for v in loc]
    bad = 0; n = 0
    for g in gens:
        for q in itertools.combinations_with_replacement(allv, 2):
            n += 1
            if not criterion(tuple(sorted(g + q))): bad += 1
    print('crit: %d products generator-monomial x quadratic monomial, outside the criterion: %d' % (n, bad))
    assert bad == 0

def guards():
    s = 2; loc = local_vars(s)
    def lf(tag, i): return S(*[{(('#%s%d_%s' % (tag, i, x)), x): 1} for x in loc])
    tot = {}
    for i in range(s):
        I = str(i)
        A = S(mul(V('p' + I), V('q' + I)), mul(V('pp' + I), V('qq' + I)))
        B = S(mul(V('r' + I), V('s' + I)), mul(V('rr' + I), V('ss' + I)))
        yz = mul(V('y'), V('z'))
        F = S(A, mul(V('y'), lf('u', i)), mul(V('z'), lf("u'", i)), mul({('#al%d' % i,): 1}, yz))
        G = S(B, mul(V('y'), lf('v', i)), mul(V('z'), lf("v'", i)), mul({('#be%d' % i,): 1}, yz))
        tot = add(tot, mul(F, G)); tot = add(tot, mul(A, B), -1)
    # tot = anchor-free part of sum F_i G_i - sum A_i B_i ; the term yz C_0 has two outputs (criterion)
    coef = {}
    for m, v in tot.items():
        var = tuple(x for x in m if x[0] != '#'); sym = tuple(x for x in m if x[0] == '#')
        coef.setdefault(var, {})[sym] = v
    outside = {m: c for m, c in coef.items() if not criterion(m)}
    print('guards: %d monomials in the anchor-free part, %d outside the criterion' % (len(coef), len(outside)))
    outs = [n + str(i) for i in range(s) for n in OUT]
    bad = 0
    for i in range(s):
        I = str(i)
        table = [(('y', 'pp' + I, 'qq' + I), 'v', lambda x: False),
                 (('y', 'r' + I, 's' + I), 'u', lambda x: x in ('c' + I, 'd' + I)),
                 (('z', 'rr' + I, 'ss' + I), "u'", lambda x: False),
                 (('z', 'p' + I, 'q' + I), "v'", lambda x: x in ('a' + I, 'b' + I))]
        for base, tag, allowed in table:
            for x in outs:
                m = tuple(sorted(base + (x,)))
                c = coef.get(m, {})
                exp = {('#%s%d_%s' % (tag, i, x),): 1}
                if c != exp: bad += 1; print('  coefficient mismatch', m, c)
                if criterion(m) != allowed(x): bad += 1; print('  criterion mismatch', m)
    print('guards: step 4 table (4 monomial types x %d blocks x %d outputs): mismatches %d' % (s, len(outs), bad))
    assert bad == 0
    # which output coefficients are forced to vanish by single-term coefficients outside the criterion
    forced = set()
    for m, c in outside.items():
        if len(c) == 1:
            (sym,), = c.keys() if len(list(c.keys())[0]) == 1 else (((None,),),)
            if sym: forced.add(sym)
    exp_forced = set()
    for i in range(s):
        I = str(i)
        for x in outs:
            exp_forced.add('#v%d_%s' % (i, x)); exp_forced.add("#u'%d_%s" % (i, x))
            if x not in ('c' + I, 'd' + I): exp_forced.add('#u%d_%s' % (i, x))
            if x not in ('a' + I, 'b' + I): exp_forced.add("#v'%d_%s" % (i, x))
    fo = {f for f in forced if f.split('_')[1] in outs}
    print('guards: output coefficients forced to zero: %d, expected by step 4: %d, equal: %s' % (len(fo), len(exp_forced), fo == exp_forced))
    assert fo == exp_forced
    # step 5: project guards to zero, impose step 4, drop monomials with a square of y or z
    proj = {}
    for m, v in tot.items():
        var = [x for x in m if x[0] != '#']; sym = [x for x in m if x[0] == '#']
        if any(kind(x) == 'guard' for x in var): continue
        if any(x in exp_forced for x in sym): continue
        if var.count('y') >= 2 or var.count('z') >= 2: continue
        proj[m] = v
    want = {}
    for i in range(s):
        I = str(i)
        u = S(*[{('#u%d_%s' % (i, x), x): 1} for x in ('c' + I, 'd' + I)])
        vp = S(*[{("#v'%d_%s" % (i, x), x): 1} for x in ('a' + I, 'b' + I)])
        want = add(want, mul(mul(V('y'), V('z')), mul(u, vp)))
    print('guards: step 5 projection equals yz * sum u_i^out v_i\'^out:', proj == want)
    assert proj == want

def forward():
    def run(clauses, nv):
        # matrices with entries affine in parameters: dict param -> coeff, '' for the constant
        X = lambda k: {'x%d' % k: 1}
        lf = lambda lit: ({'': 1, 'x%d' % abs(lit): -1} if lit > 0 else X(abs(lit)))
        mats = []
        for j, cl in enumerate(clauses):
            al, be, ga = [lf(l) for l in cl]; w = {'w%d' % j: 1}
            mats.append([[{'': 1}, al], [be, w]]); mats.append([[{'': 1}, w], [ga, {}]])
        for k in range(1, nv + 1): mats.append([[{'': 1}, X(k)], [X(k), X(k)]])
        s = len(mats)
        P = [mul(V('anc%d_0' % i), V('anc%d_1' % i)) for i in range(s)]
        R = [mul(V('anc%d_2' % i), V('anc%d_3' % i)) for i in range(s)]
        A = [S(mul(V('p%d' % i), V('q%d' % i)), mul(V('pp%d' % i), V('qq%d' % i))) for i in range(s)]
        B = [S(mul(V('r%d' % i), V('s%d' % i)), mul(V('rr%d' % i), V('ss%d' % i))) for i in range(s)]
        mono = lambda i, rw, cl: mul(V(['a', 'b'][rw] + str(i)), V(['c', 'd'][cl] + str(i)))
        def Cat(val):
            h = {}
            for i in range(s):
                for rw in range(2):
                    for cl in range(2):
                        e = sum(c * val.get(k, 0) for k, c in mats[i][rw][cl].items())
                        h = add(h, mono(i, rw, cl), e)
            return h
        C0 = Cat({'': 1})
        yz = mul(V('y'), V('z'))
        Qs = mul(yz, C0)
        for i in range(s): Qs = add(Qs, mul(S(P[i], A[i]), S(R[i], B[i])))
        def gen_divisible(m):   # divisible by a monomial generator of U'
            st = set(m)
            if any(kind(v) == 'anc' for v in m) and ('y' in st or 'z' in st): return True
            if any(m.count(v) >= 2 and kind(v) != 'anc' for v in m): return True
            for v in m:
                i = blk(v)
                if nm(v) == 'p' and ({'a' + i, 'b' + i} & st): return True
                if nm(v) == 'r' and ({'c' + i, 'd' + i} & st): return True
                if nm(v) == 'rr' and 'y' in st: return True
                if nm(v) == 'pp' and 'z' in st: return True
            return False
        ok = tot = neg = 0
        for asg in itertools.product([0, 1], repeat=nv):
            sat = all(any((asg[abs(l) - 1] == 1) == (l > 0) for l in cl) for cl in clauses)
            val = {'': 1}
            for k in range(nv): val['x%d' % (k + 1)] = asg[k]
            for j, cl in enumerate(clauses):
                al, be = [sum(c * val.get(k, 0) for k, c in lf(l).items()) for l in cl[:2]]
                val['w%d' % j] = al * be
            diff = dict(Qs)
            for i in range(s):
                M = [[sum(c * val.get(k, 0) for k, c in e.items()) for e in row] for row in mats[i]]
                # M = v u^T with v = (1, M10) (rows a, b), u = (1, M01) (columns c, d); valid iff det = 0
                u = S(V('c%d' % i), sc(V('d%d' % i), M[0][1])); v = S(V('a%d' % i), sc(V('b%d' % i), M[1][0]))
                Fi, Gi = S(P[i], A[i], mul(V('y'), u)), S(R[i], B[i], mul(V('z'), v))
                # R086: the two factors of every relative product have disjoint variable supports
                assert not ({x for m in Fi for x in m} & {x for m in Gi for x in m})
                diff = add(diff, mul(Fi, Gi), -1)
            # R086: the difference is multilinear, so every cofactor monomial is disjoint from its generator
            assert all(len(set(m)) == len(m) for m in diff)
            rest = {m: c for m, c in diff.items() if not gen_divisible(m)}
            # must be yz * (element of D) = yz * (C_0 - C(assignment point)) for a satisfying assignment
            want = mul(yz, add(C0, Cat(val), -1))
            good = (rest == want)
            if sat: tot += 1; ok += good
            else: neg += (not good)
        return s, ok, tot, neg, 2 ** nv - tot
    for clauses, nv in [([(1, 2, 3)], 3), ([(1, -2, 3), (-1, 2, -3)], 3), ([(1, 2, -3), (-1, -2, 3), (2, 3, 1)], 3),
                        ([(1, 2, 3), (-1, 2, 3), (1, -2, 3), (1, 2, -3), (-1, -2, 3), (-1, 2, -3), (1, -2, -3)], 3)]:
        s, ok, tot, neg, nn = run(clauses, nv)
        print('forward: %d clauses, s = %d blocks: identity for %d of %d satisfying assignments; fails (as it must) for %d of %d others'
              % (len(clauses), s, ok, tot, neg, nn))
        assert ok == tot and neg == nn

mode = sys.argv[1] if len(sys.argv) > 1 else 'all'
if mode in ('crit', 'all'): crit()
if mode in ('guards', 'all'): guards()
if mode in ('forward', 'all'): forward()
