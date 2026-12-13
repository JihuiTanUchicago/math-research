#!/usr/bin/env python3
"""Audit run 193: MILESTONE_B_FILTERS_CLAUDE.md Sections 105 to 107 (rounds 1245 to 1247), independent of
experiments/s41/r1245*, r1246*, r1247* (which need mpmath / numpy).  Standard library only.
  R2 = |phi''| q(1-q) / (phi' sqrt(M (1 + log^+(M / phi'^2))))        (C1243'')
  R3 = |phi''| q(1-q) / (sqrt(M) phi' sqrt(log(e M / phi')))           (Theorem PL1)
Modes:
  exh levels.txt [G]   every level-count vector of audit_r1244_levels.c (all monotone functions, M <= 6)
  thr                  all thresholds [Bin(M, q) >= theta] in closed form (no cancellation): C1243' and C1243''
  and                  AND of M bits, sup over q, and the limit (1 - q)/sqrt(2 log(1/q))
  dnf                  random monotone DNFs / CNFs, exact level counts over 2^M points (M = 12, 14, 16)"""
import sys, math, random

def derivs(M, a, q):
    r = 1 - q; d1 = d2 = 0.0
    for w, c in enumerate(a):
        if not c: continue
        u = M - w
        t1 = (w * q ** (w - 1) * r ** u if w else 0.0) - (u * q ** w * r ** (u - 1) if u else 0.0)
        t2 = ((w * (w - 1) * q ** (w - 2) * r ** u if w > 1 else 0.0) - (2 * w * u * q ** (w - 1) * r ** (u - 1) if w and u else 0.0)
              + (u * (u - 1) * q ** w * r ** (u - 2) if u > 1 else 0.0))
        d1 += c * t1; d2 += c * t2
    return d1, d2

def ratios(M, d1, d2, q):
    num = abs(d2) * q * (1 - q) / d1
    R2 = num / math.sqrt(M * (1 + max(0.0, math.log(M) - 2 * math.log(d1))))
    R3 = num / math.sqrt(M * (1 + math.log(M) - math.log(d1)))
    return R2, R3

def exh(path, G):
    qs = [(i + 1) / (G + 1) for i in range(G)]; b2 = {}; b3 = {}
    for line in open(path):
        t = list(map(int, line.split())); M, a = t[0], t[1:]
        if sum(a) in (0, 2 ** M): continue
        for q in qs:
            d1, d2 = derivs(M, a, q)
            if d1 <= 1e-300: continue
            R2, R3 = ratios(M, d1, d2, q)
            if R2 > b2.get(M, (0,))[0]: b2[M] = (R2, q, a)
            if R3 > b3.get(M, (0,))[0]: b3[M] = (R3, q, a)
    for M in sorted(b2):
        print("M = %d: C1243'' max %.4f at q = %.4f, levels %s ; PL1 ratio max %.4f at q = %.4f, levels %s" % (M, *b2[M], *b3[M]))

def thr_ratio(M, th, q):
    """closed forms: phi' = M b(th-1; M-1, q), phi''/phi' = (th-1)/q - (M-th)/(1-q)"""
    l1 = (math.log(M) + math.lgamma(M) - math.lgamma(th) - math.lgamma(M - th + 1)
          + (th - 1) * math.log(q) + (M - th) * math.log(1 - q))
    num = abs((th - 1) * (1 - q) - (M - th) * q)
    Rp = num / math.sqrt(M * (1 + max(0.0, -l1)))                       # C1243'
    R2 = num / math.sqrt(M * (1 + max(0.0, math.log(M) - 2 * l1)))      # C1243''
    return Rp, R2

def thr():
    for M, step in ((100, 1), (400, 1), (1600, 16), (6400, 64), (25600, 256), (102400, 1024)):
        bp = (0,); b2 = (0,)
        for th in range(1, M + 1, step):
            for i in range(1, 1000):
                q = i / 1000
                Rp, R2 = thr_ratio(M, th, q)
                if Rp > bp[0]: bp = (Rp, th, q)
                if R2 > b2[0]: b2 = (R2, th, q)
        c = max(thr_ratio(M, M // 2, i / 1000)[0] for i in range(1, 1000))
        print("thresholds M = %6d (theta step %4d): C1243' max %.4f (theta %d, q %.3f), at theta = M/2: %.4f ; C1243'' max %.4f (theta %d, q %.3f)"
              % (M, step, *bp, c, *b2))
    print("quoted points: M=100 theta=50: C1243' %.4f, C1243'' %.4f ; M=400 theta=200: C1243' %.4f ; M=400 theta=300: C1243'' %.4f ; theta=100: %.5f"
          % (max(thr_ratio(100, 50, i / 1000)[0] for i in range(1, 1000)), max(thr_ratio(100, 50, i / 1000)[1] for i in range(1, 1000)),
             max(thr_ratio(400, 200, i / 1000)[0] for i in range(1, 1000)), max(thr_ratio(400, 300, i / 10000)[1] for i in range(1, 10000)),
             max(thr_ratio(400, 100, i / 10000)[1] for i in range(1, 10000))))

def and_():
    for M in (6, 12, 20, 100, 10 ** 4, 10 ** 6):
        best = max((thr_ratio(M, M, i / 2000)[1], i / 2000) for i in range(1, 2000))
        print("AND of %7d bits: C1243'' sup over q = %.4f at q = %.3f" % (M, *best))
    print("limit sup_q (1-q)/sqrt(2 log(1/q)) = %.4f at q = %.3f" % max(((1 - i / 2000) / math.sqrt(2 * math.log(2000 / i)), i / 2000) for i in range(1, 2000)))

def dnf():
    rng = random.Random(193)
    qs = [i / 50 for i in range(1, 50)]
    for M, cnt in ((12, 150), (14, 60), (16, 20)):
        full = (1 << M) - 1; best = (0,); pc = [bin(x).count("1") for x in range(1 << M)]
        for trial in range(cnt):
            terms = []
            for _ in range(rng.randint(1, 3 * M)):
                w = rng.randint(1, max(1, M // 2)); t = 0
                for b in rng.sample(range(M), w): t |= 1 << b
                terms.append(t)
            terms = [t for t in set(terms) if not any(s != t and s & t == s for s in terms)]
            cnf = trial % 2
            a = [0] * (M + 1)
            for x in range(1 << M):
                if cnf:   # dual: g(x) = AND over clauses (x meets clause)
                    v = all(x & t for t in terms)
                else:
                    v = any(x & t == t for t in terms)
                if v: a[pc[x]] += 1
            if sum(a) in (0, 1 << M): continue
            for q in qs:
                d1, d2 = derivs(M, a, q)
                if d1 <= 1e-300: continue
                R2, R3 = ratios(M, d1, d2, q)
                if R2 > best[0]: best = (R2, q, "CNF" if cnf else "DNF", len(terms), min(bin(t).count("1") for t in terms))
        print("random monotone DNF/CNF, M = %d (%d functions): worst C1243'' ratio %.4f at q = %.2f (%s, %d terms, least width %d)" % (M, cnt, *best))

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "exh": exh(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 4001)
    elif mode == "thr": thr()
    elif mode == "and": and_()
    elif mode == "dnf": dnf()
