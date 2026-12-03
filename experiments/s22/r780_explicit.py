# Round 780: try to solve the full system of r778_dump_4_181_1 by hand (round 780 derivation), exact arithmetic.
import pickle, sympy as sp
H, q, circ, pat, sdr, r, others = pickle.load(open('r778_dump_4_181_1.pkl', 'rb'))
R = sp.Rational
N1, N2 = R(2), R(3)
c1 = [R(1), R(1), 0]; c3 = [0, R(1), R(5)]
c0_2 = N1 * c3[2] * c1[1] / c3[1]           # N1 c3[2] c1[1] = c3[1] c0[2]
c0 = [-N1 * c1[0], 0, c0_2]
b2 = [R(1), R(1), 0]
b3_1 = -N1 * b2[1] * c3[2] / c0[2]          # E3
b3_2 = R(7)
b3 = [0, b3_1, b3_2]
b1_2 = -N1 * b3[2] * c1[1] / c3[1]          # E4
b1 = [-N1 * b2[0], 0, b1_2]
c2_0 = -N2 * b3[1] * c1[0] / b2[1]          # E6
c2 = [c2_0, 0, -N2 * c3[2]]
b0_0 = -N2 * b2[0] * c3[1] / c1[1]          # E5
b0 = [b0_0, 0, -N2 * b3[2]]
B = {0: b0, 1: b1, 2: b2, 3: b3}; C = {0: c0, 1: c1, 2: c2, 3: c3}
ok = all((B[v][i] != 0) == bool(pat[('b', v, i)]) for v in B for i in range(3)) and all((C[u][i] != 0) == bool(pat[('c', u, i)]) for u in C for i in range(3))
M = lambda g: sum((sp.Matrix(B[x[1]]) * sp.Matrix(C[x[2]]).T for x in H if x[0] == g), sp.zeros(3, 3))
D1 = M(1) + N1 * M(0); D2 = M(2) + N2 * M(0); M3 = M(3)
print('pattern ok', ok); print('D1', D1.tolist()); print('D2', D2.tolist()); print('M3', M3.tolist())
Dm = sp.Matrix([[D[i, i] for i in range(3)] for D in (D1, D2, M3)])
print('det of diagonals', Dm.det(), 'SDR entries', D1[sdr[1], sdr[1]], D2[sdr[2], sdr[2]], M3[others[3], others[3]])
