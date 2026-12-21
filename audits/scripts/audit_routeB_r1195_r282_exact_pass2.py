#!/usr/bin/env python3
"""Audit run 352, row 26c-5zf (rounds 1195 to 1204), pass 2.
Exact (floating point, full enumeration) end-to-end test of Theorem DNF-SPW (R282), Lemma JH (a), (b)
(R274, with kappa of audit run 71) and the pointwise form of Lemma LAM (R283) on the sparse-part witness
with iid labels, on a fixed small vertex set (labels of all vertices and all pair configurations enumerated,
so there is no o(1): |G_a| and n_beta are replaced by their means, which cancel C(m,2)).
Two readings of the host quantity 'Pr[D(X) = 0, D(X + j) = 1 | L]' are tested:
  PIV : X_j conditioned to 0 (pivotal probability; convention of Section 30 for Inf_j),
  LIT : X ~ mu_L unconditioned (= (1 - p_j) * PIV).
Usage: python3 audit_routeB_r1195_r282_exact_pass2.py [number of DNFs, default 60] [seed, default 352]
"""
import itertools, random, sys
ND = int(sys.argv[1]) if len(sys.argv) > 1 else 60
rnd = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 352)
Q = 4          # dense parts; term patterns must have maximum degree <= Q/2 = 2
NV = 5
PAIRS = list(itertools.combinations(range(NV), 2))

def rand_term():
    kind = rnd.choice(["e", "p3", "tri", "p4", "c4", "2e"])
    v = rnd.sample(range(NV), 4)
    if kind == "e": E = [(v[0], v[1])]
    elif kind == "p3": E = [(v[0], v[1]), (v[1], v[2])]
    elif kind == "tri": E = [(v[0], v[1]), (v[1], v[2]), (v[0], v[2])]
    elif kind == "p4": E = [(v[0], v[1]), (v[1], v[2]), (v[2], v[3])]
    elif kind == "c4": E = [(v[0], v[1]), (v[1], v[2]), (v[2], v[3]), (v[3], v[0])]
    else: E = [(v[0], v[1]), (v[2], v[3])]
    return frozenset(tuple(sorted(e)) for e in E)

def one(terms, wa, rho, p):
    w = (1 - wa) / Q
    U = sorted(set().union(*terms)); nu = len(U); idx = {e: i for i, e in enumerate(U)}
    tm = [sum(1 << idx[e] for e in T) for T in terms]
    Dtab = [any((x & m) == m for m in tm) for x in range(1 << nu)]
    norm = 2 * wa * (1 - wa) * rho + (1 - wa) ** 2 * (1 - 1.0 / Q)   # sum_{x != y} w_x w_y beta_xy
    deg = {}
    for T in terms:
        for b in range(NV):
            d = sum(1 for e in T if b in e)
            if d: deg[(T, b)] = d
    # first inequality of Lemma UNI, with the better endpoint of each edge
    cfirst = 0.0
    for T in terms:
        for (a, b) in T:
            c = min(rho ** (deg[(T, x)] - 2) / (Q - deg[(T, x)]) for x in (a, b))
            cfirst = max(cfirst, c)
    cfirst *= norm / (wa * w)
    cuni = 2 * max(1, 1 / rho) / (wa * (1 - wa))
    Pl = Hpiv = Hlit = PlCr = HCr = 0.0
    wmin, wmax = 1.0, 0.0; kappa = 1.0; pi = 0.0
    va = vb_piv = vb_lit = nb = 0
    for L in itertools.product(range(Q + 1), repeat=NV):
        wt = 1.0
        for l in L: wt *= wa if l == 0 else w
        pr = []; beta = []
        for (a, b) in U:
            la, lb = L[a], L[b]
            if la == lb: pr.append(0.0); beta.append(0.0)
            elif la == 0 or lb == 0: pr.append(rho * p); beta.append(rho)
            else: pr.append(p); beta.append(1.0)
        # configuration weights
        cw = [1.0]
        for i in range(nu):
            cw = [c * (1 - pr[i]) for c in cw] + [c * pr[i] for c in cw]
        wL = sum(c for x, c in enumerate(cw) if not Dtab[x])
        wmin = min(wmin, wL); wmax = max(wmax, wL)
        def P(mask):
            r = 1.0
            for i in range(nu):
                if mask >> i & 1: r *= pr[i]
            return r
        for j in range(nu):
            bit = 1 << j
            a, b = U[j]
            planted = (L[a] == 0 and L[b] == 0)
            if pr[j] == 0.0 and not planted: continue          # pair inside a dense part: neither G nor H
            cre = [m for m in tm if m & bit]
            cr = sum(P(m & ~bit) for m in cre)
            # pivotal probability: other coordinates random, j set to 0 / 1
            piv = 0.0
            for x in range(1 << nu):
                if x & bit: continue
                if (not Dtab[x]) and Dtab[x | bit]:
                    piv += cw[x] + cw[x | bit]                # marginal over X_j
            if planted:
                Pl += wt * piv; PlCr += wt * cr
                if piv > wL * cr + 1e-12: va += 1
                continue
            Hpiv += wt * beta[j] * piv; Hlit += wt * beta[j] * (1 - pr[j]) * piv; HCr += wt * beta[j] * cr
            if cr == 0.0: continue
            Pi = sum(P((m1 | m2) & ~bit) for m1, m2 in itertools.combinations(cre, 2))
            kj = 1.0
            for m in cre:
                A = m & ~bit
                if P(A) == 0.0: continue
                pd = 1.0
                for s in tm:
                    if s != m and (s & A): pd *= 1 - P(s & ~A)
                kj = min(kj, pd)
            kappa = min(kappa, kj); pi = max(pi, Pi / (wL * cr))
            nb += 1
            rhs = wL * kj * cr - Pi
            if piv < rhs - 1e-12: vb_piv += 1
            if (1 - pr[j]) * piv < rhs - 1e-12: vb_lit += 1
    res = dict(va=va, vb_piv=vb_piv, vb_lit=vb_lit, nb=nb)
    res["lam_ok"] = PlCr / wa ** 2 <= cfirst * HCr / norm * (1 + 1e-9)
    res["lam_ratio"] = (PlCr / wa ** 2) / (HCr / norm) / cfirst
    res["cfirst_le_cuni"] = cfirst <= cuni * (1 + 1e-9)
    res["nontrivial"] = kappa > pi
    if kappa > pi:
        bound = (wmax / wmin) / (kappa - pi)
        r_piv = (Pl / wa ** 2) / (Hpiv / norm); r_lit = (Pl / wa ** 2) / (Hlit / norm)
        res["r282_piv_ok"] = r_piv <= bound * cfirst * (1 + 1e-9)
        res["r282_lit_ok"] = r_lit <= bound * cfirst * (1 + 1e-9)
        res["tight_piv"] = r_piv / (bound * cfirst); res["tight_lit"] = r_lit / (bound * cfirst)
        res["r282_lit_ok_with_1mp"] = r_lit <= bound * cfirst / (1 - p) * (1 + 1e-9)
    return res

