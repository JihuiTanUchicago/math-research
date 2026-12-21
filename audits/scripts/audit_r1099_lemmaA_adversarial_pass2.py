#!/usr/bin/env python3
"""Audit run 335: adversarial test of Lemma A / Lemma A' of proofs/CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md (Section 9, 10).
Exact value of  p(v) = max over theta of Pr_R[g|R non-constant]  for g = [v.a >= theta], integer weights v >= 0
(signs do not matter: replace a_j by 1 - a_j), k = 1 or 2 blocks of length L, then random search + hill climbing
over the weight multisets to make p large.  Compared with the bounds 3k(k+1)/sqrt(L) (Lemma A) and
sum_i 3(k+1) sqrt(f_i)/L (Lemma A').  Kronecker substitution with Python integers; standard library only.
Usage: python3 audit_r1099_lemmaA_adversarial_pass2.py [seconds per configuration, default 20]
"""
import sys, random, time, math
from fractions import Fraction
random.seed(3351)


def poly(counts, B):
    """prod over weights w of (1 + t^w)^counts[w], t = 2^B"""
    P = 1
    for w, c in enumerate(counts):
        if c:
            P *= pow(1 + (1 << (B * w)), c)
    return P


def coeffs(P, B, n):
    mask = (1 << B) - 1
    return [(P >> (B * i)) & mask for i in range(n)]


def pval(blocks):
    """blocks: list of count vectors (counts[w] = number of variables of weight w in the block). exact max_theta Pr."""
    k = len(blocks)
    L = sum(blocks[0])
    Wm = len(blocks[0]) - 1
    tot = k * L * Wm + 2
    B = k * L + 8
    full = [poly(c, B) for c in blocks]
    best = None
    acc = [0] * (tot + 2 * k * Wm + 4)   # acc[theta] = sum over J of weight(J) * #{fixed : nonconstant}
    def rec(i, P, mult, D):
        if i == k:
            if D == 0 or mult == 0:
                return
            co = coeffs(P, B, tot)
            pre = [0]
            for c in co:
                pre.append(pre[-1] + c)
            # nonconstant iff theta - D <= S <= theta - 1
            for theta in range(1, tot + D):
                lo, hi = max(theta - D, 0), min(theta - 1, tot - 1)
                if lo <= hi:
                    acc[theta] += mult * (pre[hi + 1] - pre[lo])
            return
        for w, c in enumerate(blocks[i]):
            if c:
                Q, r = divmod(full[i], 1 + (1 << (B * w)))
                assert r == 0
                rec(i + 1, P * Q, mult * c, D + w)
    rec(0, 1, 1, 0)
    return Fraction(max(acc), L ** k * 2 ** (k * (L - 1)))


def brute(blocks_w):
    """independent brute force for tiny cases: blocks_w = list of weight lists"""
    import itertools
    k = len(blocks_w); L = len(blocks_w[0])
    best = 0
    tot = sum(map(sum, blocks_w))
    for theta in range(0, tot + 2):
        cnt = 0
        for J in itertools.product(range(L), repeat=k):
            fixed = [w for i in range(k) for j, w in enumerate(blocks_w[i]) if j != J[i]]
            live = [blocks_w[i][J[i]] for i in range(k)]
            for bits in itertools.product((0, 1), repeat=len(fixed)):
                S = sum(b * w for b, w in zip(bits, fixed))
                vals = {S + sum(z * w for z, w in zip(zz, live)) >= theta for zz in itertools.product((0, 1), repeat=k)}
                cnt += len(vals) == 2
        best = max(best, Fraction(cnt, L ** k * 2 ** (k * (L - 1))))
    return best


def to_counts(ws, Wm):
    c = [0] * (Wm + 1)
    for w in ws:
        c[w] += 1
    return c


if __name__ == "__main__":
    budget = float(sys.argv[1]) if len(sys.argv) > 1 else 20.0
    # self-test against brute force
    bad = 0
    for _ in range(40):
        k = random.choice((1, 2)); L = random.choice((2, 3, 4)) if k == 2 else random.choice((2, 3, 4, 5, 6))
        Wm = 3
        bw = [[random.randint(0, Wm) for _ in range(L)] for _ in range(k)]
        if pval([to_counts(b, Wm) for b in bw]) != brute(bw):
            bad += 1
    print("self-test of the exact evaluation against brute force: 40 cases, disagreements %d" % bad)
    for k, L, Wm in ((1, 49, 6), (1, 100, 6), (1, 225, 4), (2, 36, 3), (2, 100, 2), (2, 400, 1)):
        t0 = time.time()
        bound = 3 * k * (k + 1) / math.sqrt(L)
        def boundA1(bl):
            return sum(3 * (k + 1) * math.sqrt(L - c[0]) / L for c in bl)
        best = (-1, None)
        bestA1 = (-1, None)
        evals = 0
        def ev(bl):
            global evals
            evals += 1
            p = pval(bl)
            return p
        # start: equal weights
        cur = [to_counts([1] * L, Wm) for _ in range(k)]
        pc = ev(cur)
        best = (pc, [c[:] for c in cur])
        bestA1 = (float(pc) / boundA1(cur), [c[:] for c in cur])
        while time.time() - t0 < budget:
            if random.random() < 0.15:
                cur = [to_counts([random.choice(range(Wm + 1)) if random.random() < random.random() else 1 for _ in range(L)], Wm) for _ in range(k)]
                if all(c[0] == L for c in cur):
                    continue
                pc = ev(cur)
            else:
                new = [c[:] for c in cur]
                for _m in range(random.choice((1, 1, 2, 5, L // 4))):
                    i = random.randrange(k)
                    src = random.choice([w for w in range(Wm + 1) if new[i][w]])
                    dst = random.randrange(Wm + 1)
                    new[i][src] -= 1; new[i][dst] += 1
                if all(c[0] == L for c in new):
                    continue
                pn = ev(new)
                r_new = float(pn) / boundA1(new)
                if r_new > bestA1[0]:
                    bestA1 = (r_new, [c[:] for c in new])
                if pn >= pc:
                    cur, pc = new, pn
            if pc > best[0]:
                best = (pc, [c[:] for c in cur])
            r = float(pc) / boundA1(cur)
            if r > bestA1[0]:
                bestA1 = (r, [c[:] for c in cur])
        p = float(best[0])
        print("k=%d L=%d weights 0..%d evaluations=%d: largest p found %.5f  (Lemma A bound %.4f, ratio %.4f; p*sqrt(L)/k = %.4f) at counts %s" % (k, L, Wm, evals, p, bound, p / bound, p * math.sqrt(L) / k, best[1]))
        print("    largest p / (Lemma A' bound) found: %.4f at counts %s ; violations of either bound: %s" % (bestA1[0], bestA1[1], "NONE" if p <= bound and bestA1[0] <= 1 else "YES"))
        sys.stdout.flush()
