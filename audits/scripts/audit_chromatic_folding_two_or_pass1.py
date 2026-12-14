#!/usr/bin/env python3
"""Second AI audit, run 236: proofs/HARDNESS_MAGNIFICATION_CHROMATIC_FOLDING_TWO_OR_TRADEOFF_CHATGPT.md
(ChatGPT round 40).  Python 3 standard library only.
T1 Section 2: the folded circuit (row/column ORs, count tests, first/last, H_G) equals f_G on the whole cube
T1b one-hot decoder tree: exact on one-hot vectors, gate count O(b)
T2 Section 3: decoder exists  <=>  (i), (ii), random two-partition synopses; E2: all pairs of partitions, n <= 5
T3 Section 4 lower bound: number of weight-three inputs with the synopsis of a weight-two input
T4 Section 4 upper bound: exact acceptance probabilities for w = 0..5 on the B x B grid
T5 Section 5: XOR / NOR restrictions for the family with four universal vertices
"""
import random, itertools, math
from itertools import combinations
from fractions import Fraction
rnd = random.Random(236040)

def greedy_coloring(n, E):
    col = {}
    for v in range(n):
        used = {col[u] for u in range(v) if (u, v) in E}
        c = 0
        while c in used: c += 1
        col[v] = c
    return col

def layout(n, col):
    classes = sorted(set(col.values())); cell = {}; rowclass = []; colclass = []
    for a in classes:
        vs = [v for v in range(n) if col[v] == a]; s = math.isqrt(len(vs) - 1) + 1 if len(vs) > 1 else 1
        while s * s < len(vs): s += 1
        r0, c0 = len(rowclass), len(colclass)
        slots = [(i, j) for i in range(s) for j in range(s)]; rnd.shuffle(slots)   # any injective assignment
        for v, (i, j) in zip(vs, slots): cell[v] = (r0 + i, c0 + j)
        rowclass += [a] * s; colclass += [a] * s
    return cell, rowclass, colclass

def T1():
    tot = 0; ok = True; maxb = 0
    for trial in range(60):
        n = rnd.randint(2, 12); p = rnd.choice((.2, .5, .8))
        E = {(i, j) for i, j in combinations(range(n), 2) if rnd.random() < p}
        col = greedy_coloring(n, E)
        if trial % 4 == 0:      # a wasteful proper colouring: all colours distinct
            col = {v: v for v in range(n)}
        cell, rc, cc = layout(n, col); inv = {c: v for v, c in cell.items()}
        R, C = len(rc), len(cc); q = len(set(col.values()))
        assert R + C <= 2 * math.sqrt(n * q) + 2 * q + 1e-9
        def HG(r1, r2, c1, c2):
            if not (r1 < r2 and c1 < c2): return 0
            if rc[r1] != cc[c1] or rc[r2] != cc[c2] or rc[r1] == rc[r2]: return 0
            if (r1, c1) not in inv or (r2, c2) not in inv: return 0
            u, v = sorted((inv[(r1, c1)], inv[(r2, c2)]))
            return int((u, v) in E)
        for x in range(1 << n):
            rows = [0] * R; cols = [0] * C
            for v in range(n):
                if (x >> v) & 1: rows[cell[v][0]] = 1; cols[cell[v][1]] = 1
            if sum(rows) == 2 and sum(cols) == 2:
                r1 = rows.index(1); r2 = R - 1 - rows[::-1].index(1)
                c1 = cols.index(1); c2 = C - 1 - cols[::-1].index(1)
                out = HG(r1, r2, c1, c2)
            else: out = 0
            sup = [v for v in range(n) if (x >> v) & 1]
            f = int(len(sup) == 2 and (sup[0], sup[1]) in E)
            ok &= (out == f); tot += 1
    print("T1 folded circuit = f_G on the whole cube: 60 graphs (n <= 12), %d inputs:" % tot, ok)
    # decoder tree
    def decode(flags):
        """returns (presence, index bits low..high, gates) for a power-of-two vector"""
        if len(flags) == 1: return flags[0], [], 0
        h = len(flags) // 2
        pl, bl, gl = decode(flags[:h]); pr, br, gr = decode(flags[h:])
        bits = [x | y for x, y in zip(bl, br)] + [pr]
        return pl | pr, bits, gl + gr + 1 + len(bl)
    ok = True; ratios = []
    for k in range(1, 11):
        b = 1 << k
        for pos in range(b):
            fl = [0] * b; fl[pos] = 1
            p, bits, g = decode(fl)
            ok &= (p == 1 and sum(bit << i for i, bit in enumerate(bits)) == pos)
        ratios.append(round(g / b, 3))
    print("T1b one-hot decoder exact for b = 2..1024:", ok, "; gates / b =", ratios)

def synopsis(x, part):   # part: list of (binL, binR) per coordinate
    return (frozenset(part[i][0] for i in x), frozenset(part[i][1] for i in x))

