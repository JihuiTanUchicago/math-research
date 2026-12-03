# Round 795: sanity checks of R186 on recorded objects.
# (1) r777 relaxed point (D1 = D2): R186 determinant must vanish. (2) round 774 circuit point: offdiag proportionality.
import pickle, sympy as sp
exec(open('r777_explicit.py').read().split("print('pattern ok'")[0])
Ms = [M(g) for g in range(4)]
# kernel relation of the circuit form: D_p = M_p + N_p M_0 (p = 1, 2), M_3 diagonal; rows span v^perp with v = (1, -N1, -N2, 0)
off = lambda Mm: sp.Matrix(3, 3, lambda i, j: 0 if i == j else Mm[i, j])
X = off(Ms[0]); u = [1, -N1, -N2, 0]
print('offdiag(M_g) = u_g X:', all(off(Ms[g]) == u[g] * X for g in range(4)))
Dm = sp.Matrix([[Ms[g][i, i] for g in range(4)] for i in range(3)] + [u])
print('R186 determinant (should be 0, since D1 = D2):', Dm.det())
