"""Round 1665 (R706): closed form of slice phases for single top monomials.
m = x_S / 2^(j+1), |S| + j = 3; lt = integer lift of l, L = supp l.
Prediction (integer expansion lt = sum over nonempty U in L of (-2)^(|U|-1) x_U and the R699 indicator rule E_V[idx] = [set(idx) = V]):
  T(e(lt m))[idx] = 1 iff S in set(idx), U = set(idx) minus S is nonempty, U in L, |U| <= j + 1.
Also: SL(l, T3(m)) with T3(m) = E3_S, compared with the |U| = 1 part, and K = T - SL tabulated by |U|."""
import itertools
import r1661_pairint as P

def pred(idx, S, L, j):
    V = set(idx)
    if not set(S) <= V: return 0
    U = V - set(S)
    return 1 if (U and U <= L and len(U) <= j + 1) else 0

def SL(idx, S, l):
    v = 0
    for t in range(4):
        rest = [idx[u] for u in range(4) if u != t]
        v ^= l[idx[t]] & (1 if set(rest) == set(S) else 0)
    return v

def main():
    for N in (4, 5):
        P.N = N; bad = 0; tot = 0; Kstat = {}
        for j in (0, 1, 2):
            for S in itertools.combinations(range(N), 3 - j):
                for r in (1, 2, 3):
                    for Ls in itertools.combinations(range(N), r):
                        L = set(Ls); l = [1 if i in L else 0 for i in range(N)]
                        val = lambda y: (sum(l[i] for i in range(N) if y >> i & 1) % 2) * (1 if all(y >> s & 1 for s in S) else 0) / 2 ** (j + 1)
                        T = P.form_of(val)
                        for idx in itertools.product(range(N), repeat=4):
                            tot += 1; p = pred(idx, S, L, j); bad += p != T[idx]
                            k = T[idx] ^ SL(idx, S, l)
                            if k:
                                V = set(idx); U = V - set(S)
                                key = (j, 'S in V' if set(S) <= V else 'S not in V', len(U) if set(S) <= V else -1, len(V))
                                Kstat[key] = Kstat.get(key, 0) + 1
        print('N =', N, 'closed form mismatches:', bad, 'of', tot)
        print('  K = T xor SL nonzero entries by (j, S in set(idx), |U|, |set(idx)|):', sorted(Kstat.items()))

if __name__ == '__main__':
    main()
