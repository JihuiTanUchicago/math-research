#!/usr/bin/env python3
"""Second AI audit, run 313 (pass 2, rounds 500 to 519): independent re-implementation of the
rank-5 tests FO5 / SO5 of rounds 510 to 512 (item left by pass 1). Standard library only; nothing
imported from experiments/. Helper algebra from audit_r500_r512_twoplustwo.py (auditor code).

Derivation (auditor, basis-free). A 3-pair decomposition whose six forms span dimension 5: after
the Sp(6) gauge l1 = 0 and f = (m1, l2, m2, l3, m3) is a basis of a 5-dim killer K.
  (L)  m1 A1 + l2 B2 + m2 A2 + l3 B3 + m3 A3 = T      (S)  A1 B1 + A2 B2 + A3 B3 = 0.
Let z be the reduced basis of K, f = M z, T = sum_j z_j Q_j. Then (A1, B2, A2, B3, A3) = M^{-T} Q and
  (S)  (sum_j u_j Q_j) B1 + sum_{j<k} rho_jk Q_j Q_k = 0,
u = first row of M^{-T} (nonzero), rho = N^T J N alternating of rank 4 (N = the other rows), with
radical r, u.r = 1. Every such (u, rho) occurs. The gauge m1 -> m1 + p (p in <l2, m2, l3, m3>) fixes u and
moves r through the 16 vectors with u.r = 1, so the classes are 31 x 28 per killer (hyperplane, pi).
Grading by K-degree, Q_j = C_j + sum_l z_l n_jl + ..., B1 = b0 + sum_l z_l beta_l + ...:
  (L2)  n_jl + n_lj = t_jl (j < l)
  (S0)  D0 b0 + sum_{j<k} rho_jk C_j C_k = 0,  D0 = sum_j u_j C_j                         [FO5]
  (S1)  for every l:  D0 beta_l + (sum_j u_j n_jl) b0 + sum_{j != k} rho_jk C_j n_kl = 0     [SO5]
(S1) is linear in (n, beta) for fixed b0; b0 runs over the affine solution space of (S0).

Modes:  control | gauge | run <AA|AB|BB> [seconds] [random 3-dim killers per forced-quadric-rank class]
"""
import sys, itertools, random, time
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_r500_r512_twoplustwo as P1
from audit_r500_r512_twoplustwo import poly, pmul, vec, bits, rref, kdata, subspaces, lin, A6, B6

PAIRS5 = list(itertools.combinations(range(5), 2))
CAP = 1 << 13


def par(x):
    return bin(x).count("1") & 1


def rank4_forms():
    """All alternating 5 x 5 matrices of rank 4, grouped by radical (5-bit mask)."""
    out = {}
    for w in range(1, 1024):
        rows = [0] * 5
        for i, (j, k) in enumerate(PAIRS5):
            if w >> i & 1:
                rows[j] |= 1 << k
                rows[k] |= 1 << j
        rad = [r for r in range(1, 32) if all(par(rows[j] & r) == 0 for j in range(5))]
        if len(rad) == 1:
            out.setdefault(rad[0], []).append(w)
    assert len(out) == 31 and all(len(v) == 28 for v in out.values())
    return out


RHO = rank4_forms()


def solve_affine(gens, target):
    """x with XOR_{i in x} gens[i] = target; returns (particular or None, kernel basis)."""
    bas = {}
    ker = []
    for i, v in enumerate(gens):
        tag = 1 << i
        while v:
            h = v.bit_length() - 1
            if h in bas:
                v ^= bas[h][0]
                tag ^= bas[h][1]
            else:
                bas[h] = (v, tag)
                break
        if not v:
            ker.append(tag)
    v = target
    tag = 0
    while v:
        h = v.bit_length() - 1
        if h not in bas:
            return None, ker
        v ^= bas[h][0]
        tag ^= bas[h][1]
    return tag, ker


def consistent(rows, const):
    bas = {}
    for r in rows:
        while r:
            if r == const:
                return False
            h = (r & ~const).bit_length() - 1
            if h in bas:
                r ^= bas[h]
            else:
                bas[h] = r
                break
    return True


