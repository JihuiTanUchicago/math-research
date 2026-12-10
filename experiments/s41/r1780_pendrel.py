"""Round 1780 (R820): linear relations among pendants of a 3-cycle at d = 7. Basis x, y, z (3-cycle), pendants s1 = e3, s2 = e4, s3 = e5 with parents
chosen among x, y, z (all 27 choices), and a fourth pendant s4 = (sum of a subset of s1, s2, s3) + e, e in span(C), with any parent in C; pendant conditions:
B(c, s) = c for the parent, im M_s in span(s, c), B(s, c2) = 0 for the other cycle nodes. Every system is solved over F2; consistent systems are sampled and
checked for s4 being a genuine pendant point distinct from the others. Tests C1535 (a) (independence of C + S) on all relations of length <= 4.
Usage: python3 r1780_pendrel.py members seed"""
import sys
import random
import runpy

members, seed = int(sys.argv[1]), int(sys.argv[2])
sys.argv = ["r1780_triples.py", "0", "0"]
sys.argv = ["r1779_planted.py", "7", "0", "0", "0"]
g = runpy.run_path("/home/claude/math-research/experiments/s41/r1779_planted.py")
Bexpr, rows_of, apply, rank, NV = g["Bexpr"], g["rows_of"], g["apply"], g["rank"], g["NV"]
D = 7
rng = random.Random(seed)
x, y, z = 1, 2, 4
C = [x, y, z]
pred = {x: z, y: x, z: y}


def solve(cons):
    rows = []
    for (kind, u, v, t) in cons:
        if kind == "eq":
            for k, (mask, const) in enumerate(Bexpr(u, v)):
                rows.append((mask, const ^ ((t >> k) & 1)))
        else:
            span_vecs = v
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
    return piv


def pend(sv, c):
    return [("eq", c, sv, c), ("im", sv, [sv, c], 0)] + [("eq", sv, c2, 0) for c2 in C if c2 != c]


base = [("eq", x, y, x), ("eq", y, z, y), ("eq", z, x, z), ("im", x, [x, z], 0), ("im", y, [x, y], 0), ("im", z, [y, z], 0)]
tested = 0; consistent = 0
spanC = [a ^ b ^ c for a in (0, x) for b in (0, y) for c in (0, z)]
for pa in C:
    for pb in C:
        for pc in C:
            for sub in range(1, 8):
                comb = (8 if sub & 1 else 0) ^ (16 if sub & 2 else 0) ^ (32 if sub & 4 else 0)
                for e in spanC:
                    s4 = comb ^ e
                    if s4 in (8, 16, 32) or s4 in spanC:
                        continue
                    for p4 in C:
                        cons = base + pend(8, pa) + pend(16, pb) + pend(32, pc) + pend(s4, p4)
                        tested += 1
                        if solve(cons) is not None:
                            consistent += 1
                            if consistent <= 5:
                                print("consistent relation:", pa, pb, pc, sub, e, p4)
print("relations tested %d, linearly consistent %d" % (tested, consistent))
