# Round 1090: subrank of field multiplication Mult_K over F.
# Criterion (trace duality): Q_F(Mult_A) >= r iff exist x_1..x_r, y_1..y_r in A with
# {x_i y_i} linearly independent modulo U = span{x_i y_j : i != j}.
# (1) exhaustive check over F_p for small F_{p^n}; (2) Lagrange construction over Q for K = Q(2^{1/n}).
import itertools, sys
from fractions import Fraction
import sympy as sp

def gf_tables(p, n, modpoly):
    # elements as tuples of length n (coeffs of 1, t, ..., t^{n-1}); modpoly monic degree n coeffs list low->high (length n+1)
    elems = list(itertools.product(range(p), repeat=n))
    idx = {e: i for i, e in enumerate(elems)}
    def mul(a, b):
        c = [0]*(2*n-1)
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    c[i+j] = (c[i+j] + ai*bj) % p
        for d in range(2*n-2, n-1, -1):
            f = c[d]
            if f:
                for k in range(n+1):
                    c[d-n+k] = (c[d-n+k] - f*modpoly[k]) % p
        return tuple(c[:n])
    N = len(elems)
    M = [[idx[mul(elems[i], elems[j])] for j in range(N)] for i in range(N)]
    return elems, M

def rank_mod_p(vecs, p):
    rows = [list(v) for v in vecs]
    r = 0; ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] % p), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c], p-2, p)
        rows[r] = [(v*inv) % p for v in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(a - f*b) % p for a, b in zip(rows[i], rows[r])]
        r += 1
    return r

def has_witness(p, n, modpoly, r):
    elems, M = gf_tables(p, n, modpoly)
    one = elems.index(tuple([1]+[0]*(n-1)))
    nz = [i for i in range(len(elems)) if any(elems[i])]
    # WLOG x_1 = y_1 = 1 (scaling x by unit u, y by unit v multiplies all products by uv)
    for xs in itertools.combinations(nz, r-1):
        X = [one] + list(xs)
        for ys in itertools.permutations(nz, r-1):
            Y = [one] + list(ys)
            off = [elems[M[X[i]][Y[j]]] for i in range(r) for j in range(r) if i != j]
            dia = [elems[M[X[i]][Y[i]]] for i in range(r)]
            ru = rank_mod_p(off, p) if off else 0
            if rank_mod_p(off + dia, p) == ru + r:
                return (X, Y)
    return None

out = []
cases = [(2,2,[1,1,1]),(2,3,[1,1,0,1]),(2,4,[1,1,0,0,1]),(3,2,[1,0,1]),(3,3,[1,2,0,1]),(5,2,[2,0,1])]
for p, n, mp in cases:
    res = {}
    for r in range(1, n+1):
        w = has_witness(p, n, mp, r)
        res[r] = w is not None
        if w is None: break
    best = max(k for k, v in res.items() if v)
    out.append(f"F_{p}^{n}: Q = {best}  (ceil(n/2) = {(n+1)//2}) tested r: {res}")
    print(out[-1]); sys.stdout.flush()

# Lagrange construction over Q in K = Q(t), t^n = 2, r = floor((n+1)/2), a_k = 0..r-1
t = sp.symbols('t')
for n in range(2, 10):
    r = (n+1)//2
    a = list(range(r))
    g = sp.prod([t - ak for ak in a])
    L = [sp.expand(sp.cancel(g/(t - a[i]))) for i in range(r)]
    def red(f):
        return sp.Poly(sp.rem(sp.expand(f), t**n - 2, t), t)
    def vec(f):
        c = red(f).all_coeffs()[::-1]
        return [sp.Rational(x) for x in c] + [0]*(n - len(c))
    off = [vec(L[i]*L[j]) for i in range(r) for j in range(r) if i != j]
    dia = [vec(L[i]**2) for i in range(r)]
    ru = sp.Matrix(off).rank() if off else 0
    rt = sp.Matrix(off + dia).rank()
    out.append(f"Q(2^(1/{n})): r = {r}, rank U = {ru}, rank(U+D) = {rt}, witness = {rt == ru + r}")
    print(out[-1]); sys.stdout.flush()
open('r1090_out.txt', 'w').write("\n".join(out) + "\n")
