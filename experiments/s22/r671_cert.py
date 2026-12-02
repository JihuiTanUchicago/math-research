# Round 671: general cost-2 projection certificates for the claw lemma, over F2.
# Choose U (|U| = 2) and for each factor f a 2-dim subspace W_f, injective on the coordinates U (so the
# projection P_f onto e_K along W_f, K = [r] - U, is defined), such that
#  (i) every cell of C has its factor-f vector in W_f for some f (the cell is killed), and
#  (ii) for each l in U some W_f contains e_l (so the pivot term P1 e_l (x) P2 e_l (x) P3 e_l vanishes).
# Then (P1, P2, P3)(<r> - C) = <r-2>.  W_f ranges over spans of cell vectors of factor f and e_l (l in U).
import sys, time, itertools, numpy as np
from r670_cert import names, CELLS, certificate
from r670_claw import Qge_dense, rk1
FACT = [['a', 'd', 'z'], ['b', 'b2', 'h'], ['g', 'g2', 'e']]
def span2(vs):
    S = {tuple([0] * len(vs[0]))}
    for v in vs:
        S |= {tuple((np.array(s) + v) % 2) for s in S}
    return S
def rank2(vs):
    return int(np.log2(len(span2(vs)))) if vs else 0
def gen_cert(V, r):
    for U in itertools.combinations(range(r), 2):
        E = {l: np.eye(r, dtype=int)[l] for l in U}
        cand = []
        for f in range(3):
            pool = [V[x] for x in FACT[f]] + [E[l] for l in U]
            Ws = []
            for k in (1, 2):
                for sub in itertools.combinations(range(len(pool)), k):
                    vs = [pool[i] for i in sub]
                    if rank2(vs) != k: continue
                    vs2 = vs
                    if k == 1:
                        for l in U:
                            if rank2(vs + [E[l]]) == 2: Ws.append(span2(vs + [E[l]]))
                        continue
                    Ws.append(span2(vs2))
            # injective on U: no nonzero vector of W supported off U
            Ws = [W for W in Ws if all(all(w[l] == 0 for l in U) <= (not any(w)) for w in W)]
            cand.append(Ws)
        for W1, W2, W3 in itertools.product(*cand):
            Wf = [W1, W2, W3]
            if not all(any(tuple(V[c[f]]) in Wf[f] for f in range(3)) for c in CELLS): continue
            if all(any(tuple(E[l]) in Wf[f] for f in range(3)) for l in U): return U
    return None
if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1])); r = int(sys.argv[2]); T0 = float(sys.argv[3]); t0 = time.time()
    st = {}; bad = []
    while time.time() - t0 < T0:
        V = {}
        for x in names:
            v = np.zeros(r, dtype=int); v[rng.choice(r, rng.integers(1, 3), replace=False)] = 1; V[x] = v
        if certificate(V, r) is not None: continue
        g = gen_cert(V, r); st[g is not None] = st.get(g is not None, 0) + 1
        if g is None and len(bad) < 3: bad.append({x: [int(t) for t in V[x]] for x in names})
    print('r', r, 'general certificate found:', st); print('uncovered examples:', bad)
