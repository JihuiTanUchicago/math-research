"""Round 1131 (item 53): equal-weight KW game of CLIQUE slices. X = graphs on m vertices with e edges containing a
k-clique, Y = k-free graphs with e edges. A fooling set is a set of pairs (x, y) in X x Y such that for two distinct pairs
(x, y), (x', y') no edge is a valid answer for both (x, y') and (x', y) (valid answer for (a, b): edge in a, not in b);
its size S gives the lower bound log2 S on the number of leaves, i.e. ceil(log2 S) on the KW communication complexity
(= formula depth of the slice). Greedy search with random orders; edges as bitmasks."""
import itertools, random, math, sys
def graphs(m, k, e):
    E = list(itertools.combinations(range(m), 2)); idx = {p: i for i, p in enumerate(E)}
    cl = [sum(1 << idx[q] for q in itertools.combinations(S, 2)) for S in itertools.combinations(range(m), k)]
    X, Y = [], []
    for c in itertools.combinations(range(len(E)), e):
        g = sum(1 << i for i in c)
        (X if any(g & q == q for q in cl) else Y).append(g)
    return X, Y, len(E)
def greedy(X, Y, tries, seed):
    rnd = random.Random(seed); best = []
    pairs = [(x, y) for x in X for y in Y]  # every pair is a legal KW instance (x != y, equal weight)
    for t in range(tries):
        rnd.shuffle(pairs); F = []
        for (x, y) in pairs:
            ok = True
            for (a, b) in F:
                if (x & ~b) and (a & ~y):  # some answer valid for (x,b) and some for (a,y): need a COMMON answer edge
                    pass
                if (x & ~b) & (a & ~y) == 0 and True:
                    continue  # no common answer for the crossed pairs -> compatible with fooling property
                ok = False; break
            if ok: F.append((x, y))
        if len(F) > len(best): best = F
    return best
def main():
    for (m, k, e, tries) in [(5, 3, 4, 20), (5, 3, 5, 20), (6, 3, 6, 4), (6, 3, 7, 3)]:
        X, Y, n = graphs(m, k, e)
        if len(X) * len(Y) > 3_000_000:
            rnd = random.Random(1); Xs = rnd.sample(X, min(len(X), 600)); Ys = rnd.sample(Y, min(len(Y), 600))
        else: Xs, Ys = X, Y
        F = greedy(Xs, Ys, tries, m * 100 + e)
        S = len(F)
        print(f"m={m} k={k} e={e} n={n}: |X|={len(X)} |Y|={len(Y)} (searched {len(Xs)}x{len(Ys)}) fooling set size={S} "
              f"-> KW depth >= ceil(log2 S)={math.ceil(math.log2(S)) if S>1 else 0}; trivial upper bound ceil(log2 n)+ O(log^2 n)-type; "
              f"note log2 n={math.log2(n):.2f}", flush=True)
if __name__ == '__main__': main()
