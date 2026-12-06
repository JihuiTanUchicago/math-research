# Audit run 61: proofs/CLIQUE_FORMULA_CLAUDE.md (R253, R254, F142) and proofs/CLIQUE_NEGATION_LIMITED_CLAUDE.md (R255, S, T).
# Modes: surv | nech | halve | lemS | params | dnfprod        (python3 audit_r1114_r1120_formula_negation.py <mode>)
import sys, itertools, random, math
from fractions import Fraction as Fr

def tt(f, n): return [f(z) for z in itertools.product((0, 1), repeat=n)]

def pr_nonconstant(f, n, p):
    """exact Pr over p-random restrictions (live w.p. p, else uniform bit) that f|rho is non-constant"""
    tot = Fr(0)
    for rho in itertools.product((0, 1, 2), repeat=n):          # 2 = live
        live = [i for i in range(n) if rho[i] == 2]
        vals = set()
        for y in itertools.product((0, 1), repeat=len(live)):
            z = list(rho)
            for i, b in zip(live, y): z[i] = b
            vals.add(f(tuple(z)))
        if len(vals) == 2:
            tot += p ** len(live) * ((1 - p) / 2) ** (n - len(live))
    return tot

def influence(f, n):
    c = 0
    for z in itertools.product((0, 1), repeat=n):
        for i in range(n):
            w = list(z); w[i] ^= 1
            c += f(z) != f(tuple(w))
    return Fr(c, 2 ** n)

def mode_surv():
    print("claim of F142 (ii): Pr[g|rho non-constant] <= p I(g).  Test g = OR_n:")
    for n in range(2, 7):
        f = lambda z: int(any(z))
        for p in (Fr(1, 2), Fr(1, 4), Fr(1, 10)):
            a, b = pr_nonconstant(f, n, p), p * influence(f, n)
            print(f"  n={n} p={p}: Pr={float(a):.5f}  p*I={float(b):.5f}  {'VIOLATED' if a > b else 'ok'}")
    print("repaired bound: Pr <= 10 p log2(S) + exp(2 p log2 S)/S for DNF size S (random DNFs, n = 7)")
    rnd = random.Random(5); bad = 0; cnt = 0
    for trial in range(40):
        n = 7; S = rnd.randint(3, 12)
        terms = [[(i, rnd.randint(0, 1)) for i in rnd.sample(range(n), rnd.randint(1, 5))] for _ in range(S)]
        f = lambda z, terms=terms: int(any(all(z[i] == b for i, b in t) for t in terms))
        for p in (Fr(1, 20), Fr(1, 50)):
            a = float(pr_nonconstant(f, n, p)); bound = 10 * float(p) * math.log2(S) + math.exp(2 * float(p) * math.log2(S)) / S
            cnt += 1; bad += a > bound
    print(f"  {cnt} cases, violations of the repaired bound: {bad}")

def mode_nech():
    for k, L in ((2, 2), (3, 2), (2, 3)):
        T = 2 ** k; n = T + k * L
        def A(z):
            x, a = z[:T], z[T:]
            b = 0
            for i in range(k): b = 2 * b + (sum(a[i * L:(i + 1) * L]) & 1)
            return x[b]
        def subf(Y):
            rest = [i for i in range(n) if i not in Y]; out = set()
            for r in itertools.product((0, 1), repeat=len(rest)):
                z = [0] * n
                for i, b in zip(rest, r): z[i] = b
                t = []
                for y in itertools.product((0, 1), repeat=len(Y)):
                    for i, b in zip(Y, y): z[i] = b
                    t.append(A(z))
                out.add(tuple(t))
            return len(out)
        block = [T + j for j in range(L)]                 # one parity block
        trans = [[T + i * L + j for i in range(k)] for j in range(L)]   # L transversals
        nb, nt = subf(block), [subf(Y) for Y in trans]
        print(f"k={k} L={L} T={T}: parity block: {nb} subfunctions; transversals: {nt} (2^T = {2 ** T}); "
              f"sum log2 over transversals = {sum(math.log2(c) for c in nt):.0f} = T*L = {T * L}")

