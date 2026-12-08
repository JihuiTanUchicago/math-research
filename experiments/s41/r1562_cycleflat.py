"""Round 1562: CYCLE-FLATTENING for the 4-clique parity (C1420/C1422).

Free variables: cross edges between L = A u B and R = C u D (|A|=|B|=|C|=|D|=m).
Degree-4 SPARSE-VDC: |bias_p|^4 <= E 2^(-rank M_(h1,h2)[S,S]/2); the (A x C, B x D)
block of M is
  F[(a,c),(b,d)] = [ac, bd in S] G_L[a,b] G_R[c,d] (U[a,d] V[b,c] + V[a,d] U[b,c]),
U = 1[. in h1], V = 1[. in h2], h1, h2 uniform subsets of S.
Part 1: exact check (m = 2) that the block of the second-derivative quadratic of the
quartic part equals F, by symbolic expansion over all h1, h2.
Part 2: sampled rank of F, deficiency = (#nonzero-capable rows) - rank, and E 2^(-rank/2).
"""
import itertools, random, math, sys

def rank_big(rows):
    rows = [r for r in rows if r]
    r = 0
    while rows:
        piv = rows.pop()
        if not piv:
            continue
        r += 1
        low = piv & -piv
        rows = [x ^ piv if x & low else x for x in rows]
        rows = [x for x in rows if x]
    return r

def build(m, p, q, rng):
    A = range(m); B = range(m, 2 * m); C = range(m); D = range(m, 2 * m)
    GL = {(a, b): rng.random() < p for a in A for b in B}
    GR = {(c, d): rng.random() < p for c in C for d in D}
    S = {(x, y): rng.random() < q for x in range(2 * m) for y in range(2 * m)}
    U = {e: S[e] and rng.random() < 0.5 for e in S}
    V = {e: S[e] and rng.random() < 0.5 for e in S}
    rows = []
    cols = [(b, d) for b in B for d in D]
    for a in A:
        for c in C:
            x = 0
            if S[(a, c)]:
                for j, (b, d) in enumerate(cols):
                    if S[(b, d)] and GL[(a, b)] and GR[(c, d)] and (U[(a, d)] and V[(b, c)]) != (V[(a, d)] and U[(b, c)]):
                        x |= 1 << j
            rows.append(x)
    return rows, sum(S[(a, c)] for a in A for c in C)

def part1():
    # m = 2: vertices L = {0,1,2,3} (A = 0,1; B = 2,3), R = {0,1,2,3} (C = 0,1; D = 2,3)
    rng = random.Random(7)
    bad = 0
    for trial in range(20):
        GL = {(a, b): rng.random() < 0.6 for a in range(4) for b in range(4) if a < b}
        GR = {(c, d): rng.random() < 0.6 for c in range(4) for d in range(4) if c < d}
        cross = [(x, y) for x in range(4) for y in range(4)]
        quart = []
        for (x1, x2), g in GL.items():
            if not g: continue
            for (y1, y2), g2 in GR.items():
                if not g2: continue
                quart.append(frozenset([(x1, y1), (x1, y2), (x2, y1), (x2, y2)]))
        h1 = {e for e in cross if rng.random() < 0.5}
        h2 = {e for e in cross if rng.random() < 0.5}
        # quadratic coefficient of z_e z_f in D_h1 D_h2 Q4
        def coef(e, f):
            s = 0
            for mono in quart:
                if e in mono and f in mono:
                    i, j = [z for z in mono if z not in (e, f)]
                    s ^= ((i in h1) and (j in h2)) ^ ((j in h1) and (i in h2))
            return s
        for a in (0, 1):
            for c in (0, 1):
                for b in (2, 3):
                    for d in (2, 3):
                        want = GL[(a, b)] and GR[(c, d)] and (((a, d) in h1 and (b, c) in h2) != ((a, d) in h2 and (b, c) in h1))
                        if coef((a, c), (b, d)) != want:
                            bad += 1
    print('Part 1 (block = cycle-tensor flattening, m = 2, 20 trials x 16 entries): mismatches', bad)

if __name__ == '__main__':
    part1()
    rng = random.Random(1562)
    for p, q in ((0.5, 0.5), (math.exp(-2), 2 * math.exp(-2))):
        print('Part 2: p = %.3f q = %.3f' % (p, q))
        for m in (4, 6, 8, 10, 12):
            T = 40 if m <= 8 else 15
            defs, Es, rr = [], 0.0, []
            for _ in range(T):
                rows, live = build(m, p, q, rng)
                r = rank_big(rows)
                defs.append(live - r); rr.append(r); Es += 2.0 ** (-r / 2)
            print('  m=%2d m^2=%3d mean rank=%.1f mean live rows=%.1f deficiency mean=%.2f max=%d  E2^(-rank/2)=%.3g' % (
                m, m * m, sum(rr) / T, sum(rr) / T + sum(defs) / T, sum(defs) / T, max(defs), Es / T))
            sys.stdout.flush()
