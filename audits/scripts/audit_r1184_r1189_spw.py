#!/usr/bin/env python3
"""Audit run 71: MILESTONE_B_FILTERS_CLAUDE.md Sections 43 to 48 (rounds 1184 to 1189).
Modes: jh (Lemma JH exact on small DNFs), uni (Lemma UNI, independent exact C_P on SPW),
dom (Lemma DOM on random rooted patterns), gram (Lemma GRAM (b) counterexample),
sf (Lemma SF: double star, per-direction versus averaged ratio).  Standard library only."""
import sys, itertools, random, math
from fractions import Fraction as F

# ---------------------------------------------------------------- JH
def jh(trials=4000, seed=1):
    rnd = random.Random(seed)
    N = 7
    bad_a = bad_b = bad_b1 = bad_b2 = 0; nb = 0; nb2 = 0; worst = None
    for _ in range(trials):
        pr = [rnd.choice([F(0), F(1, 4), F(1, 2), F(3, 4)]) for _ in range(N)]
        terms = []
        for _ in range(rnd.randint(2, 5)):
            T = frozenset(rnd.sample(range(N), rnd.randint(1, 3)))
            if T not in terms: terms.append(T)
        def P(S):
            r = F(1)
            for i in S: r *= pr[i]
            return r
        def D(x): return any(all(x[i] for i in T) for T in terms)
        w = F(0); inf = [F(0)] * N
        for x in itertools.product((0, 1), repeat=N):
            px = F(1)
            for i in range(N): px *= pr[i] if x[i] else 1 - pr[i]
            if px == 0: continue
            if not D(x): w += px
        for j in range(N):
            for x in itertools.product((0, 1), repeat=N):
                if x[j]: continue
                px = F(1)
                for i in range(N):
                    if i != j: px *= pr[i] if x[i] else 1 - pr[i]
                if px == 0: continue
                y = list(x); y[j] = 1
                if not D(x) and D(y): inf[j] += px
        for j in range(N):
            cre = [T for T in terms if j in T]
            if not cre: continue
            cr = sum(P(T - {j}) for T in cre)
            if pr[j] == 0:                       # (a): dead (giant) direction
                if inf[j] > w * cr: bad_a += 1
                continue
            Pi = F(0)
            for T1, T2 in itertools.combinations(cre, 2): Pi += P((T1 | T2) - {j})
            Delta = F(0); minprod = F(1); allhalf = True
            for T in cre:
                A = T - {j}; d = F(0); pd = F(1)
                for S in terms:
                    if S != T and S & A:
                        y = P(S - A); d += y; pd *= 1 - y
                        if y > F(1, 2): allhalf = False
                Delta = max(Delta, d); minprod = min(minprod, pd)
            nb += 1
            lhs = float(inf[j])
            stated = float(w) * math.exp(-float(Delta)) * float(cr) - float(Pi)
            if lhs < stated - 1e-12:
                bad_b += 1
                if worst is None or stated - lhs > worst[0]: worst = (stated - lhs, [sorted(T) for T in terms], [str(q) for q in pr], j)
            if inf[j] < w * minprod * cr - Pi: bad_b1 += 1          # corrected: product
            if inf[j] < w * max(F(0), 1 - Delta) * cr - Pi: bad_b1 += 1  # corrected: 1 - Delta
            if allhalf:
                nb2 += 1
                if lhs < float(w) * math.exp(-2 * float(Delta)) * float(cr) - float(Pi) - 1e-12: bad_b2 += 1
    print("JH (a): violations", bad_a)
    print("JH (b) as stated (e^-Delta): violations %d of %d host directions" % (bad_b, nb))
    if worst: print("   largest violation %.4f: terms %s probs %s direction %d" % worst)
    print("JH (b) corrected (prod(1-y) and (1-Delta)_+): violations", bad_b1)
    print("JH (b) with e^(-2 Delta) when all y <= 1/2: violations %d of %d" % (bad_b2, nb2))
    # explicit counterexample D = x1 OR (x1 AND xj)
    p = 0.5; print("explicit: D = x1 OR (x1 AND xj), p = 1/2: influence of j = 0, stated bound = w e^-1 cr = %.4f" % ((1 - p) * math.exp(-1) * p))

# ---------------------------------------------------------------- SPW helpers
def spw(q, wa, rho):
    lab = list(range(q + 1)); w = [wa] + [(1 - wa) / q] * q
    def dens(x, y):
        if x == y: return 0.0
        return rho if (x == 0 or y == 0) else 1.0
    return lab, w, dens

