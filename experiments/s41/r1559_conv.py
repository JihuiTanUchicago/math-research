# Round 1559: induced matching number of the convolution cubic C_r = sum_(i,j in F2^r) x_i y_j z_(i+j) (N = 3 * 2^r).
# An induced matching = triples (i_a, j_a) with x_(i_a), y_(j_a), z_(i_a + j_a) distinct and i_a + j_b != i_c + j_c... i.e.
# i_a + j_b + s_c = 0 only for a = b = c (s_c = i_c + j_c): a tricoloured sum-free set. Randomized greedy lower bounds.
import random
def greedy(r, rng):
    G = 1 << r
    pairs = [(i, j) for i in range(G) for j in range(G)]
    rng.shuffle(pairs)
    I, J, S = [], [], []
    usedI, usedJ, usedS = set(), set(), set()
    for i, j in pairs:
        s = i ^ j
        if i in usedI or j in usedJ or s in usedS: continue
        # new monomial must not create a monomial x_i' y_j' z_s' inside the union other than chosen ones
        ok = True
        I2 = I + [i]; J2 = J + [j]; S2 = set(S) | {s}
        for a in range(len(I2)):
            for b in range(len(J2)):
                if a == b: continue
                if (I2[a] ^ J2[b]) in S2 and (a == len(I2) - 1 or b == len(J2) - 1 or (I2[a] ^ J2[b]) == s):
                    ok = False; break
            if not ok: break
        if ok:
            I.append(i); J.append(j); S.append(s); usedI.add(i); usedJ.add(j); usedS.add(s)
    return len(I)
if __name__ == "__main__":
    rng = random.Random(1559)
    print("| r | 2^r | N = 3 * 2^r | monomials | best greedy induced matching | ratio to 2^r |")
    print("|---|---|---|---|---|---|")
    for r in range(1, 8):
        T = 200 if r <= 5 else 30
        best = max(greedy(r, rng) for _ in range(T))
        print("| %d | %d | %d | %d | %d | %.3f |" % (r, 1 << r, 3 << r, 1 << (2 * r), best, best / (1 << r)))
