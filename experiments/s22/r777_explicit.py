# Round 777: explicit point for the relaxed full system of r777_dump_4_171_1 (D_1, D_2 dependent), exact arithmetic.
import pickle, sympy as sp
H, q, circ, pat, sdr, r, others = pickle.load(open('r777_dump_4_171_1.pkl', 'rb'))
R = sp.Rational
c0 = sp.Matrix([1, 1, 0]); c3 = sp.Matrix([1, -1, 0])
s, t, al = R(1), R(1), R(2)
CT = sp.Matrix([[c0[0], c0[1]], [c3[0], c3[1]]])          # rows c0, c3
Bm = sp.diag(s, t) * CT.T.inv()                            # [b3 b0] on coords 0,1: B C^T = diag(s, t)
b3 = sp.Matrix([Bm[0, 0], Bm[1, 0], 0]); b0 = sp.Matrix([Bm[0, 1], Bm[1, 1], 0])
g1 = R(1); g2 = -g1 * b3[1] / b0[1]                        # w = g2 b0 + g1 b3 has w[1] = 0
w = g2 * b0 + g1 * b3; om = w[0]
N1 = R(3); N2 = N1 * g2 / g1                               # gamma1 / gamma2 = N1 / N2
b1 = sp.Matrix([-N1 * om / g1, 0, 5]); b2 = -al * b1
c1 = al * c0 + g1 * sp.Matrix([0, 0, 1]); c2 = al * c3 + g2 * sp.Matrix([0, 0, 1])
B = {0: b0, 1: b1, 2: b2, 3: b3}; C = {0: c0, 1: c1, 2: c2, 3: c3}
ok = all((B[v][i] != 0) == bool(pat[('b', v, i)]) for v in B for i in range(3)) and all((C[u][i] != 0) == bool(pat[('c', u, i)]) for u in C for i in range(3))
M = lambda g: sum((B[x[1]] * C[x[2]].T for x in H if x[0] == g), sp.zeros(3, 3))
D1 = M(1) + N1 * M(0); D2 = M(2) + N2 * M(0); M3 = M(3)
isdiag = lambda X: all(X[i, j] == 0 for i in range(3) for j in range(3) if i != j)
print('pattern ok', ok, 'N1', N1, 'N2', N2)
print('D1', D1.tolist(), 'diag', isdiag(D1), 'SDR entry', D1[sdr[1], sdr[1]])
print('D2', D2.tolist(), 'diag', isdiag(D2), 'SDR entry', D2[sdr[2], sdr[2]])
print('M3', M3.tolist(), 'diag', isdiag(M3), 'SDR entry', M3[others[3], others[3]])
print('D1 - (N1/N2) D2 =', (D1 - N1 / N2 * D2).tolist())