def connected(nv, edges):
    adj = {i: set() for i in range(nv)}
    for a, b in edges: adj[a].add(b); adj[b].add(a)
    seen = {0}; st = [0]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    return len(seen) == nv

def CP(nv, edges, q, wa, rho):
    lab, w, dens = spw(q, wa, rho)
    norm = sum(w[x] * w[y] * dens(x, y) for x in lab for y in lab if x != y)
    num = 0.0; den = 0.0
    for sig in itertools.product(lab, repeat=nv):
        lw = 1.0
        for v in range(nv): lw *= w[sig[v]]
        z = 0; pnz = 1.0; badedge = None
        for (a, b) in edges:
            d = dens(sig[a], sig[b])
            if d == 0.0:
                z += 1; badedge = (a, b)
                if z > 1: break
            else: pnz *= d
        if z > 1: continue
        if z == 1:
            a, b = badedge
            if sig[a] == 0: num += lw * pnz / wa ** 2
        else:
            for (a, b) in edges:
                d = dens(sig[a], sig[b])
                den += d * lw * (pnz / d) / norm        # beta = d (rho or 1)
    return (num / den if den > 0 else float('inf')), norm

def uni():
    for (q, wa, rho) in [(4, 0.3, 0.5), (6, 0.3, 0.5), (4, 0.3, 0.8)]:
        maxn = 5 if q == 4 else 4
        for nv in range(2, maxn + 1):
            pairs = list(itertools.combinations(range(nv), 2))
            best = 0.0; viol = 0; cnt = 0; worstratio = 0.0
            for mask in range(1, 1 << len(pairs)):
                edges = [pairs[i] for i in range(len(pairs)) if mask >> i & 1]
                if not connected(nv, edges): continue
                c, norm = CP(nv, edges, q, wa, rho)
                best = max(best, c)
                deg = [0] * nv
                for a, b in edges: deg[a] += 1; deg[b] += 1
                if max(deg) <= q / 2:
                    w = (1 - wa) / q
                    b1 = norm / (wa * w) * max(rho ** (min(deg[a], deg[b]) - 2) / (q - min(deg[a], deg[b])) if rho <= 1 else
                                               min(rho ** (deg[a] - 2) / (q - deg[a]), rho ** (deg[b] - 2) / (q - deg[b])) for a, b in edges)
                    cnt += 1; worstratio = max(worstratio, c / b1)
                    if c > b1 + 1e-12: viol += 1
            print("UNI q=%d wa=%.1f rho=%.1f: %d vertices: max C_P = %.3f; degree <= q/2: %d graphs, violations of first bound %d, max C_P/bound %.3f"
                  % (q, wa, rho, nv, best, cnt, viol, worstratio))
    # rho > 1: second inequality rho^(d-2) <= max(1, 1/rho) fails for d >= 3
    q, wa, rho = 6, 0.3, 2.0
    star = [(0, 1), (0, 2), (0, 3)]
    c, norm = CP(4, star, q, wa, rho)
    print("UNI rho=2 (outside SPW range), star K_{1,3}, q=6: C_P = %.3f, second bound 2 max(1,1/rho)/(wa(1-wa)) = %.3f, first bound = %.3f"
          % (c, 2 * max(1, 1 / rho) / (wa * (1 - wa)), norm / (wa * (1 - wa) / q) * min(rho ** (3 - 2) / (q - 3), rho ** (1 - 2) / (q - 1))))

