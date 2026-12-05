# Round 1075: ceiling of the single-direction slice-code argument.
# The argument gives rank(T) >= N_q(k, D) (k = dim of the slice space, D = min slice rank).
# Gilbert-Varshamov (linear codes): an [N, k, >= D]_q code exists if sum_{i<D} C(N-1,i)(q-1)^i < q^{N-k}.
# Exact finite search for the least such N (upper bound on N_q(k, D)), and the asymptotic ratio rho_q(t) = N/k at D = t k.
from math import comb, log
def gv_len(k, D, q):
    N = max(k, D)
    while True:
        s = sum(comb(N-1, i)*(q-1)**i for i in range(D))
        if s < q**(N-k): return N
        N += 1
def Hq(x, q):
    if x <= 0: return 0.0
    if x >= 1: return log(q-1, q)
    return x*log(q-1, q) - x*log(x, q) - (1-x)*log(1-x, q)
def rho(t, q):
    # least ratio a = N/k with 1/a <= 1 - Hq(t/a), t/a < 1 - 1/q
    lo, hi = t/(1-1/q) + 1e-12, 1e4
    for _ in range(300):
        mid = (lo+hi)/2
        if 1/mid <= 1 - Hq(t/mid, q): hi = mid
        else: lo = mid
    return hi
for q in [2, 3]:
    print(f"q={q}: asymptotic GV ratio rho_q(t)/t (upper bound on the gain N_q(k,tk)/D):")
    for t in [1, 2, 4, 8, 16, 64, 256]:
        r = rho(t, q)
        print(f"  t={t:4d}: rho={r:.4f}, rho/t={r/t:.4f}  (limit q/(q-1)={q/(q-1):.4f})")
print("finite GV lengths, q=2 (k, D, N_GV, N_GV/D):")
for k, D in [(20,20),(40,40),(40,160),(60,60),(60,600)]:
    N = gv_len(k, D, 2); print(f"  k={k} D={D} N<= {N} ratio {N/D:.4f}")
