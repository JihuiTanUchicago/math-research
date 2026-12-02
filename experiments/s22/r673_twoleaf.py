# Round 673: two-leaf lemma over F2. For rank-one R1, R2 in (F2^m)^{(x)3}:
# cheap(R1,R2): some f != f' with supp(R1_f) & supp(R2_f') nonempty, or R1_f = R2_f for some f (slice rank 1),
#               or R1 = R2 (cancel) ... ; test whether Q(<m> - R1 - R2) >= m - 1  <=>  cheap.
import sys, itertools, random, numpy as np
from r670_claw import Qge_dense, rk1
def vecs(m): return [np.array(v) for v in itertools.product([0, 1], repeat=m) if any(v)]
def cheap(R1, R2):
    s1 = [set(np.nonzero(v)[0]) for v in R1]; s2 = [set(np.nonzero(v)[0]) for v in R2]
    if any(s1[f] & s2[g] for f in range(3) for g in range(3) if f != g): return 'cross'
    if any((R1[f] == R2[f]).all() for f in range(3)): return 'parallel'
    for R in (R1, R2):   # absorbable: two factor vectors equal one unit e_j, third vector w with w_j = 0 (F2: 1 + w_j != 0)
        for f in range(3):
            o = [g for g in range(3) if g != f]
            u, v = R[o[0]], R[o[1]]
            if u.sum() == 1 and (u == v).all() and R[f][int(np.nonzero(u)[0][0])] == 0: return 'absorb'
    return None
def run(m, pairs):
    I = np.zeros((m, m, m), dtype=int)
    for i in range(m): I[i, i, i] = 1
    st = {}; ex = []
    for R1, R2 in pairs:
        T = (I + rk1(*R1) + rk1(*R2)) % 2
        q = Qge_dense(T, m, m - 1); c = cheap(R1, R2)
        key = (c is not None, q); st[key] = st.get(key, 0) + 1
        if c is None and q and len(ex) < 4: ex.append(([list(v) for v in R1], [list(v) for v in R2]))
    return st, ex
if __name__ == '__main__':
    m = int(sys.argv[1])
    V = vecs(m); R = [(u, v, w) for u in V for v in V for w in V]
    if m == 3:
        pairs = [(R[i], R[j]) for i in range(len(R)) for j in range(i, len(R))]
        # restrict to non-cheap pairs plus a sample of cheap ones (cheap ones are proved)
        pairs = [p for p in pairs if cheap(*p) is None] + random.Random(0).sample(pairs, 3000)
    else:
        rng = random.Random(m); pairs = []
        while len(pairs) < int(sys.argv[2]):
            p = (rng.choice(R), rng.choice(R))
            if cheap(*p) is None or rng.random() < 0.05: pairs.append(p)
    st, ex = run(m, pairs)
    print('m', m, '(cheap, Q>=m-1):', st); print('non-cheap but Q>=m-1 examples:', ex)
