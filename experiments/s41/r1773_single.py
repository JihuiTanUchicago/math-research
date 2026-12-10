"""Round 1773 (R813): independence of the points of a single directed L-cycle (C1531b) by linear algebra over F2.
If v_1 -> ... -> v_L -> v_1 is a directed cycle on R_2 with points spanning W of dimension r < L, then B on W is a normal form with
B(v_i, v_(i+1)) = v_i and B(v_i, e) in span(v_i, v_(i-1)) for all e in W (R807 (i)); these conditions are linear in the products B(e_a, e_b), a < b.
Configurations are enumerated canonically: points are processed in cycle order, each point is either the next new basis vector or a combination of the
basis vectors introduced so far (distinct from earlier points); the first point is e_0. By R807 (iii) the cases r <= 4 are already excluded by the exhaustive
d <= 4 data, but the program also checks them (rmin argument) as an independent test.
Usage: python3 r1773_single.py L rmin"""
import sys

L, rmin = int(sys.argv[1]), int(sys.argv[2])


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


def system(vecs, r):
    pairs = [(a, b) for a in range(r) for b in range(a + 1, r)]
    pidx = {p: t for t, p in enumerate(pairs)}

    def var(a, b, k):
        if a > b:
            a, b = b, a
        return pidx[(a, b)] * r + k

    def Bexpr(u, w):
        out = []
        for k in range(r):
            mask = 0; const = 0
            for a in range(r):
                if not (u >> a) & 1:
                    continue
                for b in range(r):
                    if not (w >> b) & 1:
                        continue
                    if a == b:
                        if k == a:
                            const ^= 1
                    else:
                        mask ^= 1 << var(a, b, k)
            out.append((mask, const))
        return out
    rows = []
    n = len(vecs)
    for i in range(n):
        p, s, q = vecs[i], vecs[(i + 1) % n], vecs[(i - 1) % n]
        for k, (mask, const) in enumerate(Bexpr(p, s)):
            rows.append((mask, const ^ ((p >> k) & 1)))
        ann = [f for f in range(1, 1 << r) if bin(f & p).count("1") % 2 == 0 and bin(f & q).count("1") % 2 == 0]
        # a basis of the annihilator suffices; keep it small
        basis = []; pv = {}
        for f in ann:
            g = f
            while g:
                h = g.bit_length() - 1
                if h in pv:
                    g ^= pv[h]
                else:
                    pv[h] = g; basis.append(f); break
        for j in range(r):
            ex = Bexpr(p, 1 << j)
            for f in basis:
                mask = 0; const = 0
                for k in range(r):
                    if (f >> k) & 1:
                        mask ^= ex[k][0]; const ^= ex[k][1]
                rows.append((mask, const))
    return rows


count = {}; surv = {}


def rec(i, vecs, dim, r):
    if i == L:
        if dim != r:
            return
        count[r] = count.get(r, 0) + 1
        if consistent(system(vecs, r)):
            surv[r] = surv.get(r, 0) + 1
            if surv[r] <= 3:
                print("  survivor r=%d: %s" % (r, [bin(v) for v in vecs]))
        return
    remaining = L - i
    # option 1: new basis vector
    if dim < r:
        rec(i + 1, vecs + [1 << dim], dim + 1, r)
    # option 2: combination of existing basis vectors (needs remaining positions to still reach dimension r)
    if remaining - 1 >= r - dim and dim >= 2:
        used = set(vecs)
        for v in range(1, 1 << dim):
            if v in used or bin(v).count("1") < 2:
                continue
            rec(i + 1, vecs + [v], dim, r)


for r in range(max(2, rmin), L):
    rec(1, [1], 1, r)
    print("L=%d r=%d: configurations %d, consistent %d" % (L, r, count.get(r, 0), surv.get(r, 0)), flush=True)
