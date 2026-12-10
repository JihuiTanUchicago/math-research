"""Round 1780 (R820): all dependent triples in one planted shape at d = 8. Basis x, y, z (3-cycle), s = e3 pendant at x, w1 = e4, w2 = e5 level-2 children of s,
e6, e7 free. For every e in span(x, y, z, s) the third level-2 node w3 = w1 + w2 + e is planted as a child of s (B(s, w3) = s, im M_w3 in span(w3, s),
B(w3, C) = 0), and the linear system is solved; if consistent, members are sampled and the program records whether w1, w2, w3 are all selected level-2 nodes
(in R_2, annihilated by C, single arc from S, sum with s outside R_2). Also, with w3 = w1 + w2 + e planted as a child of a second pendant s2 = e6 at x
(B(s2, w3) = s2, im M_w3 in span(w3, s2), B(w3, C) = 0, B(w3, s) = 0) for every e in span(x, y, z, s, s2).
Usage: python3 r1780_triples.py members seed"""
import sys
import random
import runpy

members, seed = int(sys.argv[1]), int(sys.argv[2])
sys.argv = ["r1779_planted.py", "8", "0", "0", "0"]
g = runpy.run_path("/home/claude/math-research/experiments/s41/r1779_planted.py")
Bexpr, rows_of, apply, rank, NV = g["Bexpr"], g["rows_of"], g["apply"], g["rank"], g["NV"]
D = 8
rng = random.Random(seed)


def build(cons):
    rows = []

    def eq(u, v, target):
        for k, (mask, const) in enumerate(Bexpr(u, v)):
            rows.append((mask, const ^ ((target >> k) & 1)))

    def image_in(u, span_vecs):
        ann = [f for f in range(1, 1 << D) if all(bin(f & h).count("1") % 2 == 0 for h in span_vecs)]
        basis = []; pv = {}
        for f in ann:
            h0 = f
            while h0:
                h = h0.bit_length() - 1
                if h in pv:
                    h0 ^= pv[h]
                else:
                    pv[h] = h0; basis.append(f); break
        for j in range(D):
            ex = Bexpr(u, 1 << j)
            for f in basis:
                mask = 0; const = 0
                for k in range(D):
                    if (f >> k) & 1:
                        mask ^= ex[k][0]; const ^= ex[k][1]
                rows.append((mask, const))
    for c in cons:
        if c[0] == "eq":
            eq(c[1], c[2], c[3])
        else:
            image_in(c[1], c[2])
    piv = {}
    for mask, rhs in rows:
        while mask:
            h = mask.bit_length() - 1
            if h in piv:
                pm, pr = piv[h]; mask ^= pm; rhs ^= pr
            else:
                piv[h] = (mask, rhs); break
        if mask == 0 and rhs:
            return None
    keys = sorted(piv)
    for h in keys:
        pm, pr = piv[h]
        for h2 in keys:
            if h2 != h:
                m2, r2 = piv[h2]
                if (m2 >> h) & 1:
                    piv[h2] = (m2 ^ pm, r2 ^ pr)
    return piv, [v for v in range(NV) if v not in piv]


def sample(piv, free):
    val = 0
    for v in free:
        if rng.random() < 0.5:
            val |= 1 << v
    for h, (pm, pr) in piv.items():
        if pr ^ (bin(pm & val & ~(1 << h)).count("1") & 1):
            val |= 1 << h
    return val


x, y, z, s, w1, w2, s2 = 1, 2, 4, 8, 16, 32, 64
base = [("eq", x, y, x), ("eq", y, z, y), ("eq", z, x, z), ("im", x, [x, z]), ("im", y, [x, y]), ("im", z, [y, z]),
        ("eq", x, s, x), ("im", s, [s, x]), ("eq", s, y, 0), ("eq", s, z, 0)]
for w in (w1, w2):
    base += [("eq", s, w, s), ("im", w, [w, s])] + [("eq", w, c, 0) for c in (x, y, z)]


def span(vs):
    out = {0}
    for v in vs:
        out |= {a ^ v for a in out}
    return sorted(out)


def selected_level2(val, nodes, pars, Ssets):
    M = {u: rows_of(val, u) for u in range(1 << D)}
    R2 = {u for u in range(1, 1 << D) if rank(M[u]) <= 2}
    B = lambda a, b: apply(M[a], b)
    ok = []
    for w, p in zip(nodes, pars):
        good = w in R2 and p in R2 and all(B(w, c) == 0 for c in (x, y, z)) and (w ^ p) not in R2
        good = good and B(p, w) == p and all(q == p or B(q, w) != q for q in Ssets)
        ok.append(good)
    return ok, (s ^ x) in R2


res = {}
for e in span([x, y, z, s]):
    w3 = w1 ^ w2 ^ e
    cons = base + [("eq", s, w3, s), ("im", w3, [w3, s])] + [("eq", w3, c, 0) for c in (x, y, z)]
    sol = build(cons)
    if sol is None:
        res[("same parent", e)] = "inconsistent"; continue
    cnt = {}
    for m in range(members):
        ok, sx = selected_level2(sample(*sol), [w1, w2, w3], [s, s, s], [s])
        cnt[(tuple(ok), sx)] = cnt.get((tuple(ok), sx), 0) + 1
    res[("same parent", e)] = cnt
base2 = base + [("eq", x, s2, x), ("im", s2, [s2, x]), ("eq", s2, y, 0), ("eq", s2, z, 0)]
for e in span([x, y, z, s, s2]):
    w3 = w1 ^ w2 ^ e
    if w3 in (0, s, s2):
        continue
    cons = base2 + [("eq", s2, w3, s2), ("im", w3, [w3, s2]), ("eq", w3, s, 0)] + [("eq", w3, c, 0) for c in (x, y, z)]
    sol = build(cons)
    if sol is None:
        res[("parent s2", e)] = "inconsistent"; continue
    cnt = {}
    for m in range(members):
        ok, sx = selected_level2(sample(*sol), [w1, w2, w3], [s, s, s2], [s, s2])
        cnt[(tuple(ok), sx)] = cnt.get((tuple(ok), sx), 0) + 1
    res[("parent s2", e)] = cnt
allsel = 0; consistent = 0; inconsistent = 0
for k, v in res.items():
    if v == "inconsistent":
        inconsistent += 1
    else:
        consistent += 1
        for (ok, sx), c in v.items():
            if all(ok) and not sx:
                allsel += c
        print(k, v)
print("relations tested %d: inconsistent %d, consistent %d; members with all three selected level-2 nodes and s selected: %d" % (len(res), inconsistent, consistent, allsel))
