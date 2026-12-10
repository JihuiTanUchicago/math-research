"""Round 1782 (R822): the coset step of C1536. For a directed L-cycle c_0 -> ... -> c_(L-1) -> c_0 (independent, products B(c_i, c_j) as forced:
B(c_j, c_j) = c_j, B(c_j, c_(j+1)) = c_j, non-adjacent 0) and a selected pendant s at c_0 with B(s, c_1) = beta c_0, B(s, c_j) = 0 for j >= 2,
a point w = s + t (t nonzero in span(C)) with an arc s -> w and w in R_2 must have im M_w = span(s, t), hence V_j = B(w, c_j) in span(t) for all j.
The program enumerates all t and beta for L = 3..8 and lists the t that pass (t_0 + beta t_1 = 0 and every V_j in {0, t}).
Usage: python3 r1782_coset.py"""


def Bcc(L, i, j):
    # B(c_i, c_j) as a bitmask over c_0..c_(L-1)
    if i == j:
        return 1 << i
    if j == (i + 1) % L:
        return 1 << i
    if i == (j + 1) % L:
        return 1 << j
    return 0


for L in range(3, 9):
    for beta in (0, 1):
        passing = []
        for t in range(1, 1 << L):
            if ((t >> 0) & 1) ^ (beta & ((t >> 1) & 1)):
                continue
            ok = True
            for j in range(L):
                V = 0
                if j == 0:
                    V ^= 1
                if j == 1 and beta:
                    V ^= 1
                for i in range(L):
                    if (t >> i) & 1:
                        V ^= Bcc(L, i, j)
                if V not in (0, t):
                    ok = False; break
            if ok:
                passing.append(t)
        print("L=%d beta=%d: passing t (bitmask over c_0..c_%d): %s" % (L, beta, L - 1, [bin(t) for t in passing]))
