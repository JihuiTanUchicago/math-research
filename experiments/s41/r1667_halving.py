"""Round 1667 (R708): the halving map Phi(T)(x,y,z) = T(x,x,y,z).
Claims checked exactly:
 (ii) for a random degree-4 non-classical P, Phi(T_P) = T3(2P), the third-derivative form of the degree-3 phase e(2P), at all unit indices and
      for random vectors (multilinear evaluation of T_P with x repeated versus T3 evaluated multilinearly);
 (i) Phi(T) = 0 iff the C, Q, L coordinates vanish (only D), i.e. T is the form of a classical quartic phase;
 (iii) for a pair-type term B(x1,x2) B2(x3,x4) (B, B2 arbitrary, not symmetric) and every pairing, Phi of the term is a sum of slices: check that
      the 3-form t(x,y,z) = B(x,x) B2(y,z) has partition rank 1 by construction and that Phi(term in pairing 13|24) = B(x,y) B2(x,z) vanishes when
      restricted to ker(B(.,y)-type)... (recorded as a proof, not computed)."""
import itertools, random
import r1661_pairint as P
from r1664_slice import form3
from r1666_basisfree import rand_poly, ev

def multi4(T, hs, N):
    v = 0
    for idx in itertools.product(range(N), repeat=4):
        if T[idx] and all(hs[t][idx[t]] for t in range(4)): v ^= 1
    return v

def multi3(T, hs, N):
    v = 0
    for idx in itertools.product(range(N), repeat=3):
        if T[idx] and all(hs[t][idx[t]] for t in range(3)): v ^= 1
    return v

def main():
    rng = random.Random(1667)
    for N in (4, 5):
        P.N = N; bu = 0; tu = 0; bv = 0; tv = 0; bk = 0
        for _ in range(6):
            poly = rand_poly(N, 4, rng)
            T = P.form_of(lambda y: ev(poly, y))
            T3 = form3(N, lambda y: 2 * ev(poly, y))
            for a, b, c in itertools.product(range(N), repeat=3):
                tu += 1; bu += T[(a, a, b, c)] != T3[(a, b, c)]
            for _ in range(200):
                hs = [[rng.randrange(2) for _ in range(N)] for _ in range(3)]
                tv += 1; bv += multi4(T, [hs[0], hs[0], hs[1], hs[2]], N) != multi3(T3, hs, N)
            Cz = all(T[(a, a, b, c)] == 0 for a, b, c in itertools.product(range(N), repeat=3))
            alt = all(T[idx] == 0 for idx in itertools.product(range(N), repeat=4) if len(set(idx)) < 4)
            bk += Cz != alt
        print('N =', N, '(ii) unit-index mismatches', bu, 'of', tu, '; random-vector mismatches', bv, 'of', tv, '; (i) kernel test disagreements', bk)
    # (i) on classical quartics: Phi = 0
    N = 5; P.N = N; z = 0
    for _ in range(4):
        cl = {(V, 0): rng.randrange(2) for k in range(1, 5) for V in itertools.combinations(range(N), k)}
        T = P.form_of(lambda y: ev(cl, y))
        z += any(T[(a, a, b, c)] for a, b, c in itertools.product(range(N), repeat=3))
    print('(i) classical quartics with Phi != 0:', z, 'of 4')

if __name__ == '__main__':
    main()