# explicit example for the LIT reading of JH (b): one term {x_1, x_j}, product measure with parameter p
p = 0.5
print("JH (b), D = x_1 AND x_j, p = 1/2: PIV = %.4f, LIT = %.4f, w kappa cr - Pi = %.4f" % (p, p * (1 - p), (1 - p * p) * p))
tot = dict(va=0, vb_piv=0, vb_lit=0, nb=0); lam_bad = 0; nt = 0; bad_piv = bad_lit = bad_lit2 = 0
mx_piv = mx_lit = mx_lam = 0.0; cbad = 0
for n in range(ND):
    terms = []
    while len(terms) < rnd.randint(1, 3):
        T = rand_term()
        if T not in terms and len(set().union(T, *terms)) <= 7: terms.append(T)
    wa = rnd.choice([0.1, 0.2, 0.3, 0.5]); rho = rnd.choice([0.1, 0.3, 0.5, 0.75, 1.0]); p = rnd.choice([0.2, 0.4, 0.6, 0.8])
    r = one(terms, wa, rho, p)
    for k in tot: tot[k] += r[k]
    lam_bad += not r["lam_ok"]; mx_lam = max(mx_lam, r["lam_ratio"]); cbad += not r["cfirst_le_cuni"]
    if r["nontrivial"]:
        nt += 1; bad_piv += not r["r282_piv_ok"]; bad_lit += not r["r282_lit_ok"]; bad_lit2 += not r["r282_lit_ok_with_1mp"]
        mx_piv = max(mx_piv, r["tight_piv"]); mx_lit = max(mx_lit, r["tight_lit"])
print("DNFs: %d (NV = %d, q = %d, all %d labellings, exact)" % (ND, NV, Q, (Q + 1) ** NV))
print("JH (a) violations: %d" % tot["va"])
print("JH (b) with kappa_j: host cases %d; violations PIV reading %d; violations LIT reading %d" % (tot["nb"], tot["vb_piv"], tot["vb_lit"]))
print("UNI first inequality <= C_UNI violated: %d" % cbad)
print("LAM pointwise (planted creation rate <= C_first * host Russo-weighted creation rate): violations %d, max ratio/bound %.4f" % (lam_bad, mx_lam))
print("R282 with kappa > pi: %d DNFs; violations PIV %d (max ratio/bound %.4f); violations LIT %d (max %.4f); LIT with extra 1/(1-p): %d"
      % (nt, bad_piv, mx_piv, bad_lit, mx_lit, bad_lit2))
