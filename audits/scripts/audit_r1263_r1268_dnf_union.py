#!/usr/bin/env python3
"""Auditor script (run 82): MILESTONE_B_FILTERS Sections 123 to 128 (rounds 1263 to 1268; R323 to R329, F182).
Standard library only.  Modes: defs, kfd, lin, tail (default), ker1 (Section 130, added in the second part of run 82).  Exact arithmetic (Fractions) on 5 vertices.
  defs: B' of Section 121 (minimal repairs) versus B' of Section 123 (all sets V(F_t(W)) inside K); kernel example.
  kfd : Lemma KFD (Harris product) and Lemma KFD' (forced families) on random DNFs, conditionally on every (K, omega).
  lin : Lemma LIN on random linear DNFs (exact factorisation and the displayed bound).
  tail: the binomial tail Pr[|K| >= sqrt(mu/2)] at mu = 8 kappa^2 (second regime of LINB) against n^(-4)."""
import sys, math, random, itertools
from fractions import Fraction as Fr
from math import comb, exp, log, lgamma, ceil, sqrt

n = 5
P = [(u, v) for u in range(n) for v in range(u + 1, n)]
PI = {e: i for i, e in enumerate(P)}
def EK(K): return sum(1 << PI[e] for e in P if K >> e[0] & 1 and K >> e[1] & 1)
def Vmask(pm):
    v = 0
    for i, e in enumerate(P):
        if pm >> i & 1: v |= 1 << e[0] | 1 << e[1]
    return v
pc = lambda x: bin(x).count("1")
def minimal(sets):
    sets = set(sets)
    return [s for s in sets if not any(t != s and t & s == t for t in sets)]
def wW(W, pp): return pp ** pc(W) * (1 - pp) ** (len(P) - pc(W))
def wK(K, a): return a ** pc(K) * (1 - a) ** (n - pc(K))

def events(D, W, K):
    """returns (fail, union over all V(F_t) inside K, union over minimal repairs inside K)"""
    if any(t & W == t for t in D): return False, 0, 0
    ek = EK(K)
    reps = [Vmask(t & ~W) for t in D if (t & ~W) & ~ek == 0]
    u_all = 0
    for r in reps: u_all |= r
    # minimal repairs of W (all of them), then those inside K
    allr = minimal([Vmask(t & ~W) for t in D])
    u_min = 0
    for r in allr:
        if r & K == r: u_min |= r
    return True, u_all, u_min

def random_dnf(rng, linear=False, maxterms=6):
    D = []; used = 0
    for _ in range(rng.randint(1, maxterms)):
        vs = rng.sample(range(n), rng.randint(2, 4))
        cand = [PI[tuple(sorted(e))] for e in itertools.combinations(vs, 2)]
        t = 0
        for i in rng.sample(cand, rng.randint(1, len(cand))): t |= 1 << i
        if linear and t & used: continue
        used |= t; D.append(t)
    return list(set(D))

def defs():
    print("== definitions of B' (Sections 121 and 123) ==")
    rng = random.Random(5); a, pp = Fr(1, 4), Fr(1, 2); bad = 0; strict = 0
    for trial in range(60):
        D = random_dnf(rng)
        for v0 in (2, 3, 4):
            p121 = p123 = Fr(0)
            for K in range(1 << n):
                for W in range(1 << len(P)):
                    f, ua, um = events(D, W, K)
                    if not f: continue
                    if um & ~ua: bad += 1
                    w = wK(K, a) * wW(W, pp)
                    if pc(um) >= v0: p121 += w
                    if pc(ua) >= v0: p123 += w
            if p121 > p123: bad += 1
            if p121 < p123: strict += 1
    print(f"60 random DNFs x v0 in (2,3,4): B'(121) inside B'(123) violated {bad} times; strictly smaller in {strict} cases")
    # kernel example: D = x_e0 AND (OR of all other pairs), e0 = {0,1}
    e0 = 1 << PI[(0, 1)]
    D = [e0 | 1 << i for i in range(len(P)) if 1 << i != e0]
    for v0 in (3, 4):
        p121 = p123 = Fr(0); a, pp = Fr(1, 10), Fr(1, 2)
        for K in range(1 << n):
            for W in range(1 << len(P)):
                f, ua, um = events(D, W, K)
                if not f: continue
                w = wK(K, a) * wW(W, pp)
                if pc(um) >= v0: p121 += w
                if pc(ua) >= v0: p123 += w
        print(f"kernel example D = x_e0 AND OR(other pairs), n = 5, a = 1/10, p' = 1/2, v0 = {v0}: Pr[B'(121)] = {float(p121):.3e}, Pr[B'(123)] = {float(p123):.3e}")
    # asymptotic form for the kernel example: Pr[B'(123)] >= a^2 (1 - p') Pr[>= v0 - 2 further K-vertices meet a pair missing in W]
    for nn in (10 ** 4, 10 ** 6):
        kap = log(nn); aa = kap / nn
        print(f"  n = {nn:.0e}, kappa = ln n: a^2 (1 - p') = {aa * aa * 0.5:.3e}  against n^(-4) = {nn ** -4.0:.1e}")

