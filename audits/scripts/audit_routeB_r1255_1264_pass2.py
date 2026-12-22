#!/usr/bin/env python3
"""Audit run 355, pass 2 of rounds 1255 to 1264 (row 26c-5zl).
End-to-end exact checks in the graph model on 5 vertices (10 pairs), with repairs computed
from the DEFINITION f_W(U) = g(W + E(U)) and not from the structural descriptions of
Sections 116, 117:
  A. structural repair notions of Sections 116 (CNF) and 117 (AND of DNFs) = definition;
  B. Lemma SQR chain Pr[H_v] <= Pr[B_v] <= S_v <= (1+3a)^(n/2) Pr[B_v]^(1/2);
  C. Lemma DNFH end to end: Pr[H_v] <= sum_t sum_(v' >= v) a^v' Pr[F_t spans v' vertices]
     <= sum_t sum_(v' >= v) C(m_t, v') p'^((m_t - v')/2) a^v';
  D. Lemma CNFH (b) with a width cut: Pr[C(W)=0, a minimal repair of size >= v inside K]
     <= sum_(v' >= v) (w* a)^v' + L (1-p')^(w*)   (the lemma has the factor 2 on the first term);
  E. Lemma LOC: Pr[B'_v(g)] <= Pr[Bin(|V_g|, a) >= v] for g on the pairs inside V_g.
Standard library only.  Usage: python3 -u audit_routeB_r1255_1264_pass2.py [seed]
"""
import itertools, random, sys
from math import comb
n = 5
V = range(n)
pairs = list(itertools.combinations(V, 2)); NP = len(pairs)
pidx = {e: i for i, e in enumerate(pairs)}
EU = [0] * (1 << n)
for U in range(1 << n):
    m = 0
    for (i, (u, v)) in enumerate(pairs):
        if U >> u & 1 and U >> v & 1: m |= 1 << i
    EU[U] = m
pc = [bin(x).count('1') for x in range(1 << NP)]
def vset(mask):
    U = 0
    for i in range(NP):
        if mask >> i & 1: U |= (1 << pairs[i][0]) | (1 << pairs[i][1])
    return U
VS = [vset(m) for m in range(1 << NP)]
FULL = (1 << NP) - 1
def ev_dnf(D, X): return any(t & ~X == 0 for t in D)
def ev_cnf(C, X): return all(S & X for S in C)
def ev_adnf(Ds, X): return all(ev_dnf(D, X) for D in Ds)
def rand_mask(rng, kmin, kmax, universe=None):
    idx = list(range(NP)) if universe is None else universe
    k = rng.randint(kmin, min(kmax, len(idx)))
    m = 0
    for i in rng.sample(idx, k): m |= 1 << i
    return m
def analyse(g, a, pp, vmax=5):
    """exact Pr[H_v], Pr[B_v], S_v, Pr[B'_v] for v = 1..vmax; repairs from the definition"""
    wK = [a ** pc[K] * (1 - a) ** (n - pc[K]) for K in range(1 << n)]
    H = [0.0] * (vmax + 2); B = [0.0] * (vmax + 2); S = [0.0] * (vmax + 2); Bp = [0.0] * (vmax + 2)
    minreps_by_W = {}
    for W in range(1 << NP):
        if g(W): continue
        f = [g(W | EU[U]) for U in range(1 << n)]
        mins = [U for U in range(1 << n) if f[U] and not any(f[U & ~(1 << x)] for x in V if U >> x & 1)]
        minreps_by_W[W] = mins
        pw = pp ** pc[W] * (1 - pp) ** (NP - pc[W])
        for K in range(1 << n):
            ins = [U for U in mins if U & ~K == 0]
            if not ins: 
                assert not f[K]
                continue
            assert f[K]
            w = pw * wK[K]
            sizes = [pc[U] for U in ins]
            un = 0
            for U in ins: un |= U
            for v in range(1, vmax + 1):
                c = sum(1 for s in sizes if s >= v)
                if c: B[v] += w; S[v] += w * c
                if min(sizes) >= v: H[v] += w
                if pc[un] >= v: Bp[v] += w
    return H, B, S, Bp, minreps_by_W
