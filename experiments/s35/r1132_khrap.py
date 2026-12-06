"""Round 1132 (item 53): swap-Khrapchenko bound for CLIQUE slices. For A = e-edge graphs with a k-clique, B = k-free
e-edge graphs, S = pairs (x, y) in A x B with y = x - {f} + {g} (one edge moved), the formula size of the e-slice
satisfies L >= |S|^2 / (|A| |B| e (n - e)) (Section 3 of proofs/CLIQUE_SLICE_KW_CLAUDE.md). Also the restricted choice
A1 = graphs in A with exactly one k-clique, which raises |S|/|A|."""
import itertools, math
def run(m, k, e):
    E = list(itertools.combinations(range(m), 2)); n = len(E); idx = {p: i for i, p in enumerate(E)}
    cl = [sum(1 << idx[q] for q in itertools.combinations(S, 2)) for S in itertools.combinations(range(m), k)]
    def ncl(g): return sum(1 for q in cl if g & q == q)
    A, B = [], set()
    for c in itertools.combinations(range(n), e):
        g = sum(1 << i for i in c)
        (A.append(g) if ncl(g) else B.add(g))
    S = 0; S1 = 0; A1 = 0
    for x in A:
        one = (ncl(x) == 1); A1 += one
        for f in range(n):
            if not x >> f & 1: continue
            for h in range(n):
                if x >> h & 1: continue
                y = (x & ~(1 << f)) | (1 << h)
                if y in B:
                    S += 1; S1 += one
    w = e
    bound = S * S / (len(A) * len(B) * w * (n - w))
    bound1 = S1 * S1 / (A1 * len(B) * w * (n - w)) if A1 else 0
    return n, len(A), len(B), S, bound, A1, S1, bound1
for (m, k, e) in [(5, 3, 4), (5, 3, 5), (6, 3, 5), (6, 3, 6), (6, 3, 7), (6, 3, 8), (6, 4, 8), (6, 4, 9), (6, 4, 10), (6, 4, 11)]:
    n, a, b, S, bd, a1, s1, bd1 = run(m, k, e)
    print(f"m={m} k={k} e={e} n={n}: |A|={a} |B|={b} |S|={S} bound={bd:.2f}; A1(one clique)={a1} S1={s1} bound1={bd1:.2f}; "
          f"cap e(n-e)={e*(n-e)}, n={n}", flush=True)
