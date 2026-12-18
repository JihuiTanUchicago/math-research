"""Auditor run 269: Lemma 3.5 of proofs/DIRECT_SUM_2C5.md (second order, r = 7) implemented from the statement, in an
arbitrary basis f of K: for a direction u and a lift B (7 x 7) of the bivector, R_p one solution of P(B) + R C(u) = 0,
D'_k = sum_j B_jk C_j + u_k R_p; pass iff there is a symmetric 7 x 7 matrix s of linear forms with, for every l,
  sum_k s_lk D'_k + sum_{k<l} tau_kl D'_k  in  (C(u), Ann_2(C(u))) * (linear forms)   modulo (K).
usage: python3 audit_2c5_p3_so340.py control | python3 audit_2c5_p3_so340.py data.txt REP audit_2c5_p3_fo340_repREP.json NPAIRS"""
import sys, json, random, itertools, time
from audit_2c5_p3_lib import *
from audit_2c5_p3_fo223 import IDX6, ND
def solve(vecs, target):
    piv = {}
    for i, v in enumerate(vecs):
        c = 1 << i
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h][0]; c ^= piv[h][1]
            else: piv[h] = (v, c); break
    v = target; c = 0
    while v:
        h = v.bit_length() - 1
        if h not in piv: return None
        v ^= piv[h][0]; c ^= piv[h][1]
    return c
def arrangements(C, free, u):
    """all rank-6 bivectors on K^*/<u> with P(B) in C(u) E_2, as 7 x 7 lifts (rows as bitmasks) with R_p"""
    sp = Space(free)
    quad = [1 << a | 1 << b for a, b in itertools.combinations(free, 2)]
    Cu = set()
    for j in range(7):
        if u >> j & 1: Cu ^= C[j]
    j0 = u.bit_length() - 1; ws = [j for j in range(7) if j != j0]
    pv = [sp.vec(mulp(C[ws[a]], C[ws[b]])) for a, b in IDX6]; qv = [sp.vec(mulp({m}, Cu)) for m in quad]
    ker = kernel(pv + qv); proj = []; piv = {}
    for c in ker:
        v = c & 32767
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; proj.append(v); break
    ann = [{quad[i] for i in range(len(quad)) if c >> i & 1} for c in kernel(qv)]
    cur = 0; out = []
    for g in range(1, 1 << len(proj)):
        cur ^= proj[(g & -g).bit_length() - 1]
        if cur in ND:
            B = [0] * 7; P = 0
            for q, (a, b) in enumerate(IDX6):
                if cur >> q & 1: B[ws[a]] |= 1 << ws[b]; B[ws[b]] |= 1 << ws[a]; P ^= pv[q]
            c = solve(qv, P); assert c is not None
            out.append((B, {quad[i] for i in range(len(quad)) if c >> i & 1}))
    return Cu, ann, out
def second_order_r7(C, tau, free, u, B, Rp, Cu, ann, W=286):
    r = 7; D = []
    for k in range(r):
        d = set()
        for j in range(r):
            if B[j] >> k & 1: d ^= C[j]
        if u >> k & 1: d ^= Rp
        D.append(d)
    sp = Space(free); blk = lambda l, x: x << (W * l)
    vD = [[sp.vec(mulp({1 << v}, D[k])) for v in free] for k in range(r)]
    cols = []
    for k in range(r):
        for l in range(k, r):
            for a in range(len(free)):
                v = blk(l, vD[k][a])
                if k != l: v ^= blk(k, vD[l][a])
                cols.append(v)
    gens = [Cu] + ann
    for gset in gens:
        for v in free:
            x = sp.vec(mulp({1 << v}, gset))
            for l in range(r): cols.append(blk(l, x))
    rhs = 0
    for l in range(r):
        e = set()
        for k in range(l): e ^= mulp(tau[(k, l)], D[k])
        rhs ^= blk(l, sp.vec(e))
    assert len(sp.idx) <= W
    return in_span(cols, rhs)
if sys.argv[1] == "control":
    random.seed(4269); n = 20; free = list(range(7, 20))
    def rl(): return {1 << i for i in range(n) if random.random() < .4}
    def rq(): return {a for a in (1 << i | 1 << j for i in range(n) for j in range(i + 1, n)) if random.random() < .3}
    J6 = [2, 1, 8, 4, 32, 16, 0]
    npos = 0; nneg = 0; nnegfail = 0; dann = []
    for trial in range(30):
        if trial % 2:
            a, b, c, d, a2, b2, c2, d2 = [rl() for _ in range(8)]
            A = [mulp(a, b), mulp(a, c), mulp(a2, b2), mulp(a2, c2)]; Bq = [mulp(c, d), mulp(b, d), mulp(c2, d2), mulp(b2, d2)]
        else:
            q, q2, a2, a3 = rq(), rq(), rq(), rq()
            A = [q, a2, a3, q2]; Bq = [q2, set(a2), set(a3), q]
        S = set()
        for i in range(4): S ^= mulp(A[i], Bq[i])
        assert not S
        l = [{1 << 0}, {1 << 2}, {1 << 4}, {1 << 6}]; m = [{1 << 1}, {1 << 3}, {1 << 5}, set()]
        T = set()
        for i in range(4): T ^= mulp(l[i], Bq[i]) ^ mulp(m[i], A[i])
        C, tau = graded(T, 7)
        Cu, ann, arr = arrangements(C, free, 64)
        mine = [x for x in arr if x[0] == J6]; assert len(mine) == 1          # the planted (u, B) is first-order admissible
        assert second_order_r7(C, tau, free, 64, J6, mine[0][1], Cu, ann)       # and passes Lemma 3.5
        npos += 1; dann.append(len(ann))
        tau2 = {(k, l): tau[(min(6 - k, 6 - l), max(6 - k, 6 - l))] for (k, l) in tau}
        nneg += 1; nnegfail += not second_order_r7(C, tau2, free, 64, J6, mine[0][1], Cu, ann)
    print("controls: planted r = 7 decompositions pass first order and Lemma 3.5: %d of %d (dim Ann_2(C(u)): %s)" % (npos, npos, sorted(set(dann))))
    print("controls: scrambled tau fails Lemma 3.5: %d of %d" % (nnegfail, nneg))
else:
    sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2]] + sys.argv[3:]
    rec = json.load(open(sys.argv[3])); NP = int(sys.argv[4]); REP = int(sys.argv[2])
    import audit_2c5_p3_killers
    K1 = audit_2c5_p3_killers.reps(sys.argv[1])[REP]; T = T_C5(0) | T_C5(10); free = list(range(7, 20)); t0 = time.time()
    random.seed(5269); sample = rec if NP >= len(rec) else random.sample(rec, NP)
    tot = 0; fail = 0; hist = {}
    for q, K2, res in sample:
        forms = list(K1) + [z << 10 for z in K2]
        Tn, kept = adapt(T, forms, 20); C, tau = graded(Tn, 7); n0 = tot
        for u, cnt in res:
            Cu, ann, arr = arrangements(C, free, u); assert len(arr) == cnt and Cu
            hist[len(ann)] = hist.get(len(ann), 0) + 1
            for B, Rp in arr:
                tot += 1; fail += not second_order_r7(C, tau, free, u, B, Rp, Cu, ann)
    print("rep", REP, K1, "| pairs:", len(sample), "| admissible (u, B) tested:", tot, "| fail Lemma 3.5:", fail,
          "| dim Ann_2(C(u)) histogram over (pair, u):", sorted(hist.items()), "| %.0f s" % (time.time() - t0))
