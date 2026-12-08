# Round 1532: (A) explicit constants of TRI-QUAD (bipartite block argument, exp(-Omega(n^2)) for triangle parity);
# (B) SPARSE-VDC functional versus CUBIC-BIAS for STS and random cubics (Monte Carlo).
import math, random, sys
from r1528_sts import rank, s, pi0
from r1530_coupling3 import sts, randcubic, cubic_sigma
p = math.exp(-2); L1 = -math.log(1 - p)
def log_bound(w, gamma=0.01):
    r = math.ceil(p * w / 2); c = math.ceil(p * w); t = r // 2
    # P(rank H[R,L] < t | sizes ok) <= 2^r (1-p)^((c-t)(r-t))
    lp = r * math.log(2) - (c - t) * (r - t) * L1
    bad = gamma * w + lp
    per = math.exp(-p * w / 8) + math.exp(-p * w / 4) + math.exp(-gamma * w) + 2 ** (-t / 2)
    good = w * math.log(per) if per < 1 else 0.0
    m = max(bad, good)
    return m + math.log(math.exp(bad - m) + math.exp(good - m))   # ln of E 2^(-rank/2)
def sparse_rank(mons, N, rng):
    S = []; H = set()
    for i in range(N):
        u = rng.random()
        if u < p: S.append(i); H.add(i)
        elif u < 2 * p: S.append(i)
    Sset = set(S); rows = {}
    for mon in mons:
        if len(mon) == 3 and all(v in Sset for v in mon):
            for i in range(3):
                c = mon[i]; a, b = [mon[j] for j in range(3) if j != i]
                if c in H:
                    rows[a] = rows.get(a, 0) ^ (1 << b); rows[b] = rows.get(b, 0) ^ (1 << a)
    return rank(list(rows.values()))
if __name__ == "__main__":
    print("(A) TRI-QUAD: ln E 2^(-rank/2) bound with w = floor((n - k)/3), adv <= exp(ln/2)")
    print("| n - k | w | ln bound | ln adv bound | TRI-GROUP ln adv |")
    print("|---|---|---|---|---|")
    for nk in (300, 600, 1000, 1500, 2000, 3000, 5000):
        w = nk // 3; lb = min(0.0, log_bound(w)); tg = (nk // 5) / 2 * math.log(0.923893)
        print("| %d | %d | %.1f | %.1f | %.1f |" % (nk, w, lb, lb / 2, tg))
    for nk in range(300, 20000, 10):
        if log_bound(nk // 3) / 2 < (nk // 5) / 2 * math.log(0.923893):
            print("TRI-QUAD beats TRI-GROUP from n - k = %d" % nk); break
    print("asymptotic coefficient: ln E <= -%.6f w^2 (1 + o(1))" % ((3 * p * p / 16) * L1 - 0))
    rng = random.Random(1532)
    print()
    print("(B) SPARSE-VDC functional E 2^(-rank M_h[S,S]/2) vs CUBIC-BIAS E (1 - pi0)^(sigma_h/2), 200 samples")
    print("| cubic | N | SPARSE-VDC | CUBIC-BIAS |")
    print("|---|---|---|---|")
    cases = [("STS m=6",) + sts(6), ("STS m=7",) + sts(7)]
    for N in (60, 120):
        cases.append(("random cubic dens 3",  randcubic(N, 3, rng), N))
    for name, mons, N in cases:
        T = 200
        a = sum(2 ** (-sparse_rank(mons, N, rng) / 2) for _ in range(T)) / T
        b = 0.0
        for _ in range(T):
            h = [1 if rng.random() < s else 0 for _ in range(N)]
            b += (1 - pi0) ** (cubic_sigma(mons, N, h) / 2)
        print("| %s | %d | %.3g | %.3g |" % (name, N, a, b / T))