def T2():
    ok = True; npos = nneg = 0
    for _ in range(400):
        n = rnd.randint(2, 8); bl = rnd.randint(1, 4); br = rnd.randint(1, 4)
        part = [(rnd.randrange(bl), rnd.randrange(br)) for _ in range(n)]
        E = {e for e in combinations(range(n), 2) if rnd.random() < rnd.choice((.15, .5))}
        fib = {}
        for x in range(1 << n):
            sup = tuple(i for i in range(n) if (x >> i) & 1)
            fib.setdefault(synopsis(sup, part), set()).add(int(len(sup) == 2 and sup in E))
        decodable = all(len(v) == 1 for v in fib.values())
        cond = True
        for (i, j) in E:
            if part[i] == part[j]: cond = False
            Ls = {part[i][0], part[j][0]}; Rs = {part[i][1], part[j][1]}
            if sum(1 for k in range(n) if part[k][0] in Ls and part[k][1] in Rs) != 2: cond = False
        ok &= (decodable == cond); npos += decodable; nneg += not decodable
    print("T2a Proposition of Section 3: 400 random instances (decodable %d, not %d), criterion agrees:" % (npos, nneg), ok)
    def partitions(n):
        def rec(i, blocks):
            if i == n: yield list(blocks); return
            for k in range(max(blocks, default=-1) + 2):
                yield from rec(i + 1, blocks + [k])
        yield from rec(0, [])
    for n in range(2, 6):
        P = list(partitions(n)); best = None; cnt = 0; okn = True
        for p1 in P:
            for p2 in P:
                part = list(zip(p1, p2)); fib = {}
                for x in range(1 << n):
                    sup = tuple(i for i in range(n) if (x >> i) & 1)
                    fib.setdefault(synopsis(sup, part), set()).add(int(len(sup) == 2))
                if all(len(v) == 1 for v in fib.values()):
                    cnt += 1; b = len(set(p1)) + len(set(p2)); best = b if best is None else min(best, b)
                    # star forest test: simple and every edge has an endpoint of degree one
                    degL = {}; degR = {}
                    for a, c in part: degL[a] = degL.get(a, 0) + 1; degR[c] = degR.get(c, 0) + 1
                    okn &= len(set(part)) == n and all(degL[a] == 1 or degR[c] == 1 for a, c in part)
                    ncomp = b - n
                    okn &= ncomp >= 1
        print("T2b E2, n = %d: %d of %d pairs of partitions are decodable; all are star forests with b = n + #components: %s;"
              " minimum number of bins %d (= n + 1: %s)" % (n, cnt, len(P) ** 2, okn, best, best == n + 1))

def T3():
    worst = None; ok = True
    for trial in range(300):
        b = rnd.randint(2, 6); n = rnd.randint(8 * b, 12 * b)
        bl = rnd.randint(1, b - 1); br = b - bl
        style = trial % 3
        if style == 0: part = [(rnd.randrange(bl), rnd.randrange(br)) for _ in range(n)]
        elif style == 1: part = [(i % bl, (i // bl) % br) for i in range(n)]            # balanced
        else: part = [(min(int(rnd.expovariate(1.0)), bl - 1), rnd.randrange(br)) for _ in range(n)]  # skewed
        syn2 = {synopsis(s, part) for s in combinations(range(n), 2)}
        bad = sum(1 for s in combinations(range(n), 3) if synopsis(s, part) in syn2)
        d = n / (2 * b)
        lb_count = (n / 2) * (d - 1) * (d - 2) / 6
        frac = bad / math.comb(n, 3)
        ok &= bad >= lb_count and frac >= 1 / (32 * b * b)
        r = frac * b * b
        if worst is None or r < worst[0]: worst = (r, n, b, style)
    print("T3 lower bound of Section 4: 300 synopses (b <= 6, 8b <= n <= 12b): count >= (n/2)(d-1)(d-2)/6 and fraction"
          " >= 1/(32 b^2):", ok, "; smallest fraction * b^2 seen = %.3f (n=%d, b=%d, style %d); bound 1/32 = 0.031" % worst)

def T4():
    for B in (2, 3, 4, 5):
        cells = [(i, j) for i in range(B) for j in range(B)]; line = []
        for w in range(0, 6):
            if w > B * B: continue
            acc = tot = 0
            for S in combinations(cells, w):
                tot += 1
                acc += (len({i for i, _ in S}), len({j for _, j in S})) in ((1, 2), (2, 1), (2, 2))
            p = Fraction(acc, tot)
            bound = None
            if w in (3, 4):
                num = math.comb(B, 2) ** 2 * math.perm(4, w); den = math.perm(B * B, w)
                bound = Fraction(num, den); assert p <= bound
            line.append("w=%d: %s%s" % (w, p, "" if bound is None else " (bound %s, B^2*p = %.2f)" % (bound, float(p) * B * B)))
        print("T4 B = %d:" % B, "; ".join(line))

def T5():
    ok = True; cnt = 0
    for half in (1, 2, 3, 4):
        n = 2 * half + 4; U = list(range(2 * half, n))
        E = {(i, j) for i in range(half) for j in range(half, 2 * half)}
        E |= {(i, u) for u in U for i in range(u)}
        f = lambda sup: int(len(sup) == 2 and tuple(sorted(sup)) in E)
        for i, j in combinations(range(n), 2):
            out = [u for u in U if u not in (i, j)]; a = out[0]; bb, cc = out[0], out[1]
            xor = [f({a} | ({i} if xi else set()) | ({j} if xj else set())) for xi in (0, 1) for xj in (0, 1)]
            nor = [f({bb, cc} | ({i} if xi else set()) | ({j} if xj else set())) for xi in (0, 1) for xj in (0, 1)]
            ok &= (xor == [0, 1, 1, 0] and nor == [1, 0, 0, 0]); cnt += 1
        col = greedy_coloring(n, E); assert len(set(col.values())) <= 6
    print("T5 family K_(h,h) + four universal vertices, h = 1..4: XOR and NOR restrictions for all %d pairs:" % cnt, ok)

if __name__ == "__main__":
    T1(); T2(); T3(); T4(); T5()
