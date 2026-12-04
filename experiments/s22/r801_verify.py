# Round 801: independent verification of a claimed restriction over F_p: given the support H, B (3 x nb, columns b_v),
# C (3 x nc, columns c_w) and u, compute M_g = sum_cells b_v c_w^T, check offdiag(M_g) = u_g X, build A from u^perp
# so that sum_g A_kg M_g = E_kk, and check (A x B x C) T_Z = <3> entrywise.
import itertools, numpy as np
def verify(H, B, C, u, p):
    groups = sorted(set(x[0] for x in H)); bv = sorted(set(x[1] for x in H)); cv = sorted(set(x[2] for x in H))
    B = np.array(B) % p; C = np.array(C) % p
    M = {g: sum(np.outer(B[:, bv.index(v)], C[:, cv.index(w)]) for (gg, v, w) in H if gg == g) % p for g in groups}
    # find A (3 x 4) with sum_g A[k,g] M_g = E_kk by brute force over F_p^4 for each k
    A = []
    for k in range(3):
        E = np.zeros((3, 3), dtype=int); E[k, k] = 1; row = None
        for lam in itertools.product(range(p), repeat=len(groups)):
            if np.array_equal(sum(lam[i] * M[g] for i, g in enumerate(groups)) % p, E): row = lam; break
        if row is None: return False, 'no A row for E_%d%d' % (k, k)
        A.append(row)
    # check the full restriction entrywise: T'(k,i,j) = sum_cells A[k,g] B[i,v] C[j,w]
    Tp = np.zeros((3, 3, 3), dtype=int)
    for (g, v, w) in H:
        Tp += np.einsum('k,i,j->kij', np.array(A)[:, groups.index(g)], B[:, bv.index(v)], C[:, cv.index(w)])
    Tp %= p; U = np.zeros((3, 3, 3), dtype=int)
    for k in range(3): U[k, k, k] = 1
    return bool(np.array_equal(Tp, U)), A
if __name__ == '__main__':
    # positive control: the induced 3-matching support with the F_2 solution found in round 799
    H = [(0,0,0),(0,3,1),(1,1,1),(1,3,2),(2,2,2),(2,0,3),(3,1,3),(3,2,0)]
    B = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]]; C = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]]
    print('control (identity-like restriction on the induced matching):', verify(H, B, C, None, 2))
