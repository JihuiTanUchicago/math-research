# Round 981 (item 34): degree-d Hilbert Nullstellensatz certificates for the restriction system of <2,2,2> onto <3>.
# Unknowns: X_i, Y_j, Z_k (2x2 matrices, i, j, k = 1..3); equations g_ijk = tr(X_i Y_j Z_k) - delta_ijk (27 cubics).
# Certificate of degree d: 1 = sum_ijk p_ijk g_ijk with deg p_ijk <= d. Decided by sparse Gaussian elimination mod P
# on the Macaulay matrix (columns m * g_ijk for monomials m of degree <= d). Control: <2,2,2> onto <2> (feasible, so no
# certificate exists for any d) and a sanity system with a known degree-1 certificate.
import itertools, sys, time
P = 32003
def poly_mul(a, b):
    out = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            m = tuple(sorted(ma + mb)); out[m] = (out.get(m, 0) + ca * cb) % P
    return {m: c for m, c in out.items() if c}
def system(q):
    var = {}
    def v(name):
        if name not in var: var[name] = len(var)
        return var[name]
    X = [[[v(('X', i, a, b)) for b in range(2)] for a in range(2)] for i in range(q)]
    Y = [[[v(('Y', i, a, b)) for b in range(2)] for a in range(2)] for i in range(q)]
    Z = [[[v(('Z', i, a, b)) for b in range(2)] for a in range(2)] for i in range(q)]
    gs = []
    for i, j, k in itertools.product(range(q), repeat=3):
        g = {}
        for a, b, c in itertools.product(range(2), repeat=3):  # tr(XYZ) = sum X[a][b] Y[b][c] Z[c][a]
            m = tuple(sorted((X[i][a][b], Y[j][b][c], Z[k][c][a]))); g[m] = (g.get(m, 0) + 1) % P
        if i == j == k: g[()] = (g.get((), 0) - 1) % P
        gs.append({m: c for m, c in g.items() if c})
    return len(var), gs
def certificate_exists(nv, gs, d, tmax):
    T0 = time.time()
    mons = [()]
    for deg in range(1, d + 1):
        mons += list(itertools.combinations_with_replacement(range(nv), deg))
    # sparse elimination: maintain pivots {pivot_row_monomial: vector}; reduce target {(): 1} at the end
    basis = {}  # pivot monomial -> dict vector (normalised pivot coeff 1)
    order = lambda m: (len(m), m)
    def reduce(vec):
        while vec:
            piv = max(vec, key=order)
            if piv in basis:
                c = vec[piv]; b = basis[piv]
                for mm, cc in b.items():
                    nvv = (vec.get(mm, 0) - c * cc) % P
                    if nvv: vec[mm] = nvv
                    else: vec.pop(mm, None)
            else:
                return vec, piv
        return vec, None
    ncols = 0
    for m in mons:
        for g in gs:
            if time.time() - T0 > tmax: return None, ncols
            vec = poly_mul({m: 1}, g); vec, piv = reduce(vec)
            if piv is not None:
                inv = pow(vec[piv], P - 2, P); basis[piv] = {mm: cc * inv % P for mm, cc in vec.items()}
            ncols += 1
    target, piv = reduce({(): 1})
    return (piv is None and not target), ncols
if __name__ == '__main__':
    tmax = float(sys.argv[1]) if len(sys.argv) > 1 else 150
    nv, gs = system(2)
    for d in (0, 1):
        r, n = certificate_exists(nv, gs, d, tmax); print(f'control <2,2,2> -> <2> (feasible): d={d} certificate={r} columns={n}', flush=True)
    nv, gs = system(3)
    print('system q=3: unknowns', nv, 'equations', len(gs), flush=True)
    for d in (0, 1, 2):
        T0 = time.time(); r, n = certificate_exists(nv, gs, d, tmax)
        print(f'<2,2,2> -> <3>: d={d} certificate={r} columns={n} time {time.time()-T0:.0f}s', flush=True)
        if r: break
def extra(tmax):
    # positive control: {x y - 1, y}: certificate 1 = x*(y) - (xy - 1) of degree 1
    gs = [{(0, 1): 1, (): P - 1}, {(1,): 1}]
    print('positive control {xy-1, y}: d=1 certificate', certificate_exists(2, gs, 1, 10)[0], flush=True)
    nv, gs = system(3)
    T0 = time.time(); r, n = certificate_exists(nv, gs, 3, tmax)
    print(f'<2,2,2> -> <3>: d=3 certificate={r} columns={n} time {time.time()-T0:.0f}s', flush=True)
def d4(tmax):
    nv, gs = system(3)
    T0 = time.time(); r, n = certificate_exists(nv, gs, 4, tmax)
    print(f'<2,2,2> -> <3>: d=4 certificate={r} columns={n} time {time.time()-T0:.0f}s', flush=True)
