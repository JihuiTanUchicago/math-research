#!/usr/bin/env python3
"""Audit run 198, third part (pass 32 on STATUS_ROUTE_B_CLAUDE.md, rounds 1405 to 1424).
Lemma FP (R463, Section 281 of proofs/MILESTONE_B_FILTERS_CLAUDE.md), parts (ii), (iii),
which run 104 had not rederived.
 A. table of (iii): rho(l) = sum_(a=2..l) C(l,a) [k]_a/[n]_a p^(-C(a,2)) at threshold
    density C(n,k) p^C(k,2) = 1, n = 2^bits, k = round(ln n); FULL sum over a (no truncation),
    logs of exact integers (no lgamma of huge arguments).
 B. where the pair term stops dominating (largest l with a = 2 dominant; full a-profile).
 C. exact check of the three bounds on small instances (all graphs on 5 vertices, k = 3,
    random families of triangles):  adv <= mu rho(l)  [PIV' + Harris],
    adv <= MIX (R439),  adv <= (1 + Delta/mu) mu rho(l)  [FP (ii) as stated].
Python 3 standard library.  About 10 s.
"""
import math, random, itertools
from fractions import Fraction

def lg_ff(x, a):            # ln [x]_a for exact integer x
    return sum(math.log(x - i) for i in range(a))

def setup(bits):
    n = 2 ** bits
    k = int(round(bits * math.log(2)))
    lnC = lg_ff(n, k) - math.lgamma(k + 1)
    lnp = -lnC / (k * (k - 1) / 2)
    return n, k, lnp

def terms(n, k, lnp, l):
    out = []
    lff_k = 0.0; lff_n = 0.0
    for a in range(0, l + 1):
        if a >= 2:
            t = (math.lgamma(l + 1) - math.lgamma(a + 1) - math.lgamma(l - a + 1)) + lff_k - lff_n - (a * (a - 1) / 2) * lnp
            out.append((a, t))
        if a < k:
            lff_k += math.log(k - a)
        else:
            lff_k = float("-inf")
        lff_n += math.log(n - a)
    return out

def logsum(ts):
    m = max(t for _, t in ts)
    return m + math.log(sum(math.exp(t - m) for _, t in ts))

def partA():
    print("A. table of Section 281 (iii), full sum over a")
    print("   bits  k    l    log10 p   log10 rho(l)  dominant a  exponent of n   pair term log10")
    for bits in (64, 256, 1024):
        n, k, lnp = setup(bits)
        for l in (int(round(k / 4)), k // 2, (3 * k) // 4 if bits != 256 else 133, ):
            ts = terms(n, k, lnp, l)
            s = logsum(ts)
            dom = max(ts, key=lambda x: x[1])[0]
            print("   %-5d %-4d %-4d %.3f    %.2f       %-3d         n^%.2f        %.2f" % (
                bits, k, l, lnp / math.log(10), s / math.log(10), dom, s / math.log(n), ts[0][1] / math.log(10)))

def partB():
    print("B. largest l for which the pair term dominates the full sum (and the sum is within a factor 2 of it)")
    for bits in (64, 256, 1024):
        n, k, lnp = setup(bits)
        last_dom = last_f2 = None
        for l in range(3, k + 1):
            ts = terms(n, k, lnp, l)
            s = logsum(ts)
            if max(ts, key=lambda x: x[1])[0] == 2: last_dom = l
            if s - ts[0][1] < math.log(2): last_f2 = l
        ts = terms(n, k, lnp, k)
        prof = [(a, t / math.log(10)) for a, t in ts if a in (2, 3, k // 4, k // 2, (3 * k) // 4, k - 2, k - 1, k)]
        print("   bits %d, k = %d: pair term dominant up to l = %d (%.3f k); sum <= 2 x pair term up to l = %d (%.3f k)" % (
            bits, k, last_dom, last_dom / k, last_f2, last_f2 / k))
        print("      log10 of the a-terms at l = k: " + ", ".join("a=%d: %.1f" % x for x in prof))

def partC():
    print("C. exact check on 5 vertices, k = 3, random triangle families (all 1024 graphs, all 10 planted sets)")
    n, k, l = 5, 3, 3
    pairs = list(itertools.combinations(range(n), 2)); idx = {pr: i for i, pr in enumerate(pairs)}
    tri = []
    for T in itertools.combinations(range(n), 3):
        m = 0
        for pr in itertools.combinations(T, 2): m |= 1 << idx[pr]
        tri.append(m)
    Ks = tri[:]          # planted 3-sets = triangles
    rnd = random.Random(1420)
    worst = [Fraction(0)] * 3
    viol = [0, 0, 0]; cases = 0
    for p in (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(7, 10)):
        wt = [p ** bin(g).count("1") * (1 - p) ** (10 - bin(g).count("1")) for g in range(1024)]
        w2 = Fraction(k * (k - 1), n * (n - 1)); w3 = Fraction(k * (k - 1) * (k - 2), n * (n - 1) * (n - 2))
        rho = 3 * w2 / p + w3 / p ** 3
        for rep in range(60):
            fam = rnd.sample(tri, rnd.randint(1, 10))
            A = [any(g & t == t for t in fam) for g in range(1024)]
            PX = sum(wt[g] for g in range(1024) if A[g])
            PY = sum(wt[g] for K in Ks for g in range(1024) if A[g | K]) / len(Ks)
            adv = PY - PX
            mu = len(fam) * p ** 3
            Delta = sum(p ** 5 for s in fam for t in fam if s != t and bin(s & t).count("1") == 1)
            b1 = mu * rho
            b2 = 3 * w2 * (1 - p) / p + (1 + Delta / mu) * w3 / p ** 3
            b3 = (1 + Delta / mu) * mu * rho
            cases += 1
            for j, b in enumerate((b1, b2, b3)):
                if adv > b: viol[j] += 1
                worst[j] = max(worst[j], adv / b)
    print("   %d cases; violations of [mu rho, MIX, (1 + Delta/mu) mu rho]: %s; max adv/bound: %s" % (
        cases, viol, ", ".join("%.3f" % float(x) for x in worst)))

if __name__ == "__main__":
    partA(); partB(); partC()
