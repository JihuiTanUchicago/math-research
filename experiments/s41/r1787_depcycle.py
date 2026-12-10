"""Round 1787 (R827): dependent directed cycles of length L with a corank-one dependency. Basis e_0..e_(L-2) (dimension d = L - 1) carries c_0..c_(L-2);
c_(L-1) = sum over a subset S of {0..L-2}, |S| >= 2. Conditions (minimal, F392 lesson): arcs B(c_j, c_(j+1)) = c_j for all j (indices mod L) and
im M_(c_j) in span(c_j, c_(j-1)) (so every c_j lies in R_2). The linear system over the d * C(d, 2) products is solved over F2; a consistent system would be
a dependent cycle of length L spanning dimension L - 1 (R807 (ii)). Subsets are enumerated exhaustively (no symmetry reduction).
Also mode rowstep: the finite row step of R822 (b) for L = 3 to Lmax (all t, both beta), as in r1782_coset.py.
Usage: python3 r1787_depcycle.py L          (dependency systems)
       python3 r1787_depcycle.py rowstep Lmax"""
import sys


def rowstep(Lmax):
    def Bcc(L, i, j):
        if i == j or j == (i + 1) % L:
            return 1 << i
        if i == (j + 1) % L:
            return 1 << j
        return 0
    for L in range(3, Lmax + 1):
        for beta in (0, 1):
            passing = []
            for t in range(1, 1 << L):
                if (t & 1) ^ (beta & ((t >> 1) & 1)):
                    continue
                ok = True
                for j in range(L):
                    V = (1 if j == 0 else 0) ^ (1 if (j == 1 and beta) else 0)
                    for i in range(L):
                        if (t >> i) & 1:
                            V ^= Bcc(L, i, j)
                    if V not in (0, t):
                        ok = False; break
                if ok:
                    passing.append(t)
            print("L=%d beta=%d passing t: %s" % (L, beta, [bin(t) for t in passing]))


if sys.argv[1] == "rowstep":
    rowstep(int(sys.argv[2])); sys.exit(0)

L = int(sys.argv[1]); D = L - 1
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


def consistent(c):
    rows = []
    for j in range(L):
        u, v = c[j], c[(j + 1) % L]
        for k, (mask, const) in enumerate(Bexpr(u, v)):
            rows.append((mask, const ^ ((u >> k) & 1)))
        sv = [c[j], c[j - 1]]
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
        for e in range(D):
            ex = Bexpr(c[j], 1 << e)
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
            return False
    return True


tot = 0; cons = 0
for S in range(1, 1 << D):
    if bin(S).count("1") < 2:
        continue
    c = [1 << i for i in range(D)] + [S]
    tot += 1
    if consistent(c):
        cons += 1
        print("consistent dependency: c_%d = %s" % (L - 1, bin(S)))
print("L=%d d=%d: dependency systems %d, consistent %d" % (L, D, tot, cons))
