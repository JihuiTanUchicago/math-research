# Constructive certificate check for R231: whenever the criterion says Q_R >= 2, build explicit
# (A,B,C) from the proof (f_{A,B} indefinite, C = span of a positive and a negative vector) and
# verify Delta((A x B x C)T) > 0, then reduce to <2> exactly. Whenever it says Q_R <= 1, check by
# heavy random sampling that no restriction has Delta > 0 (theory: all f_{A,B} semidefinite).
import numpy as np, itertools, runpy
lib = runpy.run_path('check_r231.py', run_name='lib') if False else None
from check_r231 import pencil_disc, minors_span, criterion  # noqa (re-runs check script once on import)
rng = np.random.default_rng(975)

def fAB(T, A, B):
    n3 = T.shape[2]; Q = np.zeros((n3,n3))
    for k in range(n3):
        for l in range(n3):
            Q[k,l] = 0.5*(np.linalg.det(A@T[:,:,k]@B.T + A@T[:,:,l]@B.T) - np.linalg.det(A@T[:,:,k]@B.T) - np.linalg.det(A@T[:,:,l]@B.T))
    # symmetric bilinear form of c -> det(A M(c) B^T)
    return Q

def certificate(T):
    n1,n2,n3 = T.shape
    cands = []
    for I in itertools.combinations(range(n1),2):
        for J in itertools.combinations(range(n2),2):
            A = np.eye(n1)[list(I)]; B = np.eye(n2)[list(J)]; cands.append((A,B))
    cands += [(rng.standard_normal((2,n1)), rng.standard_normal((2,n2))) for _ in range(50)]
    for A,B in cands:
        Q = fAB(T,A,B); w,V = np.linalg.eigh(Q)
        if w[0] < -1e-9 and w[-1] > 1e-9:
            C = np.array([V[:,0], V[:,-1]])
            S = np.einsum('ai,bj,ck,ijk->abc', A, B, C, T)
            return pencil_disc(S) / (np.linalg.norm(A)*np.linalg.norm(B))**4
    return None

fails = 0; n_true = 0; n_false = 0; worst_false = -np.inf
for k in range(400):
    n = tuple(int(x) for x in rng.integers(2,5,size=3))
    T = rng.integers(-1,2,size=n).astype(float) * (rng.random(n) < 0.3)
    if k % 3 == 0:
        r = rng.integers(1,3); T = sum(np.einsum('i,j,k->ijk', *(rng.standard_normal(m) for m in n)) for _ in range(r))
    if criterion(T):
        n_true += 1; d = certificate(T)
        if d is None or d <= 0: fails += 1; print('certificate failed', n, k, d)
    else:
        n_false += 1
        for _ in range(2000):
            A = rng.standard_normal((2,n[0])); B = rng.standard_normal((2,n[1])); C = rng.standard_normal((2,n[2]))
            S = np.einsum('ai,bj,ck,ijk->abc', A, B, C, T)
            worst_false = max(worst_false, pencil_disc(S)/(np.linalg.norm(A)*np.linalg.norm(B)*np.linalg.norm(C))**4)
print('criterion True:', n_true, 'certificate failures:', fails)
print('criterion False:', n_false, 'max normalized Delta over 2000 random restrictions each:', worst_false)
