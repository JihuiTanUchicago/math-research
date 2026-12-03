# Round 774: explicit solution of the dump-0 circuit system (derived by hand), checked exactly.
import pickle, sympy as sp
H, q, circ, pat, sdr, r = pickle.load(open('r773_dump_0.pkl', 'rb'))
R = sp.Rational
b1_0, b1_1, g0, g2, d2, N1, N2, lam, c20, c21, b3_2 = R(1), R(2), R(1), R(3), R(5), R(7), None, R(2), R(1), R(4), R(1)
b1 = [b1_0, b1_1, 0]
b3 = [-(g2 / d2) * b1_0, -(g2 / d2) * b1_1, b3_2]
b0 = [-lam * b3[0], -N1 * b3[1], -lam * b3[2]]
N2 = (g2 / d2) * (lam - N1) * c20 / g0
c3 = [g0, 0, g2]; c0 = [0, 0, d2]; c2 = [c20, c21, 0]; c1 = [lam * c20, lam * c21, 0]
v0 = (N1 - lam) * b3[0]; u0 = -v0 * d2 / g2
b2 = [u0 - N1 * b1_0, -N1 * b1_1, 0]
B = {0: b0, 1: b1, 2: b2, 3: b3}; C = {0: c0, 1: c1, 2: c2, 3: c3}
ok_pat = all((B[v][i] != 0) == bool(pat[('b', v, i)]) for v in B for i in range(3)) and all((C[u][i] != 0) == bool(pat[('c', u, i)]) for u in C for i in range(3))
def M(g, wq=None):
    Mm = sp.zeros(3, 3)
    for x in H:
        if x[0] == g: Mm += sp.Matrix(B[x[1]]) * sp.Matrix(C[x[2]]).T
    return Mm
X1 = M(1) + N1 * M(0); X2 = M(2) + N2 * M(0)
print('pattern ok', ok_pat, 'N2', N2)
print('X1', X1.tolist()); print('X2', X2.tolist()); print('M3', M(3).tolist())
