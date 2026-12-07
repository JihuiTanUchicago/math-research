# Auditor script (run 90, second part): Sections 185 (R368) and 186 (R369, Lemma AND2) of proofs/MILESTONE_B_FILTERS_CLAUDE.md.
# Part "cycles": exact mean shift of the number of L-cycles (the n^L part of tr(A^L)) between G(n, p') + K_k (density matched)
#   and G(n, p), divided by Delta * dE/dp, times N, for L = 3..6; compared with the claimed order k^L n^(3-L) / Delta and with
#   the auditor's order k^3 / (Delta n).
# Part "and2": independent implementation of the signed tail of [Phi_1 >= r_1] AND [Phi_2 >= r_2] (float binomial weights),
#   with (a) the author's cases, (b) the locked case with an offset c0 != 0, (c) the semi-locked case NA = 0 < NB,
#   (d) larger NC for the near-locked case, (e) the Moebius degree of min(Phi_1, Phi_2).
import sys, math, itertools
def cycles(L):
    out = set()
    for perm in itertools.permutations(range(1, L)):
        if perm[0] < perm[-1]:
            out.add((0,) + perm)
    return [[(c[i], c[(i + 1) % L]) for i in range(L)] for c in out]
def ecyc(n, k, p, planted, L, CY):
    tot = 0.0
    for j in range(L + 1):
        if j > k: break
        s = 0.0
        for c in CY:
            ein = sum(1 for a, b in c if a < j and b < j)
            s += (1.0 if planted else p ** ein) * p ** (L - ein)
        tot += math.comb(k, j) * math.comb(n - k, L - j) * s
    return tot
def part_cycles():
    p = 0.5; Delta = 0.1
    for L in (3, 4, 5, 6):
        CY = cycles(L); assert len(CY) == math.factorial(L - 1) // 2
        for n in (200, 1000, 5000, 20000):
            k = int(2 * math.log(n, 2)) + 2; N = n * (n - 1) / 2
            pp = p - (k * (k - 1) / 2) * (1 - p) / N
            sh = ecyc(n, k, pp, True, L, CY) - ecyc(n, k, p, False, L, CY)
            h = 1e-5; d = (ecyc(n, k, p + h, False, L, CY) - ecyc(n, k, p - h, False, L, CY)) / (2 * h)
            prox = N * abs(sh) / (Delta * d)
            print(f"L={L} n={n} k={k}: N*|shift|/(Delta dE/dp) = {prox:.4g};  claimed order k^L n^(3-L)/Delta = {k**L * n**(3.0-L) / Delta:.3g};"
                  f"  proxy / (k^3/(Delta n)) = {prox / (k**3 / (Delta * n)):.3f}")
def part_and2():
    k = 8; P1 = set(range(0, 7)); P2 = set(range(1, 8)); masks = range(1 << k)
    def phi(P, U):
        a = sum(1 for i in P if U >> i & 1); return a * (a - 1) // 2
    F1 = [phi(P1, U) for U in masks]; F2 = [phi(P2, U) for U in masks]; R1 = max(F1); R2 = max(F2)
    pc = [bin(U).count("1") for U in masks]
    def mob(G):
        G = list(G)
        for i in range(k):
            for U in masks:
                if U >> i & 1: G[U] -= G[U ^ (1 << i)]
        return G
    def tail(G, v0): return sum(c for U, c in enumerate(mob(G)) if pc[U] >= v0)
    # (e) Moebius degree of Psi = min(Phi_1, Phi_2 - c)
    for c in (0, 1, 2):
        M = mob([max(0, min(F1[U], F2[U] - c)) for U in masks])
        print(f"(e) Psi = max(0, min(Phi_1, Phi_2 - {c})): Moebius degree = {max(pc[U] for U in masks if M[U] != 0)}, Tail_5(Psi) = {sum(M[U] for U in masks if pc[U] >= 5)}, Tail_7(Psi) = {sum(M[U] for U in masks if pc[U] >= 7)}")
    def lb(Nn, i):
        if Nn == 0: return 1.0 if i == 0 else 0.0
        if i < 0 or i > Nn: return 0.0
        return math.exp(math.lgamma(Nn + 1) - math.lgamma(i + 1) - math.lgamma(Nn - i + 1) - Nn * math.log(2))
    for v0 in (5, 7):
        T = [[tail([int(F1[U] >= a and F2[U] >= b) for U in masks], v0) for b in range(R2 + 2)] for a in range(R1 + 2)]
        def run(NA, NB, NC, c0=0):
            th1 = (NA + NC) // 2 + R1 // 2; th2 = (NB + NC) // 2 + R2 // 2 + c0
            sg = 0.0; ab = 0.0
            bA = [lb(NA, a) for a in range(NA + 1)]; bB = [lb(NB, b) for b in range(NB + 1)]
            for a in range(NA + 1):
                if bA[a] < 1e-18: continue
                for r1 in range(1, R1 + 1):
                    c = th1 - a - r1
                    if c < 0 or c > NC: continue
                    wc = lb(NC, c) * bA[a]
                    for r2 in range(1, R2 + 1):
                        b = th2 - c - r2
                        if 0 <= b <= NB and bB[b] > 1e-18:
                            sg += wc * bB[b] * T[r1][r2]; ab += wc * bB[b] * abs(T[r1][r2])
            return sg, ab
        print(f"--- v0 = {v0}")
        for name, NA, NB, c0, pw in (("generic NA=NB=NC", None, None, 0, 2), ("locked c0=0", 0, 0, 0, 1), ("locked c0=1", 0, 0, 1, 1),
                                     ("locked c0=3", 0, 0, 3, 1), ("near-locked NA=NB=4", 4, 4, 0, 1), ("near-locked NA=NB=16", 16, 16, 0, 1),
                                     ("semi-locked NA=0, NB=NC", 0, None, 0, 2)):
            row = []
            for NC in ((64, 256, 1024, 4096) if NA is None or NB is None else (256, 1024, 4096, 16384, 65536, 262144)):
                a_ = NC if NA is None else NA; b_ = NC if NB is None else NB
                sg, ab = run(a_, b_, NC, c0); sig = math.sqrt(NC) / 2
                row.append(f"NC={NC}: {sg * sig ** pw:+.3g}")
            print(f"{name:26s} signed x s_C^{pw}:  " + ";  ".join(row))
if sys.argv[1] == "cycles": part_cycles()
else: part_and2()