class Killer:
    def __init__(self, T, K, nvars=12):
        kd = kdata(T, K)
        assert kd is not None, "not a killer"
        self.B, piv, self.C, self.t = kd
        assert len(self.B) == 5
        self.comp = [i for i in range(nvars) if not piv >> i & 1]
        self.nv = len(self.comp)
        self.quads = [(1 << a) | (1 << b) for a, b in itertools.combinations(self.comp, 2)]
        self.prod = {p: vec(pmul(self.C[p[0]], self.C[p[1]])) for p in PAIRS5}

    def D0(self, u):
        D = set()
        for j in bits(u):
            D ^= self.C[j]
        return D

    def fo5(self, u, w):
        """Affine space of b0 for (u, rho = w): (particular, kernel) or None."""
        if u not in self.__dict__.setdefault("_g", {}):
            D = self.D0(u)
            self._g[u] = [vec(pmul({q}, D)) for q in self.quads]
        tv = 0
        for i, p in enumerate(PAIRS5):
            if w >> i & 1:
                tv ^= self.prod[p]
        x, ker = solve_affine(self._g[u], tv)
        if x is None:
            return None
        return x, ker

    def so5(self, u, w, x0, ker):
        """True if some b0 in x0 + <ker> makes (L2), (S1) consistent; None if over the cap."""
        if (1 << len(ker)) > CAP:
            return None
        nv, comp = self.nv, self.comp
        n = lambda j, l, v: (j * 5 + l) * nv + v
        beta = lambda l, v: 25 * nv + l * nv + v
        CONST = 1 << (30 * nv)
        L2 = []
        for j, l in PAIRS5:
            tt = self.t.get((j, l), 0)
            for v, x in enumerate(comp):
                r = (1 << n(j, l, v)) | (1 << n(l, j, v))
                if tt >> x & 1:
                    r |= CONST
                L2.append(r)
        D = self.D0(u)
        ub = list(bits(u))
        base = [dict() for _ in range(5)]      # per l: monomial -> row
        for l in range(5):
            eq = base[l]
            for q in D:
                for v, x in enumerate(comp):
                    if not q >> x & 1:
                        M = q | (1 << x)
                        eq[M] = eq.get(M, 0) ^ (1 << beta(l, v))
            for i, (j, k) in enumerate(PAIRS5):
                if not w >> i & 1:
                    continue
                for (jj, kk) in ((j, k), (k, j)):
                    for q in self.C[jj]:
                        for v, x in enumerate(comp):
                            if not q >> x & 1:
                                M = q | (1 << x)
                                eq[M] = eq.get(M, 0) ^ (1 << n(kk, l, v))
        # contribution of one quad q of b0 to equation l: monomial q x_v gets sum_j u_j n(j, l, v)
        def contrib(qs):
            out = [dict() for _ in range(5)]
            for l in range(5):
                for qi in bits(qs):
                    q = self.quads[qi]
                    for v, x in enumerate(comp):
                        if not q >> x & 1:
                            M = q | (1 << x)
                            r = 0
                            for j in ub:
                                r ^= 1 << n(j, l, v)
                            out[l][M] = out[l].get(M, 0) ^ r
            return out
        def addto(cur, c):
            for l in range(5):
                for M, r in c[l].items():
                    cur[l][M] = cur[l].get(M, 0) ^ r
        cur = [dict(e) for e in base]
        addto(cur, contrib(x0))
        kc = [contrib(k) for k in ker]
        g = 0
        while True:
            rows = L2 + [r for e in cur for r in e.values() if r]
            if consistent(rows, CONST):
                return True
            g += 1
            if g >> len(ker):
                return False
            addto(cur, kc[(g & -g).bit_length() - 1])

    def classes(self, all_radicals=False):
        """Yield (u, rho) representatives: per u one radical r with u.r = 1 (or all 16)."""
        for u in range(1, 32):
            rs = [r for r in range(1, 32) if par(u & r)]
            for r in (rs if all_radicals else rs[:1]):
                for w in RHO[r]:
                    yield u, r, w

    def analyse(self, all_radicals=False):
        """Returns counts: (classes, FO5-excluded, SO5-excluded, survivors, over cap)."""
        res = [0, 0, 0, 0, 0]
        detail = {}
        for u, r, w in self.classes(all_radicals):
            res[0] += 1
            f = self.fo5(u, w)
            if f is None:
                res[1] += 1
                out = "FO"
            else:
                s = self.so5(u, w, f[0], f[1])
                if s is None:
                    res[4] += 1
                    out = "CAP"
                elif s:
                    res[3] += 1
                    out = "PASS"
                else:
                    res[2] += 1
                    out = "SO"
            detail[(u, r, w)] = out
        return res, detail


