# Round 975: test of the criterion  Q_R(T) >= 2  <=>  the 2x2 minors of M(c) = sum_k c_k T[:,:,k] (quadratic forms in c)
# span a space of dimension >= 2, or a line spanned by an indefinite form.  Compared with a numerical search for a
# restriction (A, B, C) to a 2x2x2 tensor with positive Cayley hyperdeterminant (the real GL-orbit of <2>).
import itertools, random, sys
import numpy as np, sympy as sp
def criterion(T):
    n1, n2, n3 = T.shape; c = sp.symbols('c0:%d' % n3)
    M = sp.Matrix(n1, n2, lambda i, j: sum(sp.Rational(int(T[i, j, k])) * c[k] for k in range(n3)))
    forms = []
    for i, i2 in itertools.combinations(range(n1), 2):
        for j, j2 in itertools.combinations(range(n2), 2):
            q = sp.expand(M[i, j] * M[i2, j2] - M[i, j2] * M[i2, j])
            if q != 0: forms.append(q)
    mons = [c[a] * c[b] for a in range(n3) for b in range(a, n3)]
    rows = [[sp.Poly(q, *c).coeff_monomial(m) for m in mons] for q in forms]
    if not rows: return False, 0
    r = sp.Matrix(rows).rank()
    if r >= 2: return True, r
    q = forms[0]; H = sp.hessian(q, c); ev = [e for e in H.eigenvals()]
    pos = any(sp.re(e) > 0 for e in ev); neg = any(sp.re(e) < 0 for e in ev)
    return (pos and neg), 1
def hdet(S):
    a = S  # Cayley hyperdeterminant via discriminant of det(s P0 + t P1)
    P0, P1 = a[:, :, 0], a[:, :, 1]
    A = np.linalg.det(P0); C = np.linalg.det(P1); B = np.linalg.det(P0 + P1) - A - C
    return B * B - 4 * A * C
def numeric(T, trials=4000, rng=np.random.default_rng(0)):
    n1, n2, n3 = T.shape; best = -np.inf
    for _ in range(trials):
        A = rng.standard_normal((2, n1)); B = rng.standard_normal((2, n2)); C = rng.standard_normal((2, n3))
        S = np.einsum('ia,jb,kc,abc->ijk', A, B, C, T)
        nrm = (np.linalg.norm(S) ** 4) or 1
        best = max(best, hdet(S) / nrm)
    return best > 1e-9, best
def tens(n1, n2, n3, cells):
    T = np.zeros((n1, n2, n3), dtype=int)
    for (i, j, k), v in cells.items(): T[i, j, k] = v
    return T
named = {
 'unit2': tens(2, 2, 2, {(0,0,0):1, (1,1,1):1}),
 'W': tens(2, 2, 2, {(1,0,0):1, (0,1,0):1, (0,0,1):1}),
 'C_over_R': tens(2, 2, 2, {(0,0,0):1, (1,1,0):-1, (0,1,1):1, (1,0,1):1}),
 'even_cube': tens(2, 2, 2, {(0,0,0):1, (1,1,0):1, (0,1,1):1, (1,0,1):1}),
}
# quaternion multiplication tensor (4x4x4): e_i e_j = sign e_k
qm = {}
tab = {(0,0):(0,1),(0,1):(1,1),(0,2):(2,1),(0,3):(3,1),(1,0):(1,1),(2,0):(2,1),(3,0):(3,1),
       (1,1):(0,-1),(2,2):(0,-1),(3,3):(0,-1),(1,2):(3,1),(2,1):(3,-1),(2,3):(1,1),(3,2):(1,-1),(3,1):(2,1),(1,3):(2,-1)}
for (i, j), (k, s) in tab.items(): qm[(i, j, k)] = s
named['quaternions'] = tens(4, 4, 4, qm)
out = []
for name, T in named.items():
    cr = criterion(T); nu = numeric(T)
    out.append((name, cr, nu[0], round(float(nu[1]), 4)))
rng = random.Random(1); mism = 0; tot = 0; agree_stats = {}
for it in range(int(sys.argv[1]) if len(sys.argv) > 1 else 150):
    n1, n2, n3 = rng.choice([(2,2,2),(2,3,2),(3,3,2),(2,2,3),(3,3,3)])
    dens = rng.choice([0.2, 0.3, 0.45])
    T = tens(n1, n2, n3, {c: rng.choice([-1, 1]) for c in itertools.product(range(n1), range(n2), range(n3)) if rng.random() < dens})
    cr = criterion(T)[0]; nu = numeric(T, trials=1500)[0]; tot += 1
    agree_stats[(cr, nu)] = agree_stats.get((cr, nu), 0) + 1
    if cr != nu: mism += 1; print('MISMATCH', T.tolist(), cr, nu, flush=True)
for o in out: print(o)
print('random', tot, 'mismatches', mism, 'counts (criterion, numeric):', agree_stats)
