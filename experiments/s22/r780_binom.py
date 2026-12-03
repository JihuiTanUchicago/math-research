# Round 780: binomial lattice rule (R179). All coordinates of a pattern and all N_p are nonzero (torus). Every entry
# equation with exactly two monomials, k1 m1 + k2 m2 = 0, gives the Laurent relation m1/m2 = -k2/k1. If the lattice of
# such relations implies, with INTEGER coefficients, that a required-nonzero diagonal entry k1 m1 + k2 m2 (SDR entry,
# two monomials) has m1/m2 = -k2/k1, that entry vanishes identically: contradiction over every field.
# Also reports a lattice inconsistency 1 = c with c - 1 = +-1 (i.e. c in {0, 2}), which is impossible over every field.
import sympy as sp
from fractions import Fraction
def entries(H, q, circ, pat, sdr, others, r):
    syms = {}
    def co(kind, v, i):
        if not pat.get((kind, v, i), 0): return 0
        return syms.setdefault((kind, v, i), sp.Symbol('%s%d_%d' % (kind, v, i)))
    qc = [x for x in H if x[0] == q]; lists = []
    for p in circ:
        Np = syms.setdefault(('N', p), sp.Symbol('N%d' % p))
        lists.append(([(x, 1) for x in H if x[0] == p] + [(x, Np) for x in qc], sdr[p]))
    for g, k in others.items(): lists.append(([(x, 1) for x in H if x[0] == g], k))
    offd, need = [], []
    for cells, k in lists:
        for i in range(r):
            for j in range(r):
                e = sp.expand(sum(w * co('b', x[1], i) * co('c', x[2], j) for x, w in cells))
                if i != j: offd.append(e)
                elif i == k: need.append(e)
    return syms, offd, need
def rule(H, q, circ, pat, sdr, others, r, verbose=False):
    syms, offd, need = entries(H, q, circ, pat, sdr, others, r)
    gens = list(syms.values()); n = len(gens)
    def split(e):
        P = sp.Poly(e, *gens); return [(tuple(m), Fraction(int(sp.numer(c)), int(sp.denom(c)))) for m, c in P.terms()]
    for e in offd:
        if e != 0 and len(split(e)) == 1:
            if verbose: print('single monomial entry', e)
            return True, 'monomial'
    for e in need:
        if e == 0:
            if verbose: print('SDR entry identically zero')
            return True, 'zero SDR entry'
    rows = []   # (exponent vector, constant): monomial ratio x^v = const
    for e in offd:
        if e == 0: continue
        t = split(e)
        if len(t) == 2:
            (m1, k1), (m2, k2) = t
            rows.append(([a - b for a, b in zip(m1, m2)], -k2 / k1))
    # integer row echelon form with constant tracking
    basis = []   # list of (pivot col, vec, const), vec[pivot] > 0
    def reduce(v, c):
        v = list(v)
        for piv, bv, bc in basis:
            if v[piv] != 0:
                if v[piv] % bv[piv] != 0: return v, c, False
                t = v[piv] // bv[piv]
                v = [a - t * b for a, b in zip(v, bv)]; c = c / (bc ** t) if t >= 0 else c * (bc ** (-t))
        return v, c, True
    def insert(v, c):
        # gcd-based insertion keeping an integer basis (Hermite style)
        for idx in range(len(basis)):
            piv, bv, bc = basis[idx]
            if v[piv] == 0: continue
            a, b = bv[piv], v[piv]
            while b != 0:
                t = a // b
                bv, v = v, [x - t * y for x, y in zip(bv, v)]
                bc, c = c, (bc / (c ** t) if t >= 0 else bc * (c ** (-t)))
                a, b = b, a - t * b
            if bv[piv] < 0: bv = [-x for x in bv]; bc = 1 / bc
            basis[idx] = (piv, bv, bc)
        if any(v):
            piv = next(i for i, x in enumerate(v) if x)
            if v[piv] < 0: v = [-x for x in v]; c = 1 / c
            basis.append((piv, v, c)); basis.sort(key=lambda z: z[0])
            return None
        return c   # zero vector: relation 1 = c
    for v, c in rows:
        res = insert(v, c)
        if res is not None and res != 1 and (res == 0 or res == 2 or res == Fraction(1, 2)):
            if verbose: print('inconsistent torus relation 1 =', res)
            return True, 'inconsistent'
    for e in need:
        t = split(e)
        if len(t) == 2:
            (m1, k1), (m2, k2) = t
            v, c, ok = reduce([a - b for a, b in zip(m1, m2)], Fraction(1))
            # x^(m1-m2) = (prod of basis consts) * x^v ; full reduction to v = 0 gives m1/m2 = 1/c
            if ok and not any(v):
                if Fraction(1) / c == -k2 / k1:
                    if verbose: print('forced zero SDR entry', e)
                    return True, 'zero SDR entry'
    return False, None
if __name__ == '__main__':
    import pickle, sys
    for fn in sys.argv[1:]:
        t = pickle.load(open(fn, 'rb')); H, q, circ, pat, sdr, r = t[:6]
        others = t[6] if len(t) > 6 else {g: [i for i in range(r) if i not in set(sdr.values())][0] for g in set(x[0] for x in H) if g != q and g not in circ}
        print(fn, rule(H, q, circ, pat, sdr, others, r, verbose=True))
        if fn == 'r773_dump_0.pkl':
            print('  circuit-only part (has a feasible point):', rule([x for x in H if x[0] != 3], q, circ, pat, sdr, {}, r))
