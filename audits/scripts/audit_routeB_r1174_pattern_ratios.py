#!/usr/bin/env python3
"""Audit run 190: Lemma PC of proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 33 (round 1174), not re-run in audit
run 69. Exact first-order ratios C_P = E[copies of P created by a giant-internal pair] / (uniform average over
host pairs of E[copies of P created by that pair]) on the giant-part witness, computed from the definition by
summing edge probabilities over all placements (no sampling; experiments/s41/r1174_pattern_ratios.py not read).
Copies are subgraph copies containing the new pair; every other edge of the copy must be a host pair, present
with probability p. Standard library only."""
import itertools

def parts(m, k, alpha):
    g = round(alpha * m)
    rest = m - g
    q, r = divmod(rest, k - 2)
    sizes = [g] + [q + (1 if i < r else 0) for i in range(k - 2)]
    lab = []
    for i, s in enumerate(sizes): lab += [i] * s
    return lab

def created(lab, u, v, p):
    m = len(lab)
    h = lambda a, b: lab[a] != lab[b]            # host pair
    others = [a for a in range(m) if a != u and a != v]
    Nu = [a for a in others if h(u, a)]; Nv = [a for a in others if h(v, a)]
    common = [a for a in others if h(u, a) and h(v, a)]
    p3 = (len(Nu) + len(Nv)) * p
    k13 = (len(Nu) * (len(Nu) - 1) // 2 + len(Nv) * (len(Nv) - 1) // 2) * p * p
    tri = len(common) * p * p
    c4 = sum(1 for a in Nu for b in Nv if a != b and h(a, b)) * p ** 3
    # diamond = two triangles sharing an edge. uv shared: two common neighbours. uv outer: shared edge ua (or va),
    # a a common neighbour, fourth vertex b adjacent to u and a (or to v and a), b != v (resp. u).
    dia = len(common) * (len(common) - 1) // 2 * p ** 4
    for a in common:
        dia += sum(1 for b in others if b != a and h(u, b) and h(a, b)) * p ** 4
        dia += sum(1 for b in others if b != a and h(v, b) and h(a, b)) * p ** 4
    return dict(P3=p3, triangle=tri, C4=c4, diamond=dia, K13=k13)

def ratios(m, k, alpha, p):
    lab = parts(m, k, alpha)
    # representatives by part-type; weights = number of pairs of that type
    first = {}
    for a, l in enumerate(lab): first.setdefault(l, []).append(a)
    G = created(lab, first[0][0], first[0][1], p)
    tot = {key: 0.0 for key in G}; nh = 0
    for i, j in itertools.combinations(sorted(first), 2):
        w = len(first[i]) * len(first[j])
        c = created(lab, first[i][0], first[j][0], p)
        nh += w
        for key in c: tot[key] += w * c[key]
    return {key: G[key] / (tot[key] / nh) for key in G}

reported = {(100, 6, 0.5): (0.68, 1.04, 0.47, 0.78, 0.44), (100, 8, 0.5): (0.66, 0.95, 0.47, 0.69, 0.41),
            (150, 6, 0.6): (0.58, 1.02, 0.36, 0.65, 0.30)}
for (m, k, alpha), rep in reported.items():
    r = ratios(m, k, alpha, 0.6)
    print("m = %d, k = %d, alpha = %.1f, p = 0.6" % (m, k, alpha))
    for key, x in zip(("P3", "triangle", "C4", "diamond", "K13"), rep):
        print("   %-8s exact first-order ratio %.3f   reported (Monte Carlo) %.2f   difference %+.3f" % (key, r[key], x, r[key] - x))
