#!/usr/bin/env python3
"""Second AI audit (run 51) of proofs/ALGEBRAIC_CERTIFICATES_CLAUDE.md (round 981) and of two facts quoted in
proofs/Q444_NUMERICAL_CLAUDE.md. Standard library only; independent of experiments/s26/r981_ns.py.

Restriction system of <n,n,n> onto <q>: unknown q x n^2 matrices A, B, C; equations
   g_ijk = sum_{a,b,c} A[i][(a,b)] B[j][(b,c)] C[k][(c,a)] - delta_ijk.
GRADING. Give A-variables weight (1,0), B-variables (-1,1), C-variables (0,-1). Every g_ijk is homogeneous of weight 0,
so the weight-0 components of the multipliers of a Nullstellensatz certificate 1 = sum p_ijk g_ijk form a certificate
of no larger degree, and weight-0 monomials have deg_A = deg_B = deg_C. Hence: a certificate with multiplier degree
<= 5 exists iff one exists with multipliers in tridegrees (0,0,0) and (1,1,1). That is a small linear system
(27 + 27 * 12^3 = 46683 columns for n = 2, q = 3), solved here modulo several primes.
Modes:
  ns        controls and <2,2,2> -> <3>
  m444      the 9-cell induced matching of <4,4,4> printed in experiments/s22/r937_near9.txt and the
            'tenth row' statement of F115
"""
import sys, itertools, time

def system(n, q):
    N = n * n
    A = lambda i, a, b: i * N + a * n + b
    B = lambda j, b, c: q * N + j * N + b * n + c
    C = lambda k, c, a: 2 * q * N + k * N + c * n + a
    f = {}
    for i, j, k in itertools.product(range(q), repeat=3):
        f[(i, j, k)] = [(A(i, a, b), B(j, b, c), C(k, c, a)) for a, b, c in itertools.product(range(n), repeat=3)]
    return q * N, f

def in_span_of_one(n, q, P, with_cubic_multipliers):
    """is 1 in the span of { g_ijk } (and { x y z g_ijk } if with_cubic_multipliers) over F_P ?"""
    V, f = system(n, q)
    xs = range(V); ys = range(V, 2 * V); zs = range(2 * V, 3 * V)
    ONE = ()
    def column_iter():
        for key, terms in f.items():
            v = {t: 1 for t in terms}
            if key[0] == key[1] == key[2]: v[ONE] = P - 1
            yield v
        if with_cubic_multipliers:
            for x in xs:
                for y in ys:
                    for z in zs:
                        for key, terms in f.items():
                            v = {}
                            for (a, b, c) in terms:
                                m = (min(x, a), max(x, a), min(y, b), max(y, b), min(z, c), max(z, c))
                                v[m] = (v.get(m, 0) + 1) % P
                            if key[0] == key[1] == key[2]: v[(x, y, z)] = P - 1
                            yield v
    basis = {}
    def reduce(v):
        while v:
            piv = max(v)                      # tuples: longer/greater first; () is the smallest key
            b = basis.get(piv)
            if b is None: return piv
            c = v[piv]
            for m, cc in b.items():
                nv = (v.get(m, 0) - c * cc) % P
                if nv: v[m] = nv
                else: del v[m]
        return None
    ncol = 0; rank = 0
    for v in column_iter():
        ncol += 1
        piv = reduce(v)
        if piv is not None:
            inv = pow(v[piv], P - 2, P); basis[piv] = {m: c * inv % P for m, c in v.items()}; rank += 1
    t = {ONE: 1}
    return reduce(t) is None, ncol, rank

def mode_ns():
    T0 = time.time()
    for P in (32003, 65521, 2147483647):
        r = in_span_of_one(1, 2, P, False); print('p = %d: <1,1,1> -> <2>, multiplier degree 0: certificate %s (columns %d, rank %d)' % ((P,) + r))
        assert not r[0]
        r = in_span_of_one(1, 2, P, True); print('p = %d: <1,1,1> -> <2>, multiplier degree <= 5 (positive control): certificate %s (columns %d, rank %d)' % ((P,) + r))
        assert r[0]
        r = in_span_of_one(2, 2, P, True); print('p = %d: <2,2,2> -> <2> (feasible, negative control): certificate %s (columns %d, rank %d)' % ((P,) + r))
        assert not r[0]
        r = in_span_of_one(2, 3, P, True); print('p = %d: <2,2,2> -> <3>, multiplier degree <= 5: certificate %s (columns %d, rank %d)  %.0fs' % ((P,) + r + (time.time() - T0,)), flush=True)

def mode_m444():
    n = 4
    cells = {(i * n + j, j * n + k, k * n + i) for i, j, k in itertools.product(range(n), repeat=3)}
    S = [(1, 6, 8), (3, 12, 0), (4, 1, 5), (6, 10, 9), (7, 15, 13), (8, 0, 2), (9, 7, 14), (13, 5, 7), (14, 8, 3)]
    assert all(s in cells for s in S)
    Sf = [{s[f] for s in S} for f in range(3)]
    assert all(len(Sf[f]) == 9 for f in range(3))
    box = [c for c in cells if all(c[f] in Sf[f] for f in range(3))]
    print('<4,4,4>: the 9 cells are support cells, pairwise disjoint; support cells in their box:', len(box))
    assert sorted(box) == sorted(S)
    # tenth row: a, b, c with T(a, e_J, e_K) = 0 for J in S_2, K in S_3 (and cyclically), T(a, b, c) = 1.
    # For fixed (J, K) at most one I has (I, J, K) in the support, so the condition reads a_I = 0 for that I.
    free = []
    for f in range(3):
        g, h = [x for x in range(3) if x != f]
        killed = {c[f] for c in cells if c[g] in Sf[g] and c[h] in Sf[h]}
        free.append(set(range(16)) - killed)
    print('  coordinates on which a tenth row may be nonzero (after the conditions with two matching rows):', [sorted(x) for x in free])
    rest = [c for c in cells if all(c[f] in free[f] for f in range(3))]
    print('  support cells inside free x free x free:', rest)
    print('  unused values per coordinate:', [16 - len(Sf[f]) for f in range(3)])
    if not rest: print('  => T(a, b, c) = 0 for every admissible tenth row, over every field: the matching cannot be extended by one row')

if __name__ == '__main__':
    {'ns': mode_ns, 'm444': mode_m444}[sys.argv[1]]()
