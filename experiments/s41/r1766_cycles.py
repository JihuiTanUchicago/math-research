"""Round 1766 (R806), part 1: the abstract table of an independent directed L-cycle v_1 -> ... -> v_L -> v_1 (B(v_i, v_(i+1)) = v_i, B(v_i, v_i) = v_i,
non-neighbour products 0, which is forced when the points are independent since span(v_i, v_(i-1)) and span(v_j, v_(j-1)) meet only in 0 for j not in {i-1, i, i+1}).
For L = 3..8 report, for every point w of span(C) off C: arcs from C, arcs back to C, and the rank of M_w on span(C); and the row sum of C on C."""
import itertools


def run(L):
    def B(u, w):
        r = 0
        for i in range(L):
            if (u >> i) & 1:
                for j in range(L):
                    if (w >> j) & 1:
                        if i == j:
                            r ^= 1 << i
                        elif j == (i + 1) % L:
                            r ^= 1 << i
                        elif i == (j + 1) % L:
                            r ^= 1 << j
        return r

    def rank(vs):
        piv = {}; rk = 0
        for v in vs:
            while v:
                h = v.bit_length() - 1
                if h in piv:
                    v ^= piv[h]
                else:
                    piv[h] = v; rk += 1; break
        return rk
    if L == 3:
        return None
    cyc = [1 << i for i in range(L)]
    low = []; twoarc = 0; back = 0; minrank = 99
    for w in range(1, 1 << L):
        if w in cyc:
            continue
        rk = rank([B(w, z) for z in range(1 << L)])
        ins = sum(1 for v in cyc if B(v, w) == v)
        bk = sum(1 for v in cyc if B(w, v) == w)
        if rk <= 2:
            low.append((w, ins, bk))
        if ins >= 2:
            twoarc += 1
        minrank = min(minrank, rk)
    rs = [sum(1 for v in cyc if B(v, w) == v) % 2 for w in cyc]
    print("L=%d: non-cycle points of span(C) with rank <= 2: %d %s; min rank %d; points with >= 2 arcs from C: %d; row sum on C: %s" % (L, len(low), [(bin(w), i, b) for w, i, b in low[:6]], minrank, twoarc, rs))


for L in range(4, 9):
    run(L)