def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 355
    rng = random.Random(seed)
    params = [(0.1, 0.5), (0.3, 0.25), (0.5, 0.5), (0.2, 0.75)]
    tol = 1e-12
    # ---------- A + B + C: DNFs
    nA = nB = nC = nD = nE = 0; worst = {'sqr': 0.0, 'dnfh1': 0.0, 'dnfh2': 0.0, 'cnfh': 0.0, 'loc': 0.0}
    for trial in range(40):
        D = [rand_mask(rng, 1, 6) for _ in range(rng.randint(1, 6))]
        a, pp = params[trial % 4]
        H, B, S, Bp, mr = analyse(lambda X: ev_dnf(D, X), a, pp)
        for v in range(1, 6):
            assert H[v] <= B[v] + tol and B[v] <= S[v] + tol
            rhs = (1 + 3 * a) ** (n / 2) * B[v] ** 0.5
            assert S[v] <= rhs + tol; nB += 1
            if rhs > 0: worst['sqr'] = max(worst['sqr'], S[v] / rhs)
            # DNFH: exact missing-set sums
            hs = 0.0; hb = 0.0
            for t in D:
                m = pc[VS[t]]
                for W in range(1 << NP):
                    F = t & ~W
                    if F and pc[VS[F]] >= v:
                        hs += a ** pc[VS[F]] * pp ** pc[W] * (1 - pp) ** (NP - pc[W])
                for v2 in range(v, m + 1):
                    hb += comb(m, v2) * pp ** ((m - v2) / 2) * a ** v2
            assert H[v] <= hs + tol and hs <= hb + tol; nC += 1
            if hs > 0: worst['dnfh1'] = max(worst['dnfh1'], H[v] / hs)
            if hb > 0: worst['dnfh2'] = max(worst['dnfh2'], hs / hb)
    # per-set form of DNFH: Pr[F_T spans exactly V'] <= p'^|T - E(V')| and |T - E(V')| >= (m - v)/2, all terms on <= 5 vertices sample
    for trial in range(300):
        t = rand_mask(rng, 1, 10); pp = rng.choice([0.25, 0.5, 0.75]); m = pc[VS[t]]
        pr = {}
        for sub in range(1 << NP):
            if sub & ~t: continue
            # sub = present part of t
            F = t & ~sub
            if not F: continue
            pr[VS[F]] = pr.get(VS[F], 0.0) + pp ** pc[sub] * (1 - pp) ** (pc[t] - pc[sub])
        for Vp, q in pr.items():
            out = pc[t & ~EU[Vp]]
            assert q <= pp ** out + tol and 2 * out >= m - pc[Vp]
    # ---------- A + B + D: CNFs
    for trial in range(40):
        C = [rand_mask(rng, 1, 7) for _ in range(rng.randint(1, 6))]
        a, pp = params[trial % 4]
        H, B, S, Bp, mr = analyse(lambda X: ev_cnf(C, X), a, pp)
        for W, mins in mr.items():       # A: structural notion of Section 116
            fail = [Sj for Sj in C if not Sj & W]
            reps = [U for U in range(1 << n) if all(EU[U] & Sj for Sj in fail)]
            smin = sorted(U for U in reps if not any(R != U and R & ~U == 0 for R in reps))
            assert smin == sorted(mins); nA += 1
        L = len(C)
        for v in range(1, 6):
            rhs = (1 + 3 * a) ** (n / 2) * B[v] ** 0.5
            assert H[v] <= B[v] + tol and B[v] <= S[v] + tol and S[v] <= rhs + tol; nB += 1
            for ws in range(1, 8):
                bound = sum((ws * a) ** v2 for v2 in range(v, n + 1)) + sum((1 - pp) ** pc[Sj] for Sj in C if pc[Sj] > ws)
                assert B[v] <= bound + tol; nD += 1
                weak = sum((ws * a) ** v2 for v2 in range(v, n + 1)) + L * (1 - pp) ** ws
                # the lemma's form (wide clause fails with probability <= (1-p')^(w*)); note width > w* means >= w* + 1
                assert bound <= weak + tol
                worst['cnfh'] = max(worst['cnfh'], B[v] / bound if bound > 0 else 0)
    # ---------- A + B: AND of DNFs
    for trial in range(40):
        Ds = [[rand_mask(rng, 1, 5) for _ in range(rng.randint(1, 4))] for _ in range(rng.randint(2, 4))]
        a, pp = params[trial % 4]
        H, B, S, Bp, mr = analyse(lambda X: ev_adnf(Ds, X), a, pp)
        for W, mins in mr.items():       # A: structural notion of Section 117
            fail = [D for D in Ds if not ev_dnf(D, W)]
            reps = [U for U in range(1 << n) if all(any(VS[t & ~W] & ~U == 0 for t in D) for D in fail)]
            smin = sorted(U for U in reps if not any(R != U and R & ~U == 0 for R in reps))
            assert smin == sorted(mins); nA += 1
        Ls = max(len(D) for D in Ds); s = max(pc[VS[t]] for D in Ds for t in D)
        for v in range(1, 6):
            rhs = (1 + 3 * a) ** (n / 2) * B[v] ** 0.5
            assert H[v] <= B[v] + tol and B[v] <= S[v] + tol and S[v] <= rhs + tol; nB += 1
            worst['sqr'] = max(worst['sqr'], S[v] / rhs if rhs > 0 else 0)
    # ---------- E: LOC, g an arbitrary monotone function (AND of DNFs with an OR on top) of the pairs inside V_g
    for trial in range(40):
        size = rng.randint(2, 4)
        Vg = rng.sample(list(V), size); Vm = sum(1 << x for x in Vg)
        uni = [i for i in range(NP) if EU[Vm] >> i & 1]
        Ds1 = [[rand_mask(rng, 1, 3, uni) for _ in range(rng.randint(1, 3))] for _ in range(rng.randint(1, 3))]
        Ds2 = [[rand_mask(rng, 1, 3, uni) for _ in range(rng.randint(1, 3))] for _ in range(rng.randint(1, 3))]
        g = lambda X: ev_adnf(Ds1, X) or ev_adnf(Ds2, X)
        a, pp = params[trial % 4]
        H, B, S, Bp, mr = analyse(g, a, pp)
        for mins in mr.values():
            assert all(U & ~Vm == 0 for U in mins)
        for v in range(1, 6):
            tail = sum(comb(size, j) * a ** j * (1 - a) ** (size - j) for j in range(v, size + 1))
            assert Bp[v] <= tail + tol; nE += 1
            assert B[v] <= Bp[v] + tol
            if tail > 0: worst['loc'] = max(worst['loc'], Bp[v] / tail)
    print("A. structural repairs (Sections 116, 117) = definition g(W + E(U)): %d failing W, 0 mismatches" % nA)
    print("B. SQR chain H_v <= B_v <= S_v <= (1+3a)^(n/2) Pr[B_v]^(1/2): %d cases, 0 violations, max S_v / rhs = %.4f" % (nB, worst['sqr']))
    print("C. DNFH end to end: %d cases, 0 violations; max Pr[H_v] / missing-set sum = %.4f, max missing-set sum / binomial bound = %.4f" % (nC, worst['dnfh1'], worst['dnfh2']))
    print("   per-set form on 300 random terms: 0 violations")
    print("D. CNFH (b) with every width cut 1..7 (no factor 2): %d cases, 0 violations, max ratio %.4f" % (nD, worst['cnfh']))
    print("E. LOC: %d cases, 0 violations, max Pr[B'_v] / Pr[Bin >= v] = %.4f; minimal repairs always inside V_g" % (nE, worst['loc']))
main()
