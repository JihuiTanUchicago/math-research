#!/usr/bin/env python3
"""Audit run 355, pass 2 of rounds 1265 to 1274 (row 26c-5zm).
Pointwise tests on 7 vertices (21 pairs), minimal repairs from the definition g(W + E(U)):
  A. Lemma KER1 (R330): D = D_L OR (x_e AND D'_e), D^e = D_L OR D'_e.  For sampled (W, K):
     (structure) on {e not in W, D(W) = 0}: union of minimal repairs of D inside K is contained in
       (union for D_L) + ends(e) + (union for D^e if D^e(W) = 0);
     (events) B'_v(D) subset of B'_v(D^e) + B'_f(D_L) + B'_f(D^e), f = floor(v/2) - 2 (v = 6, 7), and also with
       the sharper f' = ceil((v - 2)/2) (the remark of run 82);
  B. Lemma TRUNC (R334), containment: B'_v(D) subset of B'_v(D_short) + LONG, and off LONG the minimal repairs
     inside K coincide;
  C. Lemma KFD' (R326), event form: on B'(123)_v some family of active candidates, minimal for 'union >= v',
     exists, has at most v members, and S_T inside W', D_omega(W') = 0.
Standard library only.  Usage: python3 -u audit_routeB_r1265_1274_pass2.py [seed]
"""
import itertools, random, sys
n = 7
V = range(n)
pairs = list(itertools.combinations(V, 2)); NP = len(pairs)
EU = [0] * (1 << n)
for U in range(1 << n):
    m = 0
    for i, (u, v) in enumerate(pairs):
        if U >> u & 1 and U >> v & 1: m |= 1 << i
    EU[U] = m
pcv = [bin(x).count('1') for x in range(1 << n)]
def pc(x): return bin(x).count('1')
def vset(mask):
    U = 0
    for i in range(NP):
        if mask >> i & 1: U |= (1 << pairs[i][0]) | (1 << pairs[i][1])
    return U
def ev(D, X): return any(t & ~X == 0 for t in D)
def minimal_repairs(D, W):
    """minimal U with D(W + E(U)) = 1, given D(W) = 0; from the definition"""
    f = [ev(D, W | EU[U]) for U in range(1 << n)]
    return [U for U in range(1 << n) if f[U] and not any(f[U & ~(1 << x)] for x in V if U >> x & 1)]
def union_in(mins, K):
    un = 0; cnt = 0
    for U in mins:
        if U & ~K == 0: un |= U; cnt += 1
    return un, cnt
def rand_term(rng, kmin, kmax, avoid=0):
    idx = [i for i in range(NP) if not avoid >> i & 1]
    m = 0
    for i in rng.sample(idx, rng.randint(kmin, kmax)): m |= 1 << i
    return m
def rand_W(rng):
    d = rng.choice([0.05, 0.15, 0.3, 0.5])
    return sum(1 << i for i in range(NP) if rng.random() < d)
