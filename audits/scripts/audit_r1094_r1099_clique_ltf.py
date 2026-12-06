# Auditor script (run 58) for proofs/CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md (R241 to R245).
# Standard library only; independent of experiments/s31 (no networkx).
# Modes:
#   proj     Lemma 1, Lemma 5, Lemma 3: exhaustive comparison of omega(G) >= K with the function (own max-clique)
#   regular  Section 5 padding applied to the Lemma 1 graph and to the Lemma 3 graph: degrees and omega
#   lemmaA   (about 80 s) exact probability (integer weights, generating functions) that an LTF is non-constant after the block
#            restriction, maximised over all thresholds, against the bound 3k(k+1)/sqrt(L) and against the sharper
#            intermediate bound of the proof
#   lemmaB   number of LTFs on k <= 3 bits (bound 2^(k^2)) and the final arithmetic of the theorem
import sys, itertools, math, random
from fractions import Fraction

def omega(adj):
    """max clique size; adj = list of bitmasks"""
    n = len(adj); best = 0
    def rec(size, cand):
        nonlocal best
        if size > best: best = size
        while cand:
            if size + bin(cand).count('1') <= best: return
            v = cand.bit_length() - 1
            cand &= ~(1 << v)
            rec(size + 1, cand & adj[v])
    rec(0, (1 << n) - 1)
    return best

def to_adj(V, edge):
    n = len(V); adj = [0] * n
    for i in range(n):
        for j in range(i):
            if edge(V[i], V[j]):
                adj[i] |= 1 << j; adj[j] |= 1 << i
    return adj

# ---------- Lemma 1 / Lemma 5 graph (two = False: one address class and x on u_b - v(0,0,0)) ----------
def andreev_graph(k1, k2, L, x, a, two):
    k = k1 + k2
    V = []
    if two:
        V += [('u1', b) for b in itertools.product((0, 1), repeat=k1)]
        V += [('u2', b) for b in itertools.product((0, 1), repeat=k2)]
    else:
        V += [('u', b) for b in itertools.product((0, 1), repeat=k)]
    for i in range(k):
        V.append(('v', i, 0, 0))
        for j in range(1, L + 1):
            V += [('v', i, j, 0), ('v', i, j, 1)]
    def cls(p): return p[:1] if p[0] != 'v' else p[:3]
    def edge(p, q):
        if cls(p) == cls(q): return False
        if p[0] == 'v' and q[0] != 'v': p, q = q, p
        if p[0] != 'v' and q[0] != 'v':          # u1 - u2
            if p[0] == 'u2': p, q = q, p
            return bool(x[p[1] + q[1]])
        if p[0] != 'v':                           # address - walk
            _, i, j, s = q
            if p[0] == 'u':
                if j == L and s != p[1][i]: return False
                if i == 0 and j == 0: return bool(x[p[1]])
                return True
            if j != L: return True
            if p[0] == 'u1': return s == p[1][i] if i < k1 else True
            return s == p[1][i - k1] if i >= k1 else True
        _, i, j, s = p; _, i2, j2, t = q
        if i == i2 and abs(j - j2) == 1:
            if j > j2: j, s, j2, t = j2, t, j, s
            return t == s ^ a[i][j2 - 1]
        return True
    K = (2 if two else 1) + k * (L + 1)
    return V, edge, K

def andreev_inputs(k, L):
    B = list(itertools.product((0, 1), repeat=k))
    for xs in itertools.product((0, 1), repeat=len(B)):
        x = dict(zip(B, xs))
        for fl in itertools.product((0, 1), repeat=k * L):
            a = [fl[i * L:(i + 1) * L] for i in range(k)]
            yield x, a, x[tuple(sum(r) % 2 for r in a)]

