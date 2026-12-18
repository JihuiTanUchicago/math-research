#!/usr/bin/env python3
"""Audit pass 2 of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_B.md (LB05, LB06, LB07).
Exterior algebra over F_2 = squarefree commutative algebra; an element is a
set of bitmask monomials.  gamma_j is computed FROM THE DEFINITION (j-th
elementary symmetric function of the monomials), never from the product
formula used in the proof.
  A. LB05 on unstructured decompositions: F_i of low rank, (G_i) a random
     vector of the full kernel of (G_i) -> sum F_i G_i, a_i, b_i random.
     t = 2, dim W = 9, j = 3 and t = 3, dim W = 12, j = 4.
  B. LB06 with t = 2 and h_gamma(Q_0) = 2, dim W = 14: j = 4 and j = 3.
  C. LB07 by plain elimination for odd n = 5 .. 23.
Run: python3 audits/scripts/audit_lb_phase_b_pass2.py     (about 2 min)
"""
import random, itertools, sys
random.seed(20261218)

def mul(A, B):
    R = set()
    for a in A:
        for b in B:
            if not a & b:
                R ^= {a | b}
    return R

def gammas(T, jmax):
    """[gamma_0, ..., gamma_jmax] of T from the definition."""
    c = [set() for _ in range(jmax + 1)]
    c[0] = {0}
    for m in T:
        for k in range(jmax, 0, -1):
            add = {m | x for x in c[k - 1] if not m & x}
            c[k] ^= add          # the masks m|x are distinct for distinct x
    return c

def rlin(N):
    return {1 << i for i in range(N) if random.random() < 0.5}

def rquad(N, k):
    F = set()
    for _ in range(k):
        F ^= mul(rlin(N), rlin(N))
    return F

def monos(N, d):
    return [sum(1 << i for i in c) for c in itertools.combinations(range(N), d)]

def kernel(cols):
    """cols: list of ints; returns kernel basis as ints over column indices."""
    piv = {}; ker = []
    for i, v in enumerate(cols):
        c = 1 << i
        while v:
            h = v.bit_length() - 1
            if h in piv:
                pv, pc = piv[h]; v ^= pv; c ^= pc
            else:
                piv[h] = (v, c); break
        if not v:
            ker.append(c)
    return ker

def rank(vs):
    piv = {}; r = 0
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; r += 1; break
    return r

def in_span(vs, x):
    piv = {}
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; break
    while x:
        h = x.bit_length() - 1
        if h in piv: x ^= piv[h]
        else: return False
    return True

def testA(N, t, trials):
    P2 = monos(N, 2); P4 = monos(N, 4); i4 = {m: i for i, m in enumerate(P4)}; i2 = {m: i for i, m in enumerate(P2)}
    n2 = len(P2)
    vec4 = lambda X: sum(1 << i4[m] for m in X)
    done = zero = ctrl = ctrl_nz = nontriv = 0; kd = []
    while done < trials:
        F = [rquad(N, random.choice([1, 2])) for _ in range(t)]
        if any(not f for f in F): continue
        cols = [vec4(mul(F[i], {e})) for i in range(t) for e in P2]
        ker = kernel(cols)
        # trivial syzygies: G_i = sum_j s_ij F_j with s symmetric
        vF = [sum(1 << i2[m] for m in f) for f in F]
        triv = []
        for i in range(t):
            for j in range(i, t):
                v = vF[j] << (i * n2)
                if j != i: v |= vF[i] << (j * n2)
                triv.append(v)
        if len(ker) <= rank(triv): continue
        kd.append((len(ker), rank(triv)))
        g = 0
        for k in ker:
            if random.random() < 0.5: g ^= k
        if not in_span(triv, g): nontriv += 1
        G = [{P2[e] for e in range(n2) if g >> (i * n2 + e) & 1} for i in range(t)]
        Q0 = set()
        for i in range(t): Q0 ^= mul(F[i], G[i])
        assert not Q0
        a = [rlin(N) for _ in range(t)]; b = [rlin(N) for _ in range(t)]
        T = set()
        for i in range(t): T ^= mul(a[i], G[i]) ^ mul(b[i], F[i])
        gm = gammas(T, t + 1)
        done += 1
        if not gm[t + 1]: zero += 1
        # control: G_1 replaced by G_1 + e with F_1 e != 0 (leaves the kernel)
        for _ in range(50):
            e = random.choice(P2)
            if mul(F[0], {e}) and a[0]: break
        else: continue
        T2 = T ^ mul(a[0], {e})
        ctrl += 1
        if gammas(T2, t + 1)[t + 1]: ctrl_nz += 1
    print(f"A. LB05, t = {t}, dim W = {N}: gamma_{t+1}(T) = 0 in {zero} of {done} kernel lifts "
          f"({nontriv} outside the trivial syzygies; kernel dim {min(k for k, _ in kd)}..{max(k for k, _ in kd)}, "
          f"trivial part {min(r for _, r in kd)}..{max(r for _, r in kd)}); control (Q_0 != 0): gamma_{t+1} != 0 in {ctrl_nz} of {ctrl}")
    return zero == done and ctrl_nz > 0 and nontriv > 0