def cond_tables(D, a, pp):
    """for each (K, omega): total weight of W', P(fail), P(union>=v0 by actives) etc. are computed by the caller"""
    for K in range(1 << n):
        ek = EK(K); out = [i for i in range(len(P)) if not ek >> i & 1]
        ins = [i for i in range(len(P)) if ek >> i & 1]
        for om_bits in range(1 << len(ins)):
            om = sum(1 << ins[j] for j in range(len(ins)) if om_bits >> j & 1)
            yield K, ek, om, out

def kfd():
    print("== Lemma KFD (Section 123) and Lemma KFD' (Section 125) ==")
    rng = random.Random(11); pp = Fr(1, 2); viol = violp = 0; tests = 0; maxloss = 0.0
    for trial in range(40):
        D = random_dnf(rng, maxterms=5)
        for v0 in (2, 3):
            for K, ek, om, out in cond_tables(D, None, pp):
                if pc(K) < v0: continue
                Dom = [t & ~ek for t in D if (t & ek) & ~om == 0]
                cand = [(t & ~ek, Vmask((t & ek) & ~om)) for t in D if (t & ek) & ~om]
                if not cand: continue
                pf = pu = pb = Fr(0); fam_sum = Fr(0)
                # minimal families with union >= v0
                fams = []
                for r in range(1, v0 + 1):
                    for T in itertools.combinations(range(len(cand)), r):
                        u = 0
                        for i in T: u |= cand[i][1]
                        if pc(u) < v0: continue
                        ok = True
                        for j in T:
                            u2 = 0
                            for i in T:
                                if i != j: u2 |= cand[i][1]
                            if pc(u2) >= v0: ok = False
                        if ok:
                            S = 0
                            for i in T: S |= cand[i][0]
                            fams.append(S)
                for bits in range(1 << len(out)):
                    Wp = sum(1 << out[j] for j in range(len(out)) if bits >> j & 1)
                    w = pp ** pc(Wp) * (1 - pp) ** (len(out) - pc(Wp))
                    fail = not any(t & Wp == t for t in Dom)
                    u = 0
                    for to, vm in cand:
                        if to & Wp == to: u |= vm
                    un = pc(u) >= v0
                    if fail: pf += w
                    if un: pu += w
                    if fail and un: pb += w
                    if fail:
                        for S in fams:
                            if S & Wp == S: fam_sum += w
                tests += 1
                if pb > pf * pu: viol += 1
                if pb > fam_sum: violp += 1
                if pb > 0: maxloss = max(maxloss, float(pf * pu / pb))
    print(f"{tests} conditional tests (K, omega): KFD violated {viol}; KFD' (union bound over minimal families) violated {violp}; largest Harris loss factor {maxloss:.2f}")

def lin():
    print("== Lemma LIN (Section 126) ==")
    rng = random.Random(3); viol = violx = 0; tests = 0; maxr = 0.0
    for trial in range(120):
        D = random_dnf(rng, linear=True)
        if not D: continue
        s = max(pc(Vmask(t)) for t in D)
        a = Fr(rng.choice([1, 1, 2]), rng.choice([3, 5, 7])); pp = rng.choice([Fr(1, 2), Fr(1, 3), Fr(1, 4), Fr(3, 4), Fr(2, 3)])
        mu = sum(float(pp) ** pc(t) for t in D)
        for v0 in (2, 3, 4):
            r = ceil(v0 / s); lhs = Fr(0); rhs = 0.0
            for K in range(1 << n):
                ek = EK(K)
                # exact conditional factorisation, summed over omega
                for Kk, ek2, om, out in ((K, ek, om, None) for om in [x for x in range(1 << len(P)) if x & ~ek == 0]):
                    Dom = [t & ~ek for t in D if (t & ek) & ~om == 0]
                    cand = [(t & ~ek, Vmask((t & ek) & ~om)) for t in D if (t & ek) & ~om]
                    pfail = Fr(1)
                    for t in Dom: pfail *= 1 - pp ** pc(t)
                    # exact P(union of actives >= v0) for independent actives
                    pun = Fr(0)
                    for bits in range(1 << len(cand)):
                        u = 0; w = Fr(1)
                        for i, (to, vm) in enumerate(cand):
                            q = pp ** pc(to)
                            if bits >> i & 1: u |= vm; w *= q
                            else: w *= 1 - q
                        if pc(u) >= v0: pun += w
                    wom = pp ** pc(om) * (1 - pp) ** (pc(ek) - pc(om))
                    lhs += wK(K, a) * wom * pfail * pun
                touching = [t for t in D if t & ek]
                mut = sum(float(pp) ** pc(t) for t in touching)
                mt = sum(float(pp) ** pc(t & ~ek) for t in touching)
                rhs += float(wK(K, a)) * exp(-(mu - mut)) * mt ** r / math.factorial(r)
            # direct probability of B' (Section 123 definition)
            direct = Fr(0)
            for K in range(1 << n):
                for W in range(1 << len(P)):
                    f, ua, um = events(D, W, K)
                    if f and pc(ua) >= v0: direct += wK(K, a) * wW(W, pp)
            tests += 1
            if direct != lhs: violx += 1
            if float(direct) > rhs * (1 + 1e-12): viol += 1
            if rhs > 0: maxr = max(maxr, float(direct) / rhs)
    print(f"{tests} tests (random linear DNFs, 5 vertices): exact factorisation fails {violx} times; displayed bound violated {viol} times; max Pr[B'] / bound = {maxr:.4f}")