# ---------------------------------------------------------------- DOM
def dom(trials=1500, seed=2):
    rnd = random.Random(seed)
    worst = 0.0; viol = 0; cnt = 0; over = 0.0
    for _ in range(trials):
        q = rnd.choice([3, 4, 5, 6]); wa = rnd.choice([0.1, 0.3, 0.5]); p = rnd.choice([0.5, 0.7, 0.9]); eps = p * rnd.choice([0.2, 0.5, 0.8])
        lab, w, _ = spw(q, wa, 1.0)
        def dens(x, y):
            if x == y: return 0.0
            return eps if (x == 0 or y == 0) else p
        r = rnd.randint(1, 4)
        # vertices: 0 = v (label 0), 1 = u, extras 2..r+1 ; no edge vu
        cand = [(a, b) for a, b in itertools.combinations(range(r + 2), 2) if (a, b) != (0, 1)]
        edges = [e for e in cand if rnd.random() < 0.5]
        du = sum(1 for a, b in edges if a == 1 or b == 1)
        if du == 0: continue
        def t(lu):
            tot = 0.0
            for sig in itertools.product(lab, repeat=r):
                full = (0, lu) + sig; wt = 1.0
                for x in sig: wt *= w[x]
                for a, b in edges:
                    wt *= dens(full[a], full[b])
                    if wt == 0.0: break
                tot += wt
            return tot
        tp, th = t(0), t(1)
        if du <= q / 2:
            cnt += 1
            bound = (eps / p) ** du * q / (q - du)
            if th == 0:
                if tp > 0: viol += 1
                continue
            if tp / th > bound + 1e-12: viol += 1
            worst = max(worst, (tp / th) / bound)
        elif th > 0: over = max(over, tp / th)
        elif tp > 0: over = float('inf')
    print("DOM: %d rooted patterns with d_u <= q/2: violations %d, max (ratio/bound) %.3f; max planted/host ratio seen with d_u > q/2: %s" % (cnt, viol, worst, over))
    print("DOM remark: K_r count ratio (eps/p)^r q/(q-r) at eps = p/2, q = 2, r = 1 equals", 0.5 * 2 / 1, "(not < 1: needs q >= 3 or eps < p/2)")

# ---------------------------------------------------------------- GRAM
def gram():
    # parts a, b, c ; p_ac = 1, p_bc = 1, p_ab = 0 ; weights 1/3
    Pm = {('a', 'c'): 1.0, ('b', 'c'): 1.0, ('a', 'b'): 0.0}
    def p(x, y): return 0.0 if x == y else Pm.get((x, y), Pm.get((y, x)))
    w = {'a': 1 / 3, 'b': 1 / 3, 'c': 1 / 3}
    G = lambda x, y: sum(w[d] * p(x, d) * p(y, d) for d in 'abc')
    print("GRAM (b) as stated: mu = delta_b satisfies sum_b mu_b p_bd >= p_ad for d = a, b, c:",
          all(p('b', d) >= p('a', d) for d in 'abc'))
    print("   but host edges at v in a go only to part c: within-a codegree G_aa = %.3f > G_ac = %.3f (test fires on the planted pair only)" % (G('a', 'a'), G('a', 'c')))
    print("   with mu restricted to parts b with p_ab > 0 (here only c): p_cd >= p_ad fails at d = c:", p('c', 'c') >= p('a', 'c'))

# ---------------------------------------------------------------- SF
def sf():
    # giant-part witness, iid labels: giant weight alpha, q small parts of weight x each, density p
    alpha, q, p = 0.5, 8, 0.5
    x = (1 - alpha) / q; labs = [0] + list(range(1, q + 1)); w = [alpha] + [x] * q
    h = 1 - alpha ** 2 - q * x * x
    def s(l): return p * (1 - w[l])            # a star edge at a vertex of label l is present
    for r in (1, 5, 10, 20, 40):
        # g = x_ab OR OR_l x_{a y_l} OR OR_l x_{b y'_l}
        Gab = alpha ** 2 * (1 - s(0)) ** (2 * r)
        Hab = sum(w[la] * w[lb] * (1 - s(la)) ** r * (1 - s(lb)) ** r for la in labs for lb in labs if la != lb)
        # direction a y_1 (2r such directions by symmetry)
        Gs = 0.0; Hs = 0.0
        for la in labs:
            for lb in labs:
                rest = (1 - (p if la != lb else 0)) * (1 - s(la)) ** (r - 1) * (1 - s(lb)) ** r
                if la == 0: Gs += w[la] * w[lb] * alpha * rest          # y giant too
                Hs += w[la] * w[lb] * (1 - w[la]) * rest                 # y in another part
        Gsum = Gab + 2 * r * Gs; Hsum = Hab + 2 * r * Hs
        print("SF double star r=%2d: direction ab alone: (G/alpha^2)/(H/h) = %10.3f ; all directions: %6.3f"
              % (r, (Gab / alpha ** 2) / (Hab / h), (Gsum / alpha ** 2) / (Hsum / h)))

if __name__ == "__main__":
    m = sys.argv[1] if len(sys.argv) > 1 else "all"
    for name, f in (("jh", jh), ("uni", uni), ("dom", dom), ("gram", gram), ("sf", sf)):
        if m in (name, "all"): f()
