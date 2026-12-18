"""Auditor run 269: row (2,2,3) of the case table of proofs/DIRECT_SUM_2C5.md, section 6, from the statements.
Killers K = <u_0, u_2> + <u'_0, u'_2> + graph of phi, phi one of the 168 isomorphisms between the essential spaces
<x_3, u_3, u_4> and <x'_3, u'_3, u'_4> (Proposition 4.2). First order, r = 7 (Lemma 3.2, basis-free form): for every
u != 0 in K^* (127) the space of bivectors B on K^*/<u> with P(B) in C(u) E_2 modulo (K) is computed exactly and searched
for elements of rank 6. Claim of the table: none. Controls: planted decompositions with r = 7."""
import itertools, random, sys, time
from audit_2c5_p3_lib import *
IDX6 = [(a, b) for a in range(6) for b in range(a + 1, 6)]
def pf6(code):
    B = [[0] * 6 for _ in range(6)]
    for q, (a, b) in enumerate(IDX6):
        if code >> q & 1: B[a][b] = B[b][a] = 1
    def pf(ix):
        if not ix: return 1
        a = ix[0]; s = 0
        for b in ix[1:]:
            if B[a][b]: s ^= pf([c for c in ix[1:] if c != b])
        return s
    return pf(list(range(6)))
ND = {c for c in range(1 << 15) if pf6(c)}
assert len(ND) == 13888
def first_order_r7(C, free, want=None):
    """returns list of (u, number of rank-6 B) over all u with at least one; C = the 7 forced quadrics"""
    sp = Space(free); out = []
    quad = [1 << a | 1 << b for a, b in itertools.combinations(free, 2)]
    for u in range(1, 128):
        Cu = set()
        for j in range(7):
            if u >> j & 1: Cu ^= C[j]
        ws = []; bas = [u]                                    # complement of u in F2^7
        for j in range(7):
            if rank(bas + [1 << j]) > len(bas): bas.append(1 << j); ws.append(1 << j)
        Cw = []
        for w in ws: Cw.append(C[w.bit_length() - 1])
        vecs = [sp.vec(mulp(Cw[a], Cw[b])) for a, b in IDX6] + [sp.vec(mulp({m}, Cu)) for m in quad]
        ker = kernel(vecs)
        proj = []; piv = {}
        for c in ker:
            v = c & 32767
            while v:
                h = v.bit_length() - 1
                if h in piv: v ^= piv[h]
                else: piv[h] = v; proj.append(v); break
        cnt = 0; cur = 0
        for g in range(1, 1 << len(proj)):
            cur ^= proj[(g & -g).bit_length() - 1]            # Gray code walk through the space
            cnt += cur in ND
        if cnt: out.append((u, cnt))
    return out
def gl3():
    for rows in itertools.product(range(1, 8), repeat=3):
        if rank(list(rows)) == 3: yield rows
if __name__ == "__main__":
    t0 = time.time(); random.seed(2269); n = 20
    # ---- controls
    def rq(): return {a for a in (1 << i | 1 << j for i in range(n) for j in range(i + 1, n)) if random.random() < .3}
    good = 0; others = 0
    for trial in range(12):
        q, q2, a2, a3 = rq(), rq(), rq(), rq()
        A = [q, a2, a3, q2]; Bq = [q2, set(a2), set(a3), q]      # A1 B1 + A4 B4 = 0, squares for pairs 2, 3
        l = [{1 << 0}, {1 << 2}, {1 << 4}, {1 << 6}]; m = [{1 << 1}, {1 << 3}, {1 << 5}, set()]
        T = set()
        for i in range(4): T ^= mulp(l[i], Bq[i]) ^ mulp(m[i], A[i])
        C, tau = graded(T, 7)
        res = dict(first_order_r7(C, list(range(7, 20))))
        assert 64 in res, "planted radical direction not found"   # u = dual vector of f_6 = l_4
        good += 1; others += len(res) - 1
    print("controls: planted r = 7 decompositions: the planted direction u is admissible in %d of %d; other admissible u in total: %d"
          % (good, good, others), flush=True)
    # ---- the 168 killers
    T = T_C5(0) | T_C5(10)
    x = [1 << 3, 1 << 8, 1 << 9]; y = [z << 10 for z in x]
    # sanity: <u_0, u_2> has ess 3 with c = x_3 u_3 u_4
    nk = 0; adm = 0; cases = 0
    for rows in gl3():
        g = []
        for i in range(3):
            f = x[i]
            for j in range(3):
                if rows[i] >> j & 1: f ^= y[j]
            g.append(f)
        forms = [1 << 5, 1 << 7, 1 << 15, 1 << 17] + g
        Tn, kept = adapt(T, forms, 20)
        C, tau = graded(Tn, 7)                                    # asserts that K is a killer
        res = first_order_r7(C, list(range(7, 20)))
        nk += 1; cases += 127; adm += len(res)
    print("(2,2,3): %d killers, %d pairs (K, u), admissible (u, B): %d | %.0f s" % (nk, cases, adm, time.time() - t0))
    # a gluing that is not an isomorphism onto the essential space is not a killer (Lemma 4.1)
    bad = [1 << 5, 1 << 7, 1 << 15, 1 << 17, x[0] ^ y[0], x[1] ^ y[1], x[2] ^ (1 << 11)]
    Tn, kept = adapt(T, bad, 20)
    print("control for Lemma 4.1: gluing x_3+x'_3, u_3+u'_3, u_4+x'_1 is a killer:", all(m & 127 for m in Tn))
