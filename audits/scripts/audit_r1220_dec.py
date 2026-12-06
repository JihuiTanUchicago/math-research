#!/usr/bin/env python3
"""Audit run 75 (addendum): Lemma DEC (R292) part (a).  Brute-force test of the quoted Janson inequality for up-sets,
Pr[no E_g] <= exp(-Lambda^2 / (2 (Lambda + Delta))), Delta = sum over ORDERED pairs g != h sharing a coordinate of
Pr[E_g and E_h], and of the consequence Lambda <= 2 l + sqrt(2 l Delta), l = log(1/Pr[no E_g]), on random families of
monotone DNF events in {0,1}^n under a product measure.  Standard library only."""
import random, math, sys
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
worst = -1e9; worst2 = -1e9; cnt = 0
for trial in range(4000):
    n = random.randint(4, 9); p = [random.uniform(0.05, 0.9) for _ in range(n)]
    G = random.randint(1, 7); ev = []
    for g in range(G):
        terms = []
        for _ in range(random.randint(1, 3)):
            t = 0
            for i in random.sample(range(n), random.randint(1, min(3, n))): t |= 1 << i
            terms.append(t)
        ev.append(terms)
    sup = [0] * G
    for g in range(G):
        for t in ev[g]: sup[g] |= t
    pr = [0.0] * G; pp = [[0.0] * G for _ in range(G)]; none = 0.0
    for x in range(1 << n):
        w = 1.0
        for i in range(n): w *= p[i] if (x >> i) & 1 else 1 - p[i]
        on = [any((x & t) == t for t in ev[g]) for g in range(G)]
        if not any(on): none += w
        for g in range(G):
            if on[g]:
                pr[g] += w
                for h in range(G):
                    if on[h] and h != g and (sup[g] & sup[h]): pp[g][h] += w
    Lam = sum(pr); Del = sum(sum(r) for r in pp)
    if none <= 0: continue
    cnt += 1
    worst = max(worst, math.log(none) + Lam * Lam / (2 * (Lam + Del)))        # must be <= 0
    l = -math.log(none)
    worst2 = max(worst2, Lam - (2 * l + math.sqrt(2 * l * Del)))               # must be <= 0
print(f"{cnt} random families: max of log Pr[none] + Lambda^2/(2(Lambda+Delta)) = {worst:.4f} (<= 0 required); "
      f"max of Lambda - 2 l - sqrt(2 l Delta) = {worst2:.4f} (<= 0 required)")
