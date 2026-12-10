"""Round 1790 (R830): window lemma for C1538. A consecutive path p_0 -> p_1 -> ... -> p_m (arcs B(p_i, p_(i+1)) = p_i) with p_0..p_(m-1) independent,
p_m = sum over J' of p_i (J' subset of {0..m-1}, 0 in J', so that p_1..p_m is independent too), and a predecessor q of p_0 OUTSIDE span(p_0..p_m)
(an extra basis vector), with image conditions im M_(p_i) in span(p_i, p_(i-1)) for i >= 1 and im M_(p_0) in span(p_0, q); q itself is unconstrained.
Claim (R830): for m >= 4 every such system is inconsistent (no cycle closure is needed). The program solves all systems for m = 3 to 8.
Dimension d = m + 1 (basis p_0..p_(m-1), q).
Mode inspan: the predecessor q lies in span(p_0..p_(m-1)), q = sum over K, every K with q distinct from 0 and from p_0..p_m; then d = m and the arc q -> p_0
(B(q, p_0) = q) is added; q has no image condition. This includes the closed cycle (q = p_m).
Usage: python3 r1790_window.py mmax [inspan]"""
import sys

mmax = int(sys.argv[1])
INSPAN = len(sys.argv) > 2 and sys.argv[2] == "inspan"


def run(m):
    D = m if INSPAN else m + 1
    pairs = [(a, b) for a in range(D) for b in range(a + 1, D)]
    pidx = {pq: t for t, pq in enumerate(pairs)}

    def var(a, b, k):
        if a > b:
            a, b = b, a
        return pidx[(a, b)] * D + k

    def Bexpr(u, v):
        out = []
        for k in range(D):
            mask = 0; const = 0
            for a in range(D):
                if (u >> a) & 1:
                    for b in range(D):
                        if (v >> b) & 1:
                            if a == b:
                                if k == a:
                                    const ^= 1
                            else:
                                mask ^= 1 << var(a, b, k)
            out.append((mask, const))
        return out

    def image_rows(u, sv):
        ann = [f for f in range(1, 1 << D) if all(bin(f & h).count("1") % 2 == 0 for h in sv)]
        basis = []; pv = {}
        for f in ann:
            h0 = f
            while h0:
                h = h0.bit_length() - 1
                if h in pv:
                    h0 ^= pv[h]
                else:
                    pv[h] = h0; basis.append(f); break
        rows = []
        for e in range(D):
            ex = Bexpr(u, 1 << e)
            for f in basis:
                mask = 0; const = 0
                for k in range(D):
                    if (f >> k) & 1:
                        mask ^= ex[k][0]; const ^= ex[k][1]
                rows.append((mask, const))
        return rows

    def consistent(rows):
        piv = {}
        for mask, rhs in rows:
            while mask:
                h = mask.bit_length() - 1
                if h in piv:
                    pm, pr = piv[h]; mask ^= pm; rhs ^= pr
                else:
                    piv[h] = (mask, rhs); break
            if mask == 0 and rhs:
                return False
        return True

    tot = 0; cons = []
    Ks = list(range(1, 1 << m)) if INSPAN else [1 << m]
    for J in range(1, 1 << m):
      if not (J & 1) or bin(J).count("1") < 2:
        continue
      for q in Ks:
        p = [1 << i for i in range(m)] + [J]
        if INSPAN and (q in p or q == 0):
            if q != J:
                continue
        rows = []
        for i in range(m):
            for k, (mask, const) in enumerate(Bexpr(p[i], p[i + 1])):
                rows.append((mask, const ^ ((p[i] >> k) & 1)))
        for i in range(1, m + 1):
            rows += image_rows(p[i], [p[i], p[i - 1]])
        rows += image_rows(p[0], [p[0], q])
        if INSPAN:
            for k, (mask, const) in enumerate(Bexpr(q, p[0])):
                rows.append((mask, const ^ ((q >> k) & 1)))
        tot += 1
        if consistent(rows):
            cons.append((bin(J), bin(q)))
    print("m=%d: systems %d, consistent %d %s" % (m, tot, len(cons), cons[:8]))


for m in range(int(sys.argv[3]) if len(sys.argv) > 3 else 3, mmax + 1):
    run(m)