# ------------------------------------------------------------------ controls
def mode_control():
    rnd = random.Random(3)
    QUAD12 = P1.QUAD12
    ok = 0
    trials = 8
    for trial in range(trials):
        while True:
            forms = [rnd.randrange(1, 1 << 12) for _ in range(5)]   # m1, l2, m2, l3, m3
            if len(rref(forms)) == 5:
                break
        p, q, r, s = [lin(rnd.randrange(1, 1 << 12)) for _ in range(4)]
        if trial % 2 == 0:
            # A1 B1 + A2 B2 + A3 B3 = pq.rs + pr.qs + 0.B3 = 0
            A = [pmul(p, q), pmul(p, r), set()]
            Bq = [pmul(r, s), pmul(q, s), {m for m in QUAD12 if rnd.random() < 0.15}]
        else:
            # A1 = 0 with random B1; pairs 2, 3: pq.rs + pr.qs
            A = [set(), pmul(p, q), pmul(p, r)]
            Bq = [{m for m in QUAD12 if rnd.random() < 0.15}, pmul(r, s), pmul(q, s)]
        S = set()
        for i in range(3):
            S ^= pmul(A[i], Bq[i])
        assert not S
        m1, l2, m2, l3, m3 = forms
        T = pmul(lin(m1), A[0]) ^ pmul(lin(l2), Bq[1]) ^ pmul(lin(m2), A[1]) ^ pmul(lin(l3), Bq[2]) ^ pmul(lin(m3), A[2])
        K = Killer(T, forms)
        # planted (u, rho) in the reduced basis: X = coordinates of f in B; Y = X^{-T}
        X = []
        for f in forms:
            c = 0
            for i, b in enumerate(K.B):
                if f & (b & -b):
                    c |= 1 << i
            X.append(c)
        # solve Y: rows y_i with y_i . X_j = delta_ij  (Y = X^{-T})
        Y = []
        for i in range(5):
            y = next(y for y in range(1, 32) if all(par(y & X[j]) == (1 if i == j else 0) for j in range(5)))
            Y.append(y)
        u = Y[0]
        w = 0
        for i, (j, k) in enumerate(PAIRS5):
            v = 0
            for a, b in ((1, 2), (3, 4)):
                v ^= ((Y[a] >> j) & (Y[b] >> k) & 1) ^ ((Y[a] >> k) & (Y[b] >> j) & 1)
            if v:
                w |= 1 << i
        f = K.fo5(u, w)
        assert f is not None, "planted (u, rho) fails FO5"
        s = K.so5(u, w, f[0], f[1])
        assert s is not False, "planted (u, rho) fails SO5"
        ok += 1 if s else 0
        print("  trial %d: planted class passes FO5; b0 space 2^%d; SO5: %s" % (trial, len(f[1]), s), flush=True)
    print("planted rank-5 decompositions passing FO5 and SO5: %d of %d" % (ok, trials))
    # negative control by hand: T = x5 x6 x7 (z0..z4 = x0..x4 kill nothing: not a killer) is skipped;
    # T = x0 x5 x6 + x1 x7 x8 on K = <x0..x4>: C0 = x5x6, C1 = x7x8, others 0. (S0): D0 b0 = rho_01 x5x6x7x8.
    T = poly([(0, 5, 6), (1, 7, 8)])
    K = Killer(T, [1, 2, 4, 8, 16])
    res, det = K.analyse()
    hand = 0
    for (u, r, w), out in det.items():
        rho01 = w & 1
        # D0 = u0 x5x6 + u1 x7x8; rho_01 x5x6x7x8 is a multiple of D0 iff rho01 = 0 or (u0, u1) != (0, 0)
        solvable = (rho01 == 0) or (u & 3) != 0
        hand += (out == "FO") != (not solvable)
    print("negative control x0x5x6 + x1x7x8: classes %d, FO5-excluded %d, disagreement with the hand criterion: %d" % (res[0], res[1], hand))
    assert hand == 0


# ------------------------------------------------------------------ killer lists
def killers_dim(T6, d):
    return [list(K) for K in subspaces(6, d) if kdata(T6, list(K)) is not None]


def fq_rank(T6, K):
    B, piv, C, t = kdata(T6, K)
    return len(rref([vec(c) for c in C if c]))