# ---------- Lemma 3 graph ----------
def ip_graph(m, x, y):
    V = [('v', 0, 0)] + [('v', i, s) for i in range(1, m) for s in (0, 1)] + [('v', m, 1)]
    V += [('m', i, s, c) for i in range(m) for s in (0, 1) for c in (0, 1)]
    def edge(p, q):
        if p[:2] == q[:2]: return False
        if p[0] == 'm' and q[0] == 'v': p, q = q, p
        if p[0] == 'v' and q[0] == 'm':
            _, i, s = p; _, i2, s2, c = q
            if i2 == i: return s2 == s and x[i] == c
            if i2 + 1 == i: return s == (s2 ^ y[i2] if c else s2)
        return True
    return V, edge, 2 * m + 1

# ---------- Section 5 padding ----------
def pad(V, edge, sz=2):
    # sz = 2: Section 5 (Z, Z' perfect matchings); sz = 3: Section 11 (Z, Z' disjoint triangles)
    V = list(V)
    while len(V) % sz: V.append(('dummy', len(V)))
    N0 = len(V); t = N0
    def e0(p, q): return False if 'dummy' in (p[0], q[0]) else edge(p, q)
    W = [('p', i, s) for i in range(N0) for s in (0, 1)] + [('Z', i) for i in range(t)] + [('Zp', i) for i in range(t)] + [('w',)]
    def E(P, Q):
        a, b = P[0], Q[0]
        if a == 'p' and b == 'p':
            if P[1] == Q[1]: return False
            return e0(V[P[1]], V[Q[1]]) == (P[2] == Q[2])
        if 'w' in (a, b): return 'p' in (a, b)
        if a == 'p' or b == 'p':
            if b == 'p': P, Q = Q, P
            return (Q[0] == 'Z') == (P[2] == 0)
        if a == b: return P[1] // sz == Q[1] // sz        # disjoint K_sz inside Z and inside Z'
        return (P[1] - Q[1]) % t >= sz - 1                  # (t-sz+1)-regular bipartite circulant
    return W, E

def mode_proj():
    for (k, L) in [(1, 1), (1, 2), (1, 3), (2, 1), (2, 2)]:
        bad = tot = 0
        for x, a, val in andreev_inputs(k, L):
            V, edge, K = andreev_graph(k, 0, L, x, a, False)
            om = omega(to_adj(V, edge)); bad += (om >= K) != bool(val) or om > K; tot += 1
        print(f"Lemma 1 (k,L)=({k},{L}): N={len(V)} K={K} inputs={tot} mismatches={bad}", flush=True)
    for (k1, k2, L) in [(1, 1, 1), (1, 1, 2), (2, 1, 1), (1, 2, 1)]:
        bad = tot = 0
        for x, a, val in andreev_inputs(k1 + k2, L):
            V, edge, K = andreev_graph(k1, k2, L, x, a, True)
            om = omega(to_adj(V, edge)); bad += (om >= K) != bool(val) or om > K; tot += 1
        print(f"Lemma 5 (k1,k2,L)=({k1},{k2},{L}): N={len(V)} formula 2^k1+2^k2+k(2L+1)={2**k1+2**k2+(k1+k2)*(2*L+1)} K={K} inputs={tot} mismatches={bad}", flush=True)
    for m in (1, 2, 3, 4):
        bad = tot = 0
        for x in itertools.product((0, 1), repeat=m):
            for y in itertools.product((0, 1), repeat=m):
                V, edge, K = ip_graph(m, x, y)
                om = omega(to_adj(V, edge)); ip = sum(p * q for p, q in zip(x, y)) % 2
                bad += (om >= K) != bool(ip) or om > K; tot += 1
        print(f"Lemma 3 m={m}: N={len(V)} K={K} inputs={tot} mismatches={bad}", flush=True)