def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 355
    rng = random.Random(seed)
    # ---------------- A. KER1
    nstruct = nev = hits = {6: 0, 7: 0}; nstruct = 0; nev = 0; hits = {6: 0, 7: 0}; sharp_fail = 0; both = 0
    for trial in range(60):
        ei = rng.randrange(NP); e = 1 << ei; ends = (1 << pairs[ei][0]) | (1 << pairs[ei][1])
        DL = [rand_term(rng, 1, 3, avoid=e) for _ in range(rng.randint(0, 4))]
        Dp = [rand_term(rng, 1, 3, avoid=e) for _ in range(rng.randint(1, 5))]
        D = DL + [e | t for t in Dp]; De = DL + Dp
        for _ in range(25):
            W = rand_W(rng)
            if rng.random() < 0.7: W &= ~e
            if ev(D, W): continue
            mD = minimal_repairs(D, W)
            mL = minimal_repairs(DL, W) if not ev(DL, W) else None
            mE = minimal_repairs(De, W) if not ev(De, W) else None
            for K in range(1 << n):
                uD, _ = union_in(mD, K)
                uL = union_in(mL, K)[0] if mL is not None else 0
                uE = union_in(mE, K)[0] if mE is not None else 0
                if not W & e:
                    assert mL is not None          # D(W) = D_L(W) = 0
                    assert uD & ~(uL | ends | uE) == 0, (D, W, K); nstruct += 1
                else:
                    assert mE is not None and uD == uE
                for v in (6, 7):
                    if pcv[uD] >= v:
                        hits[v] += 1
                        f = v // 2 - 2
                        okE = mE is not None and pcv[uE] >= v
                        ok = okE or (mL is not None and pcv[uL] >= f) or (mE is not None and pcv[uE] >= f)
                        assert ok, (D, W, K, v); nev += 1
                        f2 = -(-(v - 2) // 2)
                        ok2 = okE or (mL is not None and pcv[uL] >= f2) or (mE is not None and pcv[uE] >= f2)
                        if not ok2: sharp_fail += 1
    print("A. KER1: structure checked on %d (W, K) with e absent, 0 violations; event inclusion on %d cases with B'_v(D) "
          "(v = 6: %d, v = 7: %d), 0 violations; sharper threshold ceil((v-2)/2): %d violations" % (nstruct, nev, hits[6], hits[7], sharp_fail))
    # ---------------- B. TRUNC containment
    nB = 0; nlong = 0; ncoinc = 0
    for trial in range(60):
        l = rng.choice([2, 3])
        D = [rand_term(rng, 1, 6) for _ in range(rng.randint(2, 7))]
        Ds = [t for t in D if pc(t) <= l]; Dl = [t for t in D if pc(t) > l]
        for _ in range(20):
            W = rand_W(rng)
            if ev(D, W): continue
            mD = minimal_repairs(D, W); mS = minimal_repairs(Ds, W)
            for K in range(1 << n):
                LONG = ev(Dl, W | EU[K])
                insD = sorted(U for U in mD if U & ~K == 0); insS = sorted(U for U in mS if U & ~K == 0)
                if LONG: nlong += 1
                else:
                    assert insD == insS, (D, W, K); ncoinc += 1
                for v in range(1, 8):
                    if pcv[union_in(mD, K)[0]] >= v:
                        assert LONG or pcv[union_in(mS, K)[0]] >= v; nB += 1
    print("B. TRUNC: minimal repairs inside K coincide off LONG on %d (W, K) (LONG on %d); containment on %d (W, K, v), 0 violations" % (ncoinc, nlong, nB))
    # ---------------- C. KFD' event form (Section 123 event)
    nC = 0; maxmem = 0
    for trial in range(40):
        D = [rand_term(rng, 1, 4) for _ in range(rng.randint(2, 6))]
        for _ in range(15):
            W = rand_W(rng)
            if ev(D, W): continue
            for K in rng.sample(range(1 << n), 40):
                EK = EU[K]; omega = W & EK; Wp = W & ~EK
                act = [t for t in D if (t & EK) & ~omega and (t & ~EK) & ~Wp == 0]
                # active iff F_t(W) nonempty and inside E(K)
                assert sorted(act) == sorted(t for t in D if (t & ~W) and (t & ~W) & ~EK == 0)
                un = 0
                for t in act: un |= vset((t & EK) & ~omega)
                Domega = [t & ~EK for t in D if (t & EK) & ~omega == 0]
                assert not ev(Domega, Wp)                   # D(W) = 0 iff D_omega(W') = 0
                for v in range(2, pcv[un] + 1):
                    # greedy minimal family: remove members while the union stays >= v
                    T = list(act)
                    changed = True
                    while changed:
                        changed = False
                        for t in list(T):
                            R = [x for x in T if x is not t]
                            u2 = 0
                            for x in R: u2 |= vset((x & EK) & ~omega)
                            if pcv[u2] >= v: T = R; changed = True; break
                    assert len(T) <= v
                    S = 0
                    for t in T: S |= t & ~EK
                    assert S & ~Wp == 0
                    maxmem = max(maxmem, len(T)); nC += 1
    print("C. KFD' event form: %d (D, W, K, v) cases, a minimal family with at most v members exists, S_T inside W', D_omega(W') = 0; largest family %d" % (nC, maxmem))
main()
