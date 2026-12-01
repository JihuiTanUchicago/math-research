"""Round 565b: geometric rank (Kopparty-Moshkovitz-Zuiddam) of {0,1} 3-tensors with antichain support versus slice cover.
|Z(F_p)| = sum_x p^(n - rank M_x), Z = {(x,y): T(x,y,.) = 0}; dim Z estimated from p in (13,17,19,23) by least squares on log|Z| vs log p;
GR = 2n - dim Z. Exact over the algebraic closure only asymptotically; integer-rounded estimate."""
import itertools, random, sys, math
def rank_mod(M, p):
    M = [row[:] for row in M]; r = 0; rows = len(M); cols = len(M[0]) if M else 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i][c] % p), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]; inv = pow(M[r][c], p - 2, p)
        for i in range(rows):
            if i != r and M[i][c] % p:
                f = M[i][c] * inv % p; M[i] = [(a - f * b) % p for a, b in zip(M[i], M[r])]
        r += 1
    return r
def countZ(T, n, p):
    tot = 0
    for x in itertools.product(range(p), repeat=n):
        M = [[sum(x[a] for a in range(n) if (a, b, k) in T) % p for k in range(n)] for b in range(n)]
        tot += p ** (n - rank_mod(M, p))
    return tot
def cover(T, n):
    sl = [(i, a) for i in range(3) for a in range(n)]
    for k in range(0, 3 * n + 1):
        for C in itertools.combinations(sl, k):
            if all(any(c[i] == a for i, a in C) for c in T): return k
def anti(P): return all(not (p != q and all(a <= b for a, b in zip(p, q))) for p in P for q in P)
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); trials = int(sys.argv[3]); ps = [13, 17, 19, 23]; st = {}
for _ in range(trials):
    P = []; order = list(itertools.product(range(n), repeat=3)); rng.shuffle(order)
    for c in order:
        if rng.random() < 0.6 and anti(P + [c]): P.append(c)
    T = set(P); sc = cover(T, n)
    xs = [math.log(p) for p in ps]; ys = [math.log(countZ(T, n, p)) for p in ps]
    mx, my = sum(xs) / 4, sum(ys) / 4; slope = sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / sum((a - mx) ** 2 for a in xs)
    gr = 2 * n - slope
    st[(sc, round(gr, 2))] = st.get((sc, round(gr, 2)), 0) + 1
    print(f'|T|={len(T)} cover={sc} GR~{gr:.2f}', flush=True)
print(sorted(st.items()))
