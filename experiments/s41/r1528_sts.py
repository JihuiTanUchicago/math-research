# Round 1528: projective Steiner triple system cubic P(x) = sum over lines {a, b, a+b} of PG(m-1, 2).
# Computes sigma_h = rank of rows supp(h) of M_h (M_h(j, k) = h(j xor k), j != k nonzero) for random h ~ Bernoulli(s),
# and the clean matching number of link graphs.
import random, math, sys
def rank(rows):
    piv = {}
    r = 0
    for v in rows:
        while v:
            hb = v.bit_length() - 1
            if hb in piv: v ^= piv[hb]
            else: piv[hb] = v; r += 1; break
    return r
p = math.exp(-2); s = 2*p*(1-p); ps = p*p/(p*p+(1-p)**2); pi0 = 2*ps*(1-ps)
def sigma(m, h):
    G = 1 << m
    S = [j for j in range(1, G) if h[j]]
    rows = []
    for j in S:
        v = 0
        for k in range(1, G):
            if k != j and h[j ^ k]: v |= 1 << k
        rows.append(v)
    return len(S), rank(rows)
if __name__ == "__main__":
    random.seed(1528)
    print("| m | N | trials | mean |S| | mean sigma | min sigma - |S| (odd |S|) | min sigma - |S| (even |S|) | mean sigma/|S| | log of E_h (1-pi0)^(sigma/2) / N |")
    print("|---|---|---|---|---|---|---|---|---|")
    for m in range(5, 12):
        G = 1 << m; N = G - 1; T = 200 if m <= 9 else 60
        tot = 0; totS = 0; mo = 10**9; me = 10**9; rat = 0; Eb = 0
        for _ in range(T):
            h = [0] + [1 if random.random() < s else 0 for _ in range(N)]
            a, b = sigma(m, h)
            totS += a; tot += b
            if a % 2: mo = min(mo, b - a)
            else: me = min(me, b - a)
            rat += b / max(a, 1); Eb += (1 - pi0) ** (b / 2)
        print("| %d | %d | %d | %.1f | %.1f | %d | %d | %.4f | %.5f |" % (m, N, T, totS/T, tot/T, mo, me, rat/T, math.log(Eb/T)/N))
