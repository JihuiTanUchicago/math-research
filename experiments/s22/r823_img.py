# Round 823: image version of W_1 for r = 2. Enumerate all decompositions <2> = Y_1 + Y_2 + Y_3 over F_p (p = 2, 3) with
# each Y_s of slice rank <= 1 (in any leg). W1*: for some s, Q(<2> - Y_s) = 2 (i.e. <2> - Y_s lies in the
# GL_2^3-orbit of <2>, for 2 x 2 x 2 tensors). Report decompositions where no s works.
import itertools, sys
import numpy as np
p = int(sys.argv[1])
U = np.zeros((2, 2, 2), dtype=np.int64); U[0, 0, 0] = U[1, 1, 1] = 1
vecs = [np.array(v) for v in itertools.product(range(p), repeat=2) if any(v)]
mats = [np.array(m).reshape(2, 2) for m in itertools.product(range(p), repeat=4) if any(m)]
S = set()
for a in vecs:
    for M in mats:
        for leg in range(3):
            t = np.einsum('i,jk->ijk', a, M) % p
            t = np.moveaxis(t, 0, leg)
            S.add(t.tobytes())
S = [np.frombuffer(b, dtype=np.int64).reshape(2, 2, 2) for b in S] + [np.zeros((2, 2, 2), dtype=np.int64)]
inv = [np.array(m).reshape(2, 2) for m in itertools.product(range(p), repeat=4) if round(np.linalg.det(np.array(m).reshape(2, 2))) % p]
orbit = set()
for A in inv:
    for B in inv:
        for C in inv:
            orbit.add((np.einsum('ia,jb,kc,abc->ijk', A, B, C, U) % p).tobytes())
Sset = {t.tobytes() for t in S}
bad = 0; tot = 0
for i, Y1 in enumerate(S):
    for Y2 in S[i:]:
        Y3 = (U - Y1 - Y2) % p
        if Y3.tobytes() not in Sset: continue
        tot += 1
        Ys = [Y1, Y2, Y3]
        if not any(((U - Y) % p).tobytes() in orbit for Y in Ys):
            bad += 1
            if bad <= 3: print('NO REDUNDANT TERM', [Y.tolist() for Y in Ys])
print('p', p, 'decompositions (unordered pairs Y1, Y2)', tot, 'without a redundant term', bad)
