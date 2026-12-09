"""Round 1679 (R720 / F362): the symmetric quartic sigma_4 and C1495.
(1) T of e(sigma_4/2) is the alternating form J4 with J4[abcd] = 1 iff a, b, c, d are distinct (N = 5, 6).
(2) e(sigma_4(x)/2) = (-1)^(bit 2 of |x|) (Lucas), so it is a function of |x| mod 8, i.e. of the single degree-3 non-classical polynomial |x|/8.
(3) Partition rank of J4 is at most 15 (inclusion-exclusion over the set partitions of {1,2,3,4} starting from 1^4); exact check of the
    inclusion-exclusion identity J4 = sum over set partitions pi of mu(pi) * prod over blocks of the block form, mu(pi) = prod (-1)^(|B|-1) (|B|-1)! mod 2,
    i.e. only partitions whose blocks have size <= 2 survive mod 2."""
import itertools
from math import comb, factorial
import r1661_pairint as P

def setparts(s):
    s = list(s)
    if not s: yield []; return
    first, rest = s[0], s[1:]
    for p in setparts(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p

def main():
    for N in (5, 6):
        P.N = N
        T = P.form_of(lambda y: (comb(bin(y).count('1'), 4) % 2) / 2)
        bad = sum(T[idx] != (1 if len(set(idx)) == 4 else 0) for idx in itertools.product(range(N), repeat=4))
        lucas = sum((comb(m, 4) % 2) != ((m >> 2) & 1) for m in range(64))
        # inclusion-exclusion: J4[idx] = sum over set partitions pi of {0,1,2,3} with idx constant on blocks of mu(pi) (mod 2)
        parts = list(setparts(range(4)))
        mu = {}
        for p in parts:
            m = 1
            for B in p: m *= (-1) ** (len(B) - 1) * factorial(len(B) - 1)
            mu[tuple(map(tuple, p))] = m % 2
        bad_ie = 0
        for idx in itertools.product(range(N), repeat=4):
            v = 0
            for p in parts:
                if all(len({idx[i] for i in B}) == 1 for B in p): v ^= mu[tuple(map(tuple, p))]
            bad_ie += v != (1 if len(set(idx)) == 4 else 0)
        surv = sum(mu.values())
        print('N = %d: T(e(sigma_4/2)) versus J4 mismatches %d; Lucas check mismatches %d (m < 64); inclusion-exclusion mismatches %d; surviving partitions mod 2: %d of %d' % (N, bad, lucas, bad_ie, surv, len(parts)))

if __name__ == '__main__':
    main()