def mode_regular():
    def report(name, gen, sz=2):
        vals = {0: set(), 1: set()}; degbad = 0; tot = 0
        for V, edge, K, val in gen:
            W, E = pad(V, edge, sz); adj = to_adj(W, E); n = len(W)
            degbad += any(bin(r).count('1') != (n - 1) // 2 for r in adj)
            vals[val].add(omega(adj) - K); tot += 1
        print(f"{name}: N={n} K={K} inputs={tot} degree violations={degbad} omega-K for value 0: {sorted(vals[0])}, for value 1: {sorted(vals[1])}", flush=True)
    for (k, L) in [(1, 3), (2, 1)]:
        report(f"R242 padding of Lemma 1 (k,L)=({k},{L})",
               ((*andreev_graph(k, 0, L, x, a, False), val) for x, a, val in andreev_inputs(k, L)))
    for m in (2, 3):
        report(f"R243 padding of Lemma 3 m={m}",
               ((*ip_graph(m, x, y), sum(p * q for p, q in zip(x, y)) % 2)
                for x in itertools.product((0, 1), repeat=m) for y in itertools.product((0, 1), repeat=m)))
    for (k1, k2, L) in [(1, 1, 1), (1, 1, 2)]:
        report(f"R247 padding (triangles) of Lemma 5 (k1,k2,L)=({k1},{k2},{L})",
               ((*andreev_graph(k1, k2, L, x, a, True), val) for x, a, val in andreev_inputs(k1 + k2, L)), 3)

# ---------- Lemma A, exact ----------
def lemmaA_exact(v):
    """v = k blocks of nonnegative integer weights (negative weights reduce to this by a -> 1 - a).
    Returns max over integer thresholds theta of Pr_R[g|R not constant] (exact Fraction), and the proof's
    intermediate bound sum_i E[ [i attains max, M > 0] * min(1, (k+1) * LO(rank_i - 1)) ], LO(m) = C(m, m//2)/2^m."""
    k = len(v); L = len(v[0]); tot = sum(map(sum, v)); B = k * L + 2
    acc = [0] * (tot + 2)                      # acc[theta] = sum over live sets of #{fixed assignments: non-constant}
    inter = Fraction(0)
    for live in itertools.product(range(L), repeat=k):
        D = sum(v[i][live[i]] for i in range(k)); M = max(v[i][live[i]] for i in range(k))
        if M == 0: continue
        gf = 1
        for i in range(k):
            for j in range(L):
                if j != live[i]: gf += gf << (B * v[i][j])
        coef = [(gf >> (B * s)) & ((1 << B) - 1) for s in range(tot + 1)]
        pre = [0]
        for c in coef: pre.append(pre[-1] + c)
        # non-constant iff theta - D <= S < theta  (S + 0 < theta <= S + D)
        for theta in range(1, tot + 2):
            hi = min(theta, tot + 1); lo = max(theta - D, 0)
            if hi > lo: acc[theta] += pre[hi] - pre[lo]
        for i in range(k):
            if v[i][live[i]] == M:
                r = sum(1 for j in range(L) if v[i][j] >= M) - 1
                lo_ = Fraction(math.comb(r, r // 2), 2 ** r) if r > 0 else Fraction(1)
                inter += min(Fraction(1), (k + 1) * lo_)
    denom = L ** k * 2 ** (k * (L - 1))
    return Fraction(max(acc), denom), inter / L ** k

def mode_lemmaA():
    rnd = random.Random(58)
    fams = {
        'ones': lambda k, L: [[1] * L for _ in range(k)],
        'rand1-3': lambda k, L: [[rnd.randint(1, 3) for _ in range(L)] for _ in range(k)],
        'rand0-8': lambda k, L: [[rnd.randint(0, 8) for _ in range(L)] for _ in range(k)],
        'two-level': lambda k, L: [[1] * (L // 2) + [L] * (L - L // 2) for _ in range(k)],
        'staircase': lambda k, L: [[1 + j // 4 for j in range(L)] for _ in range(k)],
        'one heavy block': lambda k, L: [[(7 if i == 0 else 1)] * L for i in range(k)],
        'geom capped': lambda k, L: [[min(2 ** j, 64) for j in range(L)] for _ in range(k)],
        'sparse L/4': lambda k, L: [[rnd.randint(1, 2) if j < max(1, L // 4) else 0 for j in range(L)] for _ in range(k)],
        'sparse 1,L/2': lambda k, L: [[1 if j < (1 if i == 0 else L // 2) else 0 for j in range(L)] for i in range(k)],
    }
    worst = 0.0; worst2 = 0.0; worst3 = 0.0
    for k, Ls in [(1, (4, 16, 64, 144)), (2, (4, 16, 36)), (3, (4, 8))]:
        for L in Ls:
            for name, f in fams.items():
                v = f(k, L); p, inter = lemmaA_exact(v); bound = 3 * k * (k + 1) / math.sqrt(L)
                # Lemma A' of Section 10 (round 1100): sum_i 3(k+1) sqrt(f_i)/L, f_i = support size in block i
                bA = sum(3 * (k + 1) * math.sqrt(sum(1 for c in blk if c)) / L for blk in v)
                worst3 = max(worst3, float(p) / bA)
                worst = max(worst, float(p) / bound); worst2 = max(worst2, float(p) / float(inter) if inter else 0)
                print(f"k={k} L={L:4d} {name:16s} max_theta Pr = {float(p):.5f}  proof's intermediate bound = {float(inter):.5f}"
                      f"  3k(k+1)/sqrt(L) = {bound:.4f}  ok = {p <= inter and float(inter) <= bound + 1e-12}", flush=True)
    print(f"largest Pr / (3k(k+1)/sqrt L) = {worst:.4f}; largest Pr / intermediate bound = {worst2:.4f}; "
          f"largest Pr / (Lemma A' bound) = {worst3:.4f}")

def mode_lemmaB():
    for k in (1, 2, 3):
        fs = set(); pts = list(itertools.product((0, 1), repeat=k)); R = range(-3, 4)
        for w in itertools.product(R, repeat=k):
            for th2 in range(-2 * 3 * k - 1, 2 * 3 * k + 2):
                fs.add(tuple(2 * sum(a * b for a, b in zip(w, p)) >= th2 for p in pts))
        print(f"LTFs on {k} bits (weights in [-3,3]): {len(fs)} <= 2^(k^2) = {2 ** (k * k)}")
    # dichotomies of n points by affine halfspaces in R^d: <= 2 sum_{i<=d} C(n-1,i) <= 2^(k d + 1) for n = 2^k
    bad = 0
    for k in range(1, 9):
        for d in range(1, 40):
            bad += 2 * sum(math.comb(2 ** k - 1, i) for i in range(d + 1)) > 2 ** (k * d + 1)
    print("Cover count 2 sum_{i<=d} C(2^k - 1, i) <= 2^(kd+1): violations", bad)
    # final arithmetic: 1/2 <= 2^(S k^2 + k(S+k+1) + 1 - T)  implies  S >= (T - 2(k+1)^2)/(k(k+1))
    bad = 0
    for k in range(1, 30):
        for T in (2 ** k, 2 ** k + 5):
            S = 0
            while S * k * k + k * (S + k + 1) + 1 - T < -1: S += 1
            bad += S * k * (k + 1) < T - 2 * (k + 1) ** 2
            if S > 10 ** 6: break
    print("final arithmetic of the Theorem (k < 30): violations", bad)
    # Corollary: k1 = k2 = k/2, L = floor(sqrt(T)/k): N, K and the bound
    for k in (8, 12, 16, 20, 24, 40):
        T = 2 ** k; L = math.isqrt(T) // k; N = 2 * 2 ** (k // 2) + k * (2 * L + 1); K = 2 + k * (L + 1)
        s = math.sqrt(L) * (T - 2 * (k + 1) ** 2) / (6 * k * k * (k + 1) ** 2); M = N * (N - 1) // 2
        print(f"k={k}: L={L} N={N} (4 sqrt T = {4*2**(k//2)}) K={K} K/N={K/N:.3f} bound s >= {s:.3e}; M={M:.3e}; s/M={s/M:.3e}; "
              f"s*log2(N)^4.5/N^2.5={s*math.log2(N)**4.5/N**2.5:.4f}")

if __name__ == '__main__':
    {'proj': mode_proj, 'regular': mode_regular, 'lemmaA': mode_lemmaA, 'lemmaB': mode_lemmaB}[sys.argv[1]]()
