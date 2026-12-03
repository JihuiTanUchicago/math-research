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
                lit = {}
                for x, w in cells:
                    if pat.get(('b', x[1], i), 0) and pat.get(('c', x[2], j), 0): lit[('b', x[1], i)] = 1; lit[('c', x[2], j)] = 1
                    elif not pat.get(('b', x[1], i), 0): lit[('b', x[1], i)] = 0
                    else: lit[('c', x[2], j)] = 0
                if i != j: offd.append((e, lit))
                elif i == k: need.append((e, lit))
    return syms, offd, need
def rule(H, q, circ, pat, sdr, others, r, verbose=False):
    syms, offd, need = entries(H, q, circ, pat, sdr, others, r)
    gens = list(syms.values()); n = len(gens)
    def split(e):
        P = sp.Poly(e, *gens); return [(tuple(m), Fraction(int(sp.numer(c)), int(sp.denom(c)))) for m, c in P.terms()]
    for e, lit in offd:
        if e != 0 and len(split(e)) == 1:
            if verbose: print('single monomial entry', e)
            return True, lit
    for e, lit in need:
        if e == 0:
            if verbose: print('SDR entry identically zero')
            return True, lit
    rows = []   # (exponent vector, constant): monomial ratio x^v = const
    for e, lit in offd:
        if e == 0: continue
        t = split(e)
        if len(t) == 2:
            (m1, k1), (m2, k2) = t
            rows.append(([a - b for a, b in zip(m1, m2)], -k2 / k1, frozenset([len(rows)]), lit))
    LITS = [row[3] for row in rows]
    # integer row echelon form with constant tracking
    basis = []   # list of (pivot col, vec, const), vec[pivot] > 0
    def reduce(v, c):
        v = list(v); pv = frozenset()
        for piv, bv, bc, bp in basis:
            if v[piv] != 0:
                if v[piv] % bv[piv] != 0: return v, c, False, pv
                t = v[piv] // bv[piv]
                v = [a - t * b for a, b in zip(v, bv)]; c = c / (bc ** t) if t >= 0 else c * (bc ** (-t)); pv = pv | bp
        return v, c, True, pv
    def insert(v, c, p):
        for idx in range(len(basis)):
            piv, bv, bc, bp = basis[idx]
            if v[piv] == 0: continue
            a, b = bv[piv], v[piv]
            while b != 0:
                t = a // b
                bv, v = v, [x - t * y for x, y in zip(bv, v)]
                bc, c = c, (bc / (c ** t) if t >= 0 else bc * (c ** (-t)))
                bp, p = p, bp | p
                a, b = b, a - t * b
            if bv[piv] < 0: bv = [-x for x in bv]; bc = 1 / bc
            basis[idx] = (piv, bv, bc, bp)
        if any(v):
            piv = next(i for i, x in enumerate(v) if x)
            if v[piv] < 0: v = [-x for x in v]; c = 1 / c
            basis.append((piv, v, c, p)); basis.sort(key=lambda z: z[0])
            return None
        return c, p   # zero vector: relation 1 = c
    def core_of(prov, extra=None):
        out = {}
        for k_ in prov: out.update(LITS[k_])
        if extra: out.update(extra)
        return out
    for v, c, p, _ in rows:
        res = insert(v, c, p)
        if res is not None and res[0] != 1 and (res[0] == 0 or res[0] == 2 or res[0] == Fraction(1, 2)):
            if verbose: print('inconsistent torus relation 1 =', res[0])
            return True, core_of(res[1])
    for e, lit in need:
        t = split(e)
        if len(t) == 2:
            (m1, k1), (m2, k2) = t
            v, c, ok, pv = reduce([a - b for a, b in zip(m1, m2)], Fraction(1))
            # x^(m1-m2) = (prod of basis consts) * x^v ; full reduction to v = 0 gives m1/m2 = 1/c
            if ok and not any(v):
                if Fraction(1) / c == -k2 / k1:
                    if verbose: print('forced zero SDR entry', e, 'using', len(pv), 'relations')
                    return True, core_of(pv, lit)
    return False, None
if __name__ == '__main__':
    import pickle, sys
    for fn in sys.argv[1:]:
        t = pickle.load(open(fn, 'rb')); H, q, circ, pat, sdr, r = t[:6]
        others = t[6] if len(t) > 6 else {g: [i for i in range(r) if i not in set(sdr.values())][0] for g in set(x[0] for x in H) if g != q and g not in circ}
        print(fn, rule(H, q, circ, pat, sdr, others, r, verbose=True))
        if fn == 'r773_dump_0.pkl':
            print('  circuit-only part (has a feasible point):', rule([x for x in H if x[0] != 3], q, circ, pat, sdr, {}, r))
