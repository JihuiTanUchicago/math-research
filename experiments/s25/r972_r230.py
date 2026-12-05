# R230 check: structure tensor T = sum_{a,b} e_a x e_b x e_{a+b mod m} over F_p, m even, m | p-1.
# (i) DFT equivalence to the unit tensor <m> (so Q = m); (ii) nu by brute force; (iii) nu^{(p)}_f = m for f = 1,2,3.
import itertools, sys
def check(p, m):
    T = {(a, b, (a + b) % m): 1 for a in range(m) for b in range(m)}
    w = next(x for x in range(2, p) if pow(x, m, p) == 1 and all(pow(x, k, p) != 1 for k in range(1, m)))
    minv = pow(m, p - 2, p)
    A = [[pow(w, k * a, p) for a in range(m)] for k in range(m)]           # factors 1,2
    C = [[minv * pow(w, (-k * c) % m, p) % p for c in range(m)] for k in range(m)]  # factor 3 (inverse DFT)
    # (A x A x C^T-type) : S[i,j,k] = sum T[a,b,c] A[i][a] A[j][b] C'[k][c], with C' chosen so result is diag
    # Since sum_c w^{-k c} e_c pairs with characters: use D[k][c] = w^{k c} on factor 3 then rescale.
    D = [[pow(w, k * c, p) for c in range(m)] for k in range(m)]
    # Diagonalising map: e_a -> sum_i w^{ia} f_i ... product of characters chi_i(a)chi_j(b) = chi(a+b) requires i=j.
    # Apply A on factors 1,2 and the dual (inverse transpose) on factor 3: (A^{-T}) acts; equivalently contract
    # factor 3 with columns of A^{-1}.  Compute S directly:
    Ainv = [[minv * pow(w, (-k * c) % m, p) % p for k in range(m)] for c in range(m)]  # Ainv[c][k]
    # T as trilinear form: we need the tensor (A x A x B) T with B = transpose of inverse of A
    B = [[Ainv[c][k] for c in range(m)] for k in range(m)]  # B[k][c] = Ainv[c][k]
    # Note: the multiplication tensor's 3rd factor is the output; diagonalisation uses A on inputs and A on output
    # as a map, i.e. B = A applied to the output vector; test both variants and report which is diagonal.
    out = {}
    for name, M3 in (("A", A), ("Ainv^T", B)):
        S = {}
        for (a, b, c) in T:
            for i in range(m):
                for j in range(m):
                    for k in range(m):
                        v = A[i][a] * A[j][b] * M3[k][c] % p
                        if v: S[(i, j, k)] = (S.get((i, j, k), 0) + v) % p
        S = {key: v for key, v in S.items() if v}
        diag = all(i == j == k for (i, j, k) in S) and len(S) == m
        out[name] = (diag, sorted(set(S.values())))
    # nu: max set of support cells with distinct coordinates in all 3 factors
    cells = list(T)
    def nu_max():
        best = 0
        for perm in itertools.permutations(range(m)):  # b = perm[a]; cells (a, perm[a], a+perm[a])
            s = len(set((a + perm[a]) % m for a in range(m)))
            best = max(best, s)  # largest partial transversal within this permutation = number of distinct sums
        return best
    # nu equals max over partial injections; distinct-sum count over full permutations is an upper bound proxy only
    # exact: search partial transversals of size m-1 or m
    def has_transversal(size):
        for A_ in itertools.combinations(range(m), size):
            for Bp in itertools.permutations(range(m), size):
                if len(set((a + b) % m for a, b in zip(A_, Bp))) == size: return True
        return False
    nu = m if has_transversal(m) else (m - 1 if has_transversal(m - 1) else None)
    # nu^{(p)}_f: cells distinct in the two other coordinates, coordinate f used at most p-1 times; max = m since m <= p-1
    nup = {}
    for f in range(3):
        others = [g for g in range(3) if g != f]
        # take diagonal-type set: for f = 2 use b = a; for f = 0 use (a, b) with a+b = const? need distinct b and c: cells (0, b, b)
        if f == 2: S_ = [(a, a, (2 * a) % m) for a in range(m)]
        elif f == 0: S_ = [(0, b, b) for b in range(m)]
        else: S_ = [(a, 0, a) for a in range(m)]
        ok = all(len(set(c[g] for c in S_)) == m for g in others) and max(
            sum(1 for c in S_ if c[f] == v) for v in range(m)) <= p - 1 and all(c in T for c in S_)
        nup[f + 1] = m if ok else None
    return w, out, nu, nup
for p, m in ((5, 4), (7, 6), (3, 2), (5, 2), (13, 4), (13, 6)):
    print(p, m, check(p, m)); sys.stdout.flush()
