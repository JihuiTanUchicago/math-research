#!/usr/bin/env python3
"""Audit run 353, row 26c-5zh pass 2. Lemma DEC (a) (R292), Section 79 of
proofs/MILESTONE_B_FILTERS_CLAUDE.md, tested exactly from its statement.

Product measure on m bits; groups E_g = arbitrary up-sets (OR of ANDs);
g ~ h iff they depend on a common bit; Lambda = sum Pr[E_g];
Delta = sum over ORDERED pairs g != h, g ~ h of Pr[E_g and E_h];
delta = Pr[no E_g]; ell = log(1/delta).
Checked: (RW)  delta <= exp(-Lambda^2 / (2 (Lambda + Delta)))   (form quoted in the note)
         (DEC) Lambda <= 2 ell + sqrt(2 ell Delta)
         (J)   delta <= exp(-Lambda^2 / (Lambda + Delta))        (classical constant; reported, not claimed)
Usage: python3 audit_routeB_r1220_dec_upsets_pass2.py [seed] [trials]
"""
import sys, math, random, itertools
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
trials = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
rnd = random.Random(seed)

def probs(m, ps):
    w = [1.0] * (1 << m)
    for x in range(1 << m):
        v = 1.0
        for i in range(m):
            v *= ps[i] if x >> i & 1 else 1 - ps[i]
        w[x] = v
    return w

def run(m, groups, ps):
    """groups: list of lists of term masks."""
    w = probs(m, ps)
    G = len(groups)
    ind = []
    for g in groups:
        ind.append([any(x & t == t for t in g) for x in range(1 << m)])
    sup = [0] * G
    for i, g in enumerate(groups):
        for t in g: sup[i] |= t
    P = [sum(w[x] for x in range(1 << m) if ind[i][x]) for i in range(G)]
    lam = sum(P)
    dl = 0.0
    for i in range(G):
        for j in range(G):
            if i != j and sup[i] & sup[j]:
                dl += sum(w[x] for x in range(1 << m) if ind[i][x] and ind[j][x])
    d = sum(w[x] for x in range(1 << m) if not any(ind[i][x] for i in range(G)))
    return lam, dl, d

def rand_instance():
    m = rnd.randint(4, 9)
    kind = rnd.random()
    ps = [rnd.choice([0.05, 0.1, 0.3, 0.5, 0.6, 0.9]) if kind < .5 else rnd.random() * .9 + .02 for _ in range(m)]
    G = rnd.randint(1, 7)
    groups = []
    for _ in range(G):
        nt = rnd.randint(1, 4)
        g = []
        for _ in range(nt):
            k = rnd.randint(1, min(4, m))
            t = 0
            for i in rnd.sample(range(m), k): t |= 1 << i
            g.append(t)
        groups.append(g)
    return m, groups, ps

viol_rw = viol_dec = viol_j = 0
worst_rw = worst_dec = -1e9; worst_j = -1e9; wj = None
n = 0
def check(m, groups, ps):
    global viol_rw, viol_dec, viol_j, worst_rw, worst_dec, worst_j, wj, n
    lam, dl, d = run(m, groups, ps)
    if d <= 0: return
    n += 1
    ell = -math.log(d)
    rw = math.log(d) + lam * lam / (2 * (lam + dl))       # must be <= 0
    dec = lam - (2 * ell + math.sqrt(2 * ell * dl))       # must be <= 0
    j = math.log(d) + lam * lam / (lam + dl)
    worst_rw = max(worst_rw, rw); worst_dec = max(worst_dec, dec)
    if j > worst_j: worst_j = j; wj = (m, groups, ps, lam, dl, d)
    if rw > 1e-12: viol_rw += 1
    if dec > 1e-12: viol_dec += 1
    if j > 1e-12: viol_j += 1

for _ in range(trials): check(*rand_instance())
# structured extremes: one big OR group; disjoint singletons; sunflowers; a group that is the OR of everything
for m in range(2, 10):
    for p in (0.05, 0.3, 0.5, 0.6, 0.9):
        ps = [p] * m
        check(m, [[1 << i] for i in range(m)], ps)                       # independent singletons
        check(m, [[1 << i for i in range(m)]], ps)                       # one OR group
        check(m, [[1 | 1 << i] for i in range(1, m)], ps)                # sunflower, separate groups
        check(m, [[1 | 1 << i for i in range(1, m)]], ps)                # sunflower as one group
        check(m, [[1 << i, 1 << ((i + 1) % m)] for i in range(m)], ps)   # overlapping OR groups (cycle)
        check(m, [[(1 << i) | (1 << ((i + 1) % m))] for i in range(m)], ps)  # cycle of edges
        check(m, [[1 << i for i in range(m)]] * 3, ps)                   # the same OR group three times
print("instances with delta > 0:", n)
print("violations of (RW) form quoted in the note:", viol_rw, " max of log delta + Lambda^2/(2(Lambda+Delta)) = %.6f" % worst_rw)
print("violations of Lemma DEC (a):", viol_dec, " max of Lambda - (2 ell + sqrt(2 ell Delta)) = %.6f" % worst_dec)
print("violations of the classical-constant form exp(-Lambda^2/(Lambda+Delta)):", viol_j, " max = %.6f" % worst_j)
if viol_j:
    m, groups, ps, lam, dl, d = wj
    print("  worst instance for the classical constant: m =", m, "groups =", groups, "ps =", [round(x, 3) for x in ps],
          "Lambda = %.4f Delta = %.4f delta = %.6f" % (lam, dl, d))
