#!/usr/bin/env python3
"""Audit run 72: MILESTONE_B_FILTERS Sections 49 to 56 (rounds 1190 to 1197).
modes: hd  : Lemma HD (R279) on random rooted patterns, exact rooted densities
       sp2 : point mass of Bin(h1,p)+Bin(h2,rho p), p uniform on [0,1], exact (Fractions);
             auditor bound min(1/k, 1/(rho(h-k))) and the constants of Lemma SP2 (R280)
       sup : the author's step (sup over the point inside the p-integral) fails
usage: python3 audit_r1190_r1197_spw.py hd|sp2|sup
"""
import sys, itertools, random, math
from fractions import Fraction as F
sys.dont_write_bytecode = True

def hd(trials=600, seed=5):
    rnd = random.Random(seed); worst = 0.0; n = 0; maxdu = 0
    for _ in range(trials):
        q = rnd.choice([3, 4, 5, 6]); r = rnd.randint(1, 5 if q <= 4 else 4)
        eps = rnd.choice([0.1, 0.25, 0.3, 0.5]); p = rnd.choice([0.5, 0.6, 0.7, 0.9])
        wa = rnd.choice([0.1, 0.3, 0.5]); w = (1 - wa) / q
        # vertices: 0 = v, 1 = u, 2.. = extras; vu not an edge
        V = r + 2; pairs = [(i, j) for i in range(V) for j in range(i + 1, V) if (i, j) != (0, 1)]
        E = [e for e in pairs if rnd.random() < rnd.choice([0.3, 0.6, 0.9])]
        deg = [0] * V
        for i, j in E: deg[i] += 1; deg[j] += 1
        Nu = [j for (i, j) in E if i == 1]
        if not Nu: continue
        # prune edges until every neighbour of u has degree <= q/2 (keep edges at u)
        ok = True
        for x in Nu:
            while deg[x] > q / 2:
                cand = [e for e in E if x in e and 1 not in e]
                if not cand: ok = False; break
                e = rnd.choice(cand); E.remove(e); deg[e[0]] -= 1; deg[e[1]] -= 1
            if not ok: break
        if not ok or any(deg[x] > q / 2 for x in Nu): continue
        def dens(a, b):
            if a == b: return 0.0
            return eps if 0 in (a, b) else p
        def t(lu):
            tot = 0.0
            for lab in itertools.product(range(q + 1), repeat=r):
                L = (0, lu) + lab; wt = 1.0
                for x in lab: wt *= wa if x == 0 else w
                for i, j in E:
                    wt *= dens(L[i], L[j])
                    if wt == 0.0: break
                tot += wt
            return tot
        tp, th = t(0), t(1); du = len(Nu)
        if th == 0:
            assert tp == 0; continue
        bound = (eps / (p * (1 - 2 / q))) ** du
        n += 1; maxdu = max(maxdu, du)
        worst = max(worst, (tp / th) / bound)
        assert tp <= bound * th * (1 + 1e-9), (q, r, E, eps, p, tp, th, bound)
    print("HD: %d patterns, max d_u %d, 0 violations, max (ratio/bound) = %.4f" % (n, maxdu, worst))

def polymul(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): c[i + j] += x * y
    return c
def pmf_polys(h1, h2, rho):
    """polys[k] = coefficients in p of Pr[Bin(h1,p)+Bin(h2,rho p) = k]"""
    polys = [[F(1)]]
    for c in [F(1)] * h1 + [rho] * h2:
        new = [[F(0)] for _ in range(len(polys) + 1)]
        for k, P in enumerate(polys):
            a = polymul(P, [F(1), -c]); b = polymul(P, [F(0), c])
            for tgt, add in ((k, a), (k + 1, b)):
                cur = new[tgt]; m = max(len(cur), len(add))
                new[tgt] = [(cur[i] if i < len(cur) else 0) + (add[i] if i < len(add) else 0) for i in range(m)]
        polys = new
    return polys
def integ(P): return sum(c / (i + 1) for i, c in enumerate(P))

def sp2():
    worstA = F(0); worst2 = F(0); worst1 = F(0); cases = 0; argw = None
    for rho in [F(1, 10), F(1, 4), F(1, 2), F(3, 4), F(9, 10), F(1)]:
        for h1 in range(0, 13):
            for h2 in range(0, 13):
                h = h1 + h2
                if h == 0: continue
                polys = pmf_polys(h1, h2, rho)
                for k in range(h + 1):
                    I = integ(polys[k]); cases += 1
                    b = min(F(1, k) if k else F(10**9), 1 / (rho * (h - k)) if k < h else F(10**9))
                    assert I <= b, (rho, h1, h2, k, I, b)
                    worstA = max(worstA, I / b)
                    r2 = I * rho * (h + 2) / 2          # author's intermediate constant 2/(rho (h+2))
                    r1 = I * rho * (h + 1)              # is 1/(rho (h+1)) true?
                    if r2 > worst2: worst2, argw = r2, (rho, h1, h2, k)
                    worst1 = max(worst1, r1)
    print("SP2: %d cases (rho, h1, h2 <= 12, k): auditor bound min(1/k, 1/(rho(h-k))) holds, max ratio %.4f" % (cases, worstA))
    print("     max of I*rho*(h+2)/2 = %.4f at %s (<= 1 means the stated constant 2/(rho(h+2)) holds on the grid)" % (worst2, argw))
    print("     max of I*rho*(h+1)   = %.4f" % worst1)

def sup():
    # int_0^1 max_j Pr[Bin(h,p) = j] dp versus 1/(h+1): the per-summand sup bound does not give 1/(h+1)
    for h in [4, 16, 64, 256]:
        N = 4000; s = 0.0
        for i in range(N):
            p = (i + 0.5) / N; j = min(h, int((h + 1) * p))
            s += math.exp(math.lgamma(h + 1) - math.lgamma(j + 1) - math.lgamma(h - j + 1) + j * math.log(p) + (h - j) * math.log(1 - p)) / N
        print("h = %4d: int max_j Pr[Bin(h,p)=j] dp = %.4f, 1/(h+1) = %.4f, ratio %.1f" % (h, s, 1 / (h + 1), s * (h + 1)))

if __name__ == "__main__":
    {"hd": hd, "sp2": sp2, "sup": sup}[sys.argv[1]]()
