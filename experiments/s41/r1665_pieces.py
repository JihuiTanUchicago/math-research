"""Round 1665: identify the |U| >= 2 parts of the closed form of R706 as pair pieces.
j = 1, S = {a, b}: part2 = sum over u < v in L' of E_{abuv} versus REAL(S(E_ab, A_L')) (E_ab, A_L' alternating; L' = L minus S).
j = 2, S = {a}: part2 = sum over u < v in L' of E_{auv} versus REAL(S(diag e_a, A_L')); part3 = sum over u < v < w in L' of E_{auvw}."""
import itertools
from r1664_slicefit import realS

def E(N, V):
    return {idx: 1 if set(idx) == set(V) else 0 for idx in itertools.product(range(N), repeat=4)}

def main():
    for N in (4, 5, 6):
        bad1 = bad2 = cnt = 0; d3 = 0
        for Lsize in range(1, N + 1):
            for Ls in itertools.combinations(range(N), Lsize):
                for a, b in itertools.combinations(range(N), 2):
                    Lp = [u for u in Ls if u not in (a, b)]
                    part = {idx: 0 for idx in itertools.product(range(N), repeat=4)}
                    for u, v in itertools.combinations(Lp, 2):
                        for k, x in E(N, (a, b, u, v)).items(): part[k] ^= x
                    Eab = [[1 if {i, j} == {a, b} else 0 for j in range(N)] for i in range(N)]
                    A = [[1 if (i != j and i in Lp and j in Lp) else 0 for j in range(N)] for i in range(N)]
                    R = realS(N, Eab, A); cnt += 1
                    bad1 += any(R[k] != part[k] for k in part)
                if N > 5: continue
                for a in range(N):
                    Lp = [u for u in Ls if u != a]
                    part = {idx: 0 for idx in itertools.product(range(N), repeat=4)}
                    for u, v in itertools.combinations(Lp, 2):
                        for k, x in E(N, (a, u, v)).items(): part[k] ^= x
                    Da = [[1 if i == j == a else 0 for j in range(N)] for i in range(N)]
                    A = [[1 if (i != j and i in Lp and j in Lp) else 0 for j in range(N)] for i in range(N)]
                    R = realS(N, Da, A)
                    bad2 += any(R[k] != part[k] for k in part)
        print('N =', N, 'j = 1 pair identification failures:', bad1, 'of', cnt, '; j = 2 (N <= 5) failures:', bad2)

if __name__ == '__main__':
    main()
