# Round 1247: test Lemma PL1 chain on random monotone DNFs/CNFs and thresholds.
# phi'(q)=sum_i Inf_i, Inf_i = mu_q(h_i), h_i = g(x^{i=1}) - g(x^{i=0}) (pivot indicator)
# phi''(q) = sum_i sum_j hhat_i(j)/sigma; level-1 constant K(h) = W1(h)/(mu^2 log(e/mu)).
# Reports: max q*K over all pivot indicators (empirical level-1 constant times q, for q<=1/2),
#          max ratio R = |phi''| q(1-q) / (sqrt(M) phi' sqrt(log(e M / phi'))).
import numpy as np, itertools, random, math, sys
random.seed(1247); np.random.seed(1247)
def table_dnf(M, terms):
    X = ((np.arange(2**M)[:,None] >> np.arange(M)) & 1).astype(bool)
    g = np.zeros(2**M, bool)
    for T in terms: g |= X[:, T].all(axis=1)
    return X, g.astype(float)
def analyse(X, g, M, q):
    s = math.sqrt(q*(1-q)); k = X.sum(1)
    w = q**k * (1-q)**(M-k)
    idx = np.arange(2**M)
    phi1 = 0.0; phi2 = 0.0; maxK = 0.0
    for i in range(M):
        b = 1 << i
        lo = idx[(idx & b) == 0]
        h = g[lo | b] - g[lo]           # function of other coords
        wl = w[lo] / (1-q)              # marginal on other coords
        mu = (h*wl).sum()
        if mu <= 0: continue
        phi1 += mu
        Xl = X[lo]
        tot = 0.0; W1 = 0.0
        for j in range(M):
            if j == i: continue
            chi = (Xl[:, j] - q)/s
            c = (h*chi*wl).sum()
            tot += c; W1 += c*c
        phi2 += tot/s
        if mu < 1: maxK = max(maxK, W1/(mu*mu*math.log(math.e/mu)))
    return phi1, phi2, maxK
def rnd_terms(M, mode):
    t = random.randint(1, 3*M); out=[]
    for _ in range(t):
        wdt = random.randint(1, max(1, M//2)) if mode else random.choice([1,2,2,3,3,4])
        out.append(random.sample(range(M), min(wdt, M)))
    return out
res = []
for M in [8, 10, 12]:
    worstR = 0; worstqK = 0; info=None
    fams = []
    for _ in range(40 if M < 12 else 20):
        fams.append(('dnf', rnd_terms(M, random.random() < .5)))
    for r in range(1, M+1):  # thresholds: DNF of all r-subsets
        fams.append(('thr%d' % r, [list(c) for c in itertools.combinations(range(M), r)]))
    for name, T in fams:
        X, g = table_dnf(M, T)
        for neg in [False, True]:
            gg = (1 - g[::-1]) if neg else g     # dual (CNF) function: monotone
            for q in [0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 0.95]:
                p1, p2, K = analyse(X, gg, M, q)
                if p1 < 1e-12: continue
                R = abs(p2)*q*(1-q)/(math.sqrt(M)*p1*math.sqrt(math.log(math.e*M/p1)))
                qmin = min(q, 1-q)
                if R > worstR: worstR, info = R, (name, neg, q)
                worstqK = max(worstqK, qmin*K)
    print(f"M={M}: max R = {worstR:.4f} at {info}; max min(q,1-q)*K_emp = {worstqK:.4f}", flush=True)
