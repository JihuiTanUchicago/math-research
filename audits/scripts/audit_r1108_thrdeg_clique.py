# Auditor script (run 59) for proofs/CLIQUE_THRESHOLD_DEGREE_CLAUDE.md (R252). Standard library only, no networkx.
#  1. parity_L is a projection of (L+1)-Clique on 2L vertices: exhaustive, L = 1..9 (own bitmask max-clique).
#  2. Counterexample to "thrdeg(K-Clique on N vertices) >= min(K - 1, N/2)": K = N is an AND (degree 1); checked N = 3..6.
#  3. Universal-vertex reduction: K-Clique_N restricted to (K-m)-Clique_(N-m); corrected bound min(K - 1, N - K + 1):
#     parity_L obtained from K-Clique on N vertices for all N <= 9, 2 <= K <= N, L = min(K - 1, N - K + 1), exhaustive.
import itertools
def omega(adj):
    best = 0
    def rec(size, cand):
        nonlocal best
        if size > best: best = size
        while cand:
            if size + bin(cand).count('1') <= best: return
            v = cand.bit_length() - 1; cand &= ~(1 << v); rec(size + 1, cand & adj[v])
    rec(0, (1 << len(adj)) - 1); return best
def gadget(L, a):
    V = [(0, 0)] + [(j, s) for j in range(1, L) for s in (0, 1)] + [(L, 1)]
    def e(p, q):
        (j, s), (j2, t) = sorted((p, q))
        if j == j2: return False
        return t == s ^ a[j] if j2 == j + 1 else True
    return V, e
def adj_of(n, e):
    adj = [0] * n
    for i in range(n):
        for j in range(n):
            if i != j and e(i, j): adj[i] |= 1 << j
    return adj
bad = 0
for L in range(1, 10):
    for a in itertools.product((0, 1), repeat=L):
        V, e = gadget(L, a); assert len(V) == 2 * L
        bad += (omega(adj_of(len(V), lambda i, j: e(V[i], V[j]))) >= L + 1) != (sum(a) % 2 == 1)
print("1. walk gadget, L = 1..9, all inputs: mismatches =", bad)
for N in range(3, 7):
    E = list(itertools.combinations(range(N), 2)); ok = True
    for bits in itertools.product((0, 1), repeat=len(E)):
        ok &= (sum(bits) - len(E) + 0.5 > 0) == all(bits)       # N-Clique on N vertices = AND of all edges
    print("2. N = %d: N-Clique is sign-represented by the degree-1 polynomial sum(e) - C(N,2) + 1/2: %s; claimed lower bound min(K-1, N/2) = %s"
          % (N, ok, min(N - 1, N / 2)))
bad = 0; cases = 0
for N in range(2, 10):
    for K in range(2, N + 1):
        L = min(K - 1, N - K + 1); m = K - 1 - L                # m universal vertices, N - m - 2L isolated ones
        assert L >= 1 and m >= 0 and N - m - 2 * L >= 0
        for a in itertools.product((0, 1), repeat=L):
            V, e = gadget(L, a); n0 = len(V)
            def E(i, j):
                if i >= n0 + m or j >= n0 + m: return False     # isolated padding
                if i >= n0 or j >= n0: return True              # universal vertices
                return e(V[i], V[j])
            bad += (omega(adj_of(N, E)) >= K) != (sum(a) % 2 == 1); cases += 1
print("3. parity_L from K-Clique on N vertices with L = min(K-1, N-K+1), all 2 <= K <= N <= 9: %d instances, mismatches = %d" % (cases, bad))