def logbintail(nn, a, x):
    """log Pr[Bin(nn, a) >= x], exact summation in logs (terms until negligible)"""
    x = int(ceil(x)); best = None; acc = 0.0
    for k in range(x, min(nn, x + 4000) + 1):
        lt = lgamma(nn + 1) - lgamma(k + 1) - lgamma(nn - k + 1) + k * log(a) + (nn - k) * math.log1p(-a)
        if best is None: best = lt; acc = 1.0
        else: acc += exp(lt - best)
    return best + log(acc)

def tail():
    print("== second regime of LINB at mu = 8 kappa^2: Pr[|K| >= sqrt(mu/2)] = Pr[|K| >= 2 kappa] ==")
    for nn in (10 ** 6, 10 ** 9, 10 ** 12):
        for C in (1, 3, 10, 12):
            kap = C * log(nn); a = kap / nn
            lt = logbintail(nn, a, 2 * kap)
            print(f"n = {nn:.0e}, kappa = {C} ln n = {kap:7.1f}: ln Pr[|K| >= 2 kappa] = {lt:9.1f} = {lt / log(nn):6.2f} ln n   (needed: < -4 ln n; Chernoff rate (2 ln 2 - 1) kappa = {0.3863 * kap:.1f})")
    print("repaired split at mu* = n^(1/2), v0 = 8, s = 4: first regime a (a C_s mu*)^(v0-1); second regime: tail Pr[|K| >= sqrt(mu*/2)] and mu*^r e^(-mu*/2)")
    for nn in (10 ** 6, 10 ** 9, 10 ** 12, 10 ** 24):
        kap = 3 * log(nn); a = kap / nn; s = 4; Cs = comb(s, 2); mus = nn ** 0.5
        first = log(a) + 7 * log(a * Cs * mus)
        x = sqrt(mus / 2)
        second = logbintail(nn, a, x)
        print(f"n = {nn:.0e}, kappa = 3 ln n = {kap:.1f}: ln(first) = {first / log(nn):6.2f} ln n; sqrt(mu*/2) = {x:.1f}; ln(tail) = {second / log(nn):.2f} ln n; ln(mu*^2 e^(-mu*/2)) = {(log(mus) * 2 - mus / 2) / log(nn):.1f} ln n")

def ker1():
    print("== Lemma KER1 (Section 130): pointwise structure of minimal repairs, 5 vertices ==")
    rng = random.Random(8); bad = bad2 = cnt = 0; e = 1 << PI[(0, 1)]; uv = 0b11
    for trial in range(150):
        DL = [t for t in random_dnf(rng, maxterms=3) if not t & e]
        De = [t & ~e for t in random_dnf(rng, maxterms=3)]
        De = [t for t in De if t]
        if not De: continue
        D = DL + [t | e for t in De]; Dfe = DL + De
        for K in range(1 << n):
            for W in range(1 << len(P)):
                f, _, um = events(D, W, K)
                if not f: continue
                cnt += 1
                if W & e:
                    f2, _, um2 = events(Dfe, W, K)
                    if not f2 or um2 != um: bad += 1
                else:
                    fL, _, uL = events(DL, W, K) if DL else (True, 0, 0)
                    fe, _, ue = events(Dfe, W, K)
                    if not fL: bad += 1
                    cover = uL | uv | (ue if fe else 0)
                    if um & ~cover: bad += 1
                    if pc(um) > pc(uL) + 2 + (pc(ue) if fe else 0): bad2 += 1
    print(f"{cnt} failing (D, W, K): violations of 'B'(D) = B'(D^e) on e present' or of the containment on e absent: {bad}; of the cardinality bound: {bad2}")

if __name__ == "__main__":
    modes = sys.argv[1:] or ["defs", "kfd", "lin", "tail"]
    for m in modes: globals()[m]()