def rank5_killers(n1, n2, rnd, per_class=1):
    T1, T2 = (poly(A6) if n1 == "A" else poly(B6)), (poly(A6) if n2 == "A" else poly(B6))
    T = T1 ^ {m << 6 for m in T2}
    k2 = {"A": killers_dim(poly(A6), 2), "B": killers_dim(poly(B6), 2)}
    out = []
    K1 = k2[n1][0]
    K2 = [k << 6 for k in k2[n2][0]]
    seen = set()
    for w in range(1, 1 << 12):
        K = tuple(rref(K1 + K2 + [w]))
        if len(K) == 5 and K not in seen:
            seen.add(K)
            out.append(("base22", list(K)))
    assert len(seen) == 255
    # split (2,3) and (3,2): random representatives of each forced-quadric-rank class of 3-dim killers
    for side, nm, Tm in ((2, n2, T2), (1, n1, T1)):
        cls = {}
        for K in subspaces(6, 3):
            if kdata(Tm, list(K)) is not None:
                cls.setdefault(fq_rank(Tm, list(K)), []).append(list(K))
        for rk in sorted(cls):
            for K3 in rnd.sample(cls[rk], per_class):
                if side == 2:
                    K = k2[n1][0] + [k << 6 for k in K3]
                    out.append(("split(2,3) fq-rank %d (class of %d)" % (rk, len(cls[rk])), K))
                else:
                    K = K3 + [k << 6 for k in k2[n2][0]]
                    out.append(("split(3,2) fq-rank %d (class of %d)" % (rk, len(cls[rk])), K))
    if n1 == n2 == "B":
        E1, _, P1k = P1.side(B6, (1,), 0)
        E2, _, P2k = P1.side(B6, (1,), 6)
        for th in P1.gl3():
            K = P1k + P2k
            for i in range(3):
                f = E1[i]
                for k in bits(th[i]):
                    f ^= E2[k]
                K.append(f)
            assert len(rref(K)) == 5
            out.append(("graph(1,1,3)", K))
    return T, out


def mode_gauge():
    """The outcome must not depend on the radical r (gauge m1 -> m1 + p)."""
    rnd = random.Random(2)
    T, Ks = rank5_killers("A", "A", rnd)
    bad = 0
    tot = 0
    pick = [x for x in Ks if x[0].startswith("split")][:2] + rnd.sample(Ks, 2)
    for name, K in pick:
        kk = Killer(T, K)
        res, det = kk.analyse(all_radicals=True)
        # group by u and by the form induced on ker-of-u ... compare only exclusion counts per u
        per = {}
        for (u, r, w), out in det.items():
            per.setdefault((u, r), []).append(out != "PASS" and out != "CAP")
        for u in range(1, 32):
            counts = {sum(v) for (uu, r), v in per.items() if uu == u}
            tot += 1
            if len(counts) != 1:
                bad += 1
        print("  %s: classes %d, FO5 %d, SO5 %d, pass %d, cap %d" % ((name,) + tuple(res)), flush=True)
    print("gauge check: hyperplanes whose number of excluded forms depends on the radical: %d of %d" % (bad, tot))


def mode_run(pair, budget, per_class=1):
    rnd = random.Random(1)
    T, Ks = rank5_killers(pair[0], pair[1], rnd, per_class)
    t0 = time.time()
    tot = [0, 0, 0, 0, 0]
    done = 0
    hyp_fo = 0
    bytype = {}
    order = list(range(len(Ks)))
    # put the non-base killers first so that every type is reached within the budget
    order.sort(key=lambda i: Ks[i][0] == "base22")
    for i in order:
        if time.time() - t0 > budget:
            break
        name, K = Ks[i]
        res, det = Killer(T, K).analyse()
        for a in range(5):
            tot[a] += res[a]
        done += 1
        hyp_fo += 31 - len({u for (u, r, w), o in det.items() if o != "FO"})
        key = name.split(" (")[0]
        b = bytype.setdefault(key, [0, 0, 0, 0, 0, 0])
        b[0] += 1
        for a in range(5):
            b[a + 1] += res[a]
        if res[3] or res[4]:
            print("  NOT EXCLUDED:", name, K, res, flush=True)
    print("%s+%s rank 5: killers processed %d of %d; classes (hyperplane, pi) %d; FO5-excluded %d; SO5-excluded %d; "
          "SURVIVORS %d; over cap %d; hyperplanes with every pi FO5-excluded %d; %.0f s"
          % (pair[0], pair[1], done, len(Ks), tot[0], tot[1], tot[2], tot[3], tot[4], hyp_fo, time.time() - t0))
    for k in sorted(bytype):
        print("   %-28s killers %d: classes %d, FO5 %d, SO5 %d, survivors %d, cap %d" % ((k,) + tuple(bytype[k])))


if __name__ == "__main__":
    m = sys.argv[1]
    if m == "control":
        mode_control()
    elif m == "gauge":
        mode_gauge()
    else:
        mode_run(sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 600,
                 int(sys.argv[4]) if len(sys.argv) > 4 else 1)