def testB(N, trials):
    full = (1 << N) - 1
    def idx(d):
        M = monos(N, d); return M, {m: i for i, m in enumerate(M)}
    M9, I9 = idx(9); M12, I12 = idx(12)
    M5 = monos(N, 5); M4 = monos(N, 4); M1 = monos(N, 1)
    ok4 = ok3 = c4 = c3 = 0; cod4 = []; cod3 = []
    for tr in range(trials):
        F = [rquad(N, 3) for _ in range(2)]; G = [rquad(N, 3) for _ in range(2)]
        Q0 = mul(F[0], G[0]) ^ mul(F[1], G[1])
        g0 = gammas(Q0, 3)
        assert g0[2] and not g0[3]          # h_gamma(Q_0) = 2
        a = [rlin(N) for _ in range(2)]; b = [rlin(N) for _ in range(2)]
        def mkT(F, G):
            T = set()
            for i in range(2): T ^= mul(a[i], G[i]) ^ mul(b[i], F[i])
            return T
        T = mkT(F, G)
        gt = gammas(T, 4)
        Tc = mkT([rquad(N, 3) for _ in range(2)], [rquad(N, 3) for _ in range(2)])   # unrelated to Q_0
        gc = gammas(Tc, 4)
        v12 = lambda X: sum(1 << I12[m] for m in X)
        v9 = lambda X: sum(1 << I9[m] for m in X)
        id4 = [v12(mul(g0[2], {m})) for m in M4]
        id3 = [v9(mul(Q0, {m})) for m in M5] + [v9(mul(g0[2], {m})) for m in M1]
        cod4.append(len(M12) - rank(id4)); cod3.append(len(M9) - rank(id3))
        ok4 += in_span(id4, v12(gt[4])); ok3 += in_span(id3, v9(gt[3]))
        c4 += not in_span(id4, v12(gc[4])); c3 += not in_span(id3, v9(gc[3]))
    print(f"B. LB06, t = 2, h_gamma(Q_0) = 2, dim W = {N}: gamma_4(T) in (gamma_2(Q_0)) in {ok4} of {trials}, "
          f"gamma_3(T) in (Q_0, gamma_2(Q_0)) in {ok3} of {trials}")
    print(f"   codimension of the ideal in degree 12: {sorted(set(cod4))}, in degree 9: {sorted(set(cod3))}; "
          f"control (T unrelated to Q_0) outside the ideal: degree 12 in {c4} of {trials}, degree 9 in {c3} of {trials}")
    return ok4 == trials and ok3 == trials and c4 > 0 and c3 > 0

def testC():
    res = {}
    for n in range(5, 24, 2):
        quart = {}
        def vec(X):
            v = 0
            for m in X:
                if m not in quart: quart[m] = len(quart)
                v |= 1 << quart[m]
            return v
        A = []
        for s in range(n):
            A.append({(1 << i) | (1 << ((s - i) % n)) for i in range(n) if i != (s - i) % n})
        gens = []
        for s in range(n):
            gens.append(vec(gammas(A[s], 2)[2]))
            for t in range(s + 1, n):
                gens.append(vec(mul(A[s], A[t])))
        ap = set()
        for a in range(n):
            for d in range(1, n):
                pts = {(a + k * d) % n for k in range(4)}
                if len(pts) == 4: ap.add(sum(1 << i for i in pts))
        res[n] = in_span(gens, vec(ap))
    print("C. LB07, Q_AP(n) in the pair-sum-colour image:", ", ".join(f"n={n}: {'yes' if r else 'no'}" for n, r in res.items()))
    return all(res[n] == (n < 9) for n in res)

ok = testA(9, 2, 300)
ok &= testA(12, 3, 60)
ok &= testB(14, 6)
ok &= testC()
print("ALL PASS" if ok else "FAILURE")
