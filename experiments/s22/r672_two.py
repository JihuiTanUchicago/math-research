# Round 672: reduction of the claw lemma to two-leaf problems.
# Kill the centre together with one leaf by projecting along their shared vector (factor f, pivot i, coordinate
# i dropped in the other factors): cost 1, leaving <r-1> - (two leaves).  Does some choice (f, i) leave
# Q >= r - 2 on the hard (certificate-free) sparse F2 cases?  Also: which two-leaf instances fail.
import sys, time, numpy as np
from r670_claw import Qge_dense, rk1
from r670_cert import names, CELLS, certificate
from r671_cert import gen_cert
SHARED = [(0, 'a'), (1, 'b'), (2, 'g')]   # factor, vector shared by the centre and leaf a / b / g

def project(T, f, v, i):
    r = T.shape[0]; keep = [l for l in range(r) if l != i]
    P = np.zeros((r - 1, r), dtype=int)       # P e_l = e_l (l != i), P e_i = -sum_{l != i} (v_l / v_i) e_l  (F2: v_i = 1)
    for t, l in enumerate(keep):
        P[t, l] = 1; P[t, i] = v[l] % 2
    D = np.zeros((r - 1, r), dtype=int)
    for t, l in enumerate(keep): D[t, l] = 1
    Ms = [D, D, D]; Ms[f] = P
    return np.einsum('ai,bj,ck,ijk->abc', Ms[0], Ms[1], Ms[2], T) % 2

if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1])); r = int(sys.argv[2]); T0 = float(sys.argv[3]); t0 = time.time()
    I = np.zeros((r, r, r), dtype=int)
    for i in range(r): I[i, i, i] = 1
    st = {}; bad = []
    while time.time() - t0 < T0:
        V = {}
        for x in names:
            v = np.zeros(r, dtype=int); v[rng.choice(r, rng.integers(1, 3), replace=False)] = 1; V[x] = v
        if certificate(V, r) is not None: continue
        T = (I + sum(rk1(*[V[x] for x in c]) for c in CELLS)) % 2
        ok = False
        for f, x in SHARED:
            for i in np.nonzero(V[x])[0]:
                if Qge_dense(project(T, f, V[x], i), r - 1, r - 2): ok = True; break
            if ok: break
        st[ok] = st.get(ok, 0) + 1
        if not ok and len(bad) < 2: bad.append({x: [int(t) for t in V[x]] for x in names})
    print('r', r, 'two-leaf reduction works:', st); print('failures:', bad)
