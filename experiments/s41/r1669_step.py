"""Round 1669: induction step for C1496 in normal form. B(x,z)_k = x_k z_k + A_k(x,z), A_k alternating d x d (k = 1..d).
Fourier: Pr[B = 0] = E_lambda 2^(-rank beta_lambda), beta_lambda = diag(lambda) + sum_k lambda_k A_k.
Split lambda = (lambda', lambda_d). Claims tested exactly:
  (S0) E_{lambda'} 2^(-rank beta_(lambda',0)) <= p' := E_{lambda'} 2^(-rank beta'_lambda'), beta' = restriction of the first d-1 coordinate forms to the first d-1 variables;
  (S1) E_{lambda'} 2^(-rank beta_(lambda',1)) <= p'/2 (needed for Pr <= (3/4) p'); equivalently E 2^(-rank(M1 + c c^T)) <= p';
  (C) Pr[B = 0] <= (3/4)^d (C1496 in normal form).
Exhaustive for d = 2, 3 (all A), random for d = 4, 5."""
import itertools, random
import numpy as np

def rank2(M):
    rows = [int(''.join(str(int(v)) for v in r), 2) for r in M]; basis = []
    for x in rows:
        for b in basis: x = min(x, x ^ b)
        if x: basis.append(x)
    return len(basis)

def evalA(d, A):
    lams = list(itertools.product((0, 1), repeat=d))
    def beta(lam):
        M = np.diag(np.array(lam, dtype=np.int64))
        for k in range(d):
            if lam[k]: M = M ^ A[k]
        return M
    full = {lam: rank2(beta(lam)) for lam in lams}
    pr = np.mean([2.0 ** -r for r in full.values()])
    lp = list(itertools.product((0, 1), repeat=d - 1))
    def betap(l):
        M = np.diag(np.array(l, dtype=np.int64))
        for k in range(d - 1):
            if l[k]: M = M ^ A[k][:d - 1, :d - 1]
        return M
    pp = np.mean([2.0 ** -rank2(betap(l)) for l in lp])
    s0 = np.mean([2.0 ** -full[l + (0,)] for l in lp]); s1 = np.mean([2.0 ** -full[l + (1,)] for l in lp])
    return pr, pp, s0, s1

def alt(d, bits):
    M = np.zeros((d, d), dtype=np.int64); i = 0
    for a in range(d):
        for b in range(a + 1, d):
            M[a, b] = M[b, a] = (bits >> i) & 1; i += 1
    return M

def main():
    rng = random.Random(1669)
    for d in (2, 3, 4, 5):
        e = d * (d - 1) // 2
        if d <= 3: cases = itertools.product(range(2 ** e), repeat=d)
        else: cases = ([rng.randrange(2 ** e) for _ in range(d)] for _ in range(3000 if d == 4 else 600))
        n = vC = v0 = v1 = vsum_all = vsum_some = 0; worst1 = 0
        for bits in cases:
            A = [alt(d, b) for b in bits]
            ok_any = False; ok_all = True
            for t in range(d):
                perm = [i for i in range(d) if i != t] + [t]
                Ap = [A[perm[k]][np.ix_(perm, perm)] for k in range(d)]
                pr, pp, s0, s1 = evalA(d, Ap)
                good = pr <= 0.75 * pp + 1e-12
                ok_any |= good; ok_all &= good
                if t == d - 1:
                    n += 1; vC += pr > 0.75 ** d + 1e-12; v0 += s0 > pp + 1e-12; v1 += s1 > pp / 2 + 1e-12; worst1 = max(worst1, s1 / pp)
            vsum_all += not ok_all; vsum_some += not ok_any
        print('d = %d: cases %d, violations (C) %d, (S0) %d, (S1) %d, max s1/p prime %.4f; step Pr <= (3/4) p prime fails for some coordinate in %d cases, for every coordinate in %d cases' % (d, n, vC, v0, v1, worst1, vsum_all, vsum_some))

if __name__ == '__main__':
    main()