def mode_halve():
    rnd = random.Random(61); res = {}
    for v, k, s in ((5, 3, 2), (6, 3, 3), (6, 4, 3), (5, 2, 2)):
        P = list(itertools.combinations(range(v), 2)); idx = {p: i for i, p in enumerate(P)}
        S = set(range(s)); R = sorted(set(range(v)) - S)
        def cl(x, verts):
            return any(all(x[idx[e]] for e in itertools.combinations(Tt, 2)) for Tt in itertools.combinations(verts, k))
        G = list(itertools.product((0, 1), repeat=len(P))); CL = {g: cl(g, range(v)) for g in G}
        inS = [i for i, p in enumerate(P) if p[0] in S and p[1] in S]
        touch = [i for i, p in enumerate(P) if p[0] in S or p[1] in S]
        A = B_ = fail = 0
        for trial in range(200):
            m = rnd.choice((1, 2, 3, 6)); w = rnd.choice((1, 2, 3, 5))
            terms = [rnd.sample(range(len(P)), rnd.randint(1, w)) for _ in range(m)]
            Bf = lambda x: any(all(x[i] for i in t) for t in terms)
            f1 = {g: (CL[g] if Bf(g) else rnd.random() < .5) for g in G}
            f0 = {g: (CL[g] if not Bf(g) else rnd.random() < .5) for g in G}
            inside = [g for g in G if all(g[i] == 0 for i in range(len(P)) if i not in inS)]
            hs = [g for g in inside if not CL[g] and Bf(g)]
            if hs:
                A += 1; h = rnd.choice(hs)
                for g in G:
                    if all(g[i] == h[i] for i in touch): fail += (f1[g] and Bf(g)) != cl(g, R)
            else:
                B_ += 1
                for g in inside: fail += (f0[g] or Bf(g)) != cl(g, sorted(S))
        res[(v, k, s)] = (A, B_, fail)
    for key, val in res.items(): print(f"(v,k,|S|)={key}: caseA={val[0]} caseB={val[1]} failures={val[2]}")
    # iterated floors
    assert all((m // 2 ** t) == __import__('functools').reduce(lambda a, _: a // 2, range(t), m) for m in range(1, 300) for t in range(8))
    print("floor(m/2^T) = T-fold floor halving: ok")

def mode_lemS():
    rnd = random.Random(7); agree = sep = n = 0
    for v, k in ((4, 3), (5, 3), (5, 4), (6, 3)):
        P = list(itertools.combinations(range(v), 2))
        cliques = [frozenset(itertools.combinations(Tt, 2)) for Tt in itertools.combinations(range(v), k)]
        has = lambda E: any(c <= E for c in cliques)
        for trial in range(60):
            lab = [rnd.choice((0, 1, 2)) for _ in P]
            G1 = frozenset(p for p, l in zip(P, lab) if l == 1); G2 = frozenset(p for p, l in zip(P, lab) if l == 2)
            condS = all(c <= G1 or c <= G2 for c in cliques if c <= (G1 | G2))
            l1, l2 = sorted(G1), sorted(G2)
            if len(l1) > 9 or len(l2) > 9: continue
            ok = True
            for hb in range(1 << len(l1)):
                h = frozenset(l1[i] for i in range(len(l1)) if hb >> i & 1)
                if has(h): continue
                for yb in range(1 << len(l2)):
                    y = frozenset(l2[i] for i in range(len(l2)) if yb >> i & 1)
                    if has(h | y) != has(y): ok = False; break
                if not ok: break
            n += 1; agree += ok == condS; sep += condS
    print(f"Lemma S: {n} random edge-disjoint pairs, agreement {agree}, separated {sep}")

def mode_params():
    for k in (8, 12, 16, 20, 24):
        L = 2 ** (k // 2) // k; N = 2 * 2 ** (k // 2) + k * (2 * L + 1); T = 2 ** k
        print(f"k={k}: L={L} N={N} T/N^2={T / N ** 2:.4f} (1/16={1/16}) L*4k/N={L * 4 * k / N:.3f}")
    print("R255: least m' with k <= (m'/log2 m')^(2/3)/4 for k = (log2 m)^3, versus (log2 m)^4.5")
    for lg in (16, 64, 256, 1024, 4096):
        k = lg ** 3; mp = 2
        while (mp / math.log2(mp)) ** (2 / 3) / 4 < k: mp *= 1.01
        print(f"  log2 m={lg}: log2 m' = {math.log2(mp):.2f}; 4.5 log2 log2 m = {4.5 * math.log2(lg):.2f}; difference {math.log2(mp) - 4.5 * math.log2(lg):.2f}; "
              f"3 + log2(4.5 log2 log2 m)={3 + math.log2(4.5 * math.log2(lg)):.2f}")

def mode_dnfprod():
    # search for f, g on disjoint variables with dnf(f AND g) < dnf(f) dnf(g) (set-cover products are not multiplicative in general)
    import numpy as np
    from scipy.optimize import milp, linprog, LinearConstraint, Bounds
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    cubes = []
    for mask in range(1 << n):
        sub = mask
        while True:
            cubes.append((mask, sub))           # fixed positions = mask, values = sub
            if sub == 0: break
            sub = (sub - 1) & mask
    cube_pts = [frozenset(z for z in range(1 << n) if z & m == s) for m, s in cubes]
    def primes(ones):
        imp = [c for c in cube_pts if c <= ones]
        return [c for c in imp if not any(c < d for d in imp)]
    def cover(pts, sets, integer=True, tl=20):
        pts = sorted(pts); ix = {z: i for i, z in enumerate(pts)}
        A = np.zeros((len(pts), len(sets)))
        for j, s in enumerate(sets):
            for z in s: A[ix[z], j] = 1
        if integer:
            r = milp(np.ones(len(sets)), constraints=LinearConstraint(A, 1, np.inf), integrality=np.ones(len(sets)), bounds=Bounds(0, 1), options={"time_limit": tl})
            return (round(r.fun), r.status) if r.x is not None else (None, r.status)
        r = linprog(np.ones(len(sets)), A_ub=-A, b_ub=-np.ones(len(pts)), bounds=(0, 1)); return r.fun
    rnd = random.Random(3); seen = 0; gaps = []
    import time; t0 = time.time(); budget = float(sys.argv[3]) if len(sys.argv) > 3 else 120
    while time.time() - t0 < budget:
        ones = frozenset(z for z in range(1 << n) if rnd.random() < rnd.choice((.4, .5, .6, .7)))
        if len(ones) < 4: continue
        pr = primes(ones); seen += 1
        fr = cover(ones, pr, False); it, _ = cover(ones, pr)
        if it - fr > 0.3: gaps.append((it - fr, it, fr, ones, pr))
    gaps.sort(key=lambda g: -g[0]); print(f"n={n}: {seen} random functions, {len(gaps)} with tau - tau* > 0.3")
    done = set()
    for gap, it, fr, ones, pr in gaps[:12]:
        if ones in done: continue
        done.add(ones)
        pts = [(a, b) for a in ones for b in ones]
        sets = [frozenset((a, b) for a in c for b in d) for c in pr for d in pr]
        val, st = cover(pts, sets, True, 60)
        print(f"  tau(f)={it} tau*(f)={fr:.3f} |ones|={len(ones)} primes={len(pr)}: tau(f AND f')={val} (status {st}) vs tau^2={it * it}"
              + ("   <-- NOT MULTIPLICATIVE, ones=" + str(sorted(ones)) if val is not None and val < it * it else ""))

if __name__ == "__main__":
    {"surv": mode_surv, "nech": mode_nech, "halve": mode_halve, "lemS": mode_lemS, "params": mode_params, "dnfprod": mode_dnfprod}[sys.argv[1]]()
