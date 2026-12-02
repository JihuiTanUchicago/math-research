# Round 709: explicit all-rank-1 full restriction where the carrier read-off fails (any field).
# Cells: x_p=(0,v,u1), y_p=(0,w,u2), x_q=(1,v,u3), y_q=(1,w2,u4); values v=0,w=1,w2=2; u1..u4=0..3.
# c_u1 = c_u2 = e0, c_u3 = c_u4 = e1; b_v = (1,1), b_w = (0,-1), b_w2 = (-1,0); A = I.
import numpy as np, itertools
import r663_claw as R
from r666_lin import tight_lp
from r683_pim import twosat
H = [(0, 0, 0), (0, 1, 1), (1, 0, 2), (1, 2, 3)]
B = np.array([[1, 0, -1], [1, -1, 0]]); C = np.array([[1, 1, 0, 0], [0, 0, 1, 1]])
T = np.zeros((2, 3, 4), dtype=int)
for a, b, c in H: T[a, b, c] = 1
img = np.einsum('abc,ia,jb,kc->ijk', T, np.eye(2, dtype=int), B, C)
unit = np.zeros((2, 2, 2), dtype=int); unit[0, 0, 0] = unit[1, 1, 1] = 1
print('restriction to <2> over Z (hence every field):', (img == unit).all())
print('tight:', tight_lp(H), 'PIM (2-SAT):', twosat(H, 2))
car = [[x for x in H if x[0] == p and B[p, x[1]] * C[p, x[2]] != 0] for p in range(2)]
print('carriers:', car, 'carrier choices share a b-value:', [I[0][1] == I[1][1] for I in itertools.product(*car)])
