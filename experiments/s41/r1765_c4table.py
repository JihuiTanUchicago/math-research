"""Round 1765 (R805): the multiplication table of B on the span of a directed 4-cycle a -> b -> c -> e -> a (basis a, b, c, e = bits 0..3),
B(a,a)=a, B(b,b)=b, B(c,c)=c, B(e,e)=e, B(a,b)=a, B(b,c)=b, B(c,e)=c, B(e,a)=e, B(a,c)=0, B(b,e)=0 (symmetric, bilinear).
Prints, for every w in span(C) off C: arcs from the cycle (B(v,w) = v), arcs back (B(w,v) = w), and rank of M_w restricted to span(C)
(a lower bound for rank M_w), and checks the in-degree parity and the row sum on C."""
import itertools
names = "abce"
T = {}
for i in range(4):
    T[(i, i)] = 1 << i
pairs = {(0, 1): 1 << 0, (1, 2): 1 << 1, (2, 3): 1 << 2, (3, 0): 1 << 3, (0, 2): 0, (1, 3): 0}
for (i, j), v in pairs.items():
    T[(i, j)] = v; T[(j, i)] = v


def B(u, w):
    r = 0
    for i in range(4):
        if (u >> i) & 1:
            for j in range(4):
                if (w >> j) & 1:
                    r ^= T[(i, j)]
    return r


def rank(vs):
    piv = {}
    rk = 0
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h]
            else:
                piv[h] = v; rk += 1; break
    return rk


def nm(w):
    return "+".join(names[i] for i in range(4) if (w >> i) & 1) or "0"


cyc = [1, 2, 4, 8]
for w in range(1, 16):
    ins = [names[i] for i, v in enumerate(cyc) if B(v, w) == v and v != w]
    backs = [names[i] for i, v in enumerate(cyc) if B(w, v) == w and v != w]
    rk = rank([B(w, z) for z in range(16)])
    tag = "cycle" if w in cyc else "off"
    print("w=%-8s %-5s arcs from C: %-8s arcs to C: %-8s rank of M_w on span(C): %d" % (nm(w), tag, ",".join(ins), ",".join(backs), rk))
rowsum_on_C = [sum(1 for v in cyc if B(v, w) == v) % 2 for w in cyc]
print("row sum of the cycle on a, b, c, e:", rowsum_on_C)
