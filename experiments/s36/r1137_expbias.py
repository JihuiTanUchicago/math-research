"""Round 1137 (item 54): p-biased expected bias of monotone combining functions, exactly.
Restriction rho: each coordinate free with probability g (gamma), else fixed to 1 with probability p (else 0).
ExpBias_{g,p}(C) = E_rho max(P_p[C|rho = 1], P_p[C|rho = 0]); eta = ExpBias - 1/2 is the residual advantage in
O'Donnell-type amplification (smaller eta = stronger amplification). C is balanced under the p-biased measure.
Families: Tribes(b blocks of width w) at the p making it balanced; threshold Th_theta on k inputs at the p making it
(nearly) balanced (exact balance by randomising the threshold boundary)."""
import math
def tribes_eta(b, w, g):
    p = (1 - 0.5 ** (1.0 / b)) ** (1.0 / w)  # (1 - p^w)^b = 1/2
    # per block: distribution over states: 'sat' (all fixed 1), 'dead' (some fixed 0), alive with j free (j>=1, rest fixed 1)
    q1 = (1 - g) * p; q0 = (1 - g) * (1 - p)
    psat = q1 ** w
    palive = [math.comb(w, j) * g ** j * q1 ** (w - j) for j in range(1, w + 1)]
    # distribution over the product prod_{alive blocks} (1 - p^j): track as dict of log-product rounded -> prob, but exact
    # simpler: E[max(P,1-P)] where P = 1 - prod(1-p^j) given no sat block; with a sat block bias = 1.
    # enumerate counts of alive blocks of each type via DP over blocks with values aggregated in a fine grid of prod
    dist = {1.0: 1.0}  # prod value -> prob, conditioned on no sat so far (unnormalised, includes dead blocks)
    for _ in range(b):
        nd = {}
        for v, pr in dist.items():
            # dead or alive
            pdead = 1 - psat - sum(palive)
            key = v; nd[key] = nd.get(key, 0) + pr * pdead
            for j in range(1, w + 1):
                key = round(v * (1 - p ** j), 12); nd[key] = nd.get(key, 0) + pr * palive[j - 1]
        dist = nd
    pnosat = sum(dist.values())
    eb = (1 - pnosat) * 1.0 + sum(pr * max(1 - v, v) for v, pr in dist.items())
    return p, eb - 0.5
def thr_eta(k, g, p):
    # threshold theta chosen with randomised boundary so that C is balanced: C = 1 if S > t, or S == t with prob lam
    from math import comb
    pm = [comb(k, s) * p ** s * (1 - p) ** (k - s) for s in range(k + 1)]
    tail = 0; t = k
    while tail + pm[t] < 0.5: tail += pm[t]; t -= 1
    lam = (0.5 - tail) / pm[t]
    def Pone(a, F):  # a fixed ones, F free
        tot = 0
        for s in range(F + 1):
            pr = comb(F, s) * p ** s * (1 - p) ** (F - s); S = a + s
            tot += pr * (1 if S > t else (lam if S == t else 0))
        return tot
    eb = 0
    for F in range(k + 1):
        pF = comb(k, F) * g ** F * (1 - g) ** (k - F)
        for a in range(k - F + 1):
            pa = comb(k - F, a) * p ** a * (1 - p) ** (k - F - a)
            P = Pone(a, F); eb += pF * pa * max(P, 1 - P)
    return eb - 0.5
def main():
    for g in (0.1, 0.02):
        print(f"gamma={g}")
        for (b, w) in [(4, 2), (8, 3), (16, 4), (32, 5), (64, 6), (128, 7), (256, 8)]:
            p, e = tribes_eta(b, w, g)
            print(f"  Tribes b={b} w={w} k={b*w} p={p:.4f} eta={e:.5f} eta*sqrt(k)={e*math.sqrt(b*w):.3f} eta*k={e*b*w:.3f}", flush=True)
        for k in (8, 16, 32, 64, 128, 256):
            for p in (0.5, 0.1, 0.02):
                if p * k < 1: continue
                e = thr_eta(k, g, p)
                print(f"  Threshold k={k} p={p} eta={e:.5f} eta*sqrt(k)={e*math.sqrt(k):.3f}", flush=True)
if __name__ == '__main__': main()
