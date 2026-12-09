"""Round 1647 (R688 (ii)): linear forms mod 2^j in the edge variables, exact checks at n = 5 (N = 10).
L(x) = sum c_e x_e mod M, M = 2^j. phi_null(t) = prod_e (1 - p + p w^(t c_e)), phi_K(t) = prod_(e in E(K)) w^(t c_e)
prod_(e not in E(K)) (1 - p + p w^(t c_e)), w = exp(2 pi i / M).
Checks: (1) the law of L under both models from the characters equals brute-force enumeration;
(2) phi_K(t) = phi_null(t) whenever E(K) misses A_t = {e : t c_e != 0 mod M};
(3) adv(g o L) <= TV(L) <= (1/2) sum over t != 0 abs(phi_null(t) - E_K phi_K(t)) for every g (TV computed exactly)."""
import itertools, math, cmath, random

def _main():
    rng = random.Random(1647); n = 5; E = list(itertools.combinations(range(n), 2)); N = len(E)
    bad = [0, 0, 0]; cases = 0
    for trial in range(12):
        j = rng.choice((2, 3)); M = 2 ** j; p = rng.choice((0.2, 0.5)); k = rng.choice((2, 3))
        c = [rng.randrange(M) if rng.random() < 0.6 else 0 for _ in range(N)]
        w = [cmath.exp(2j * math.pi * t / M) for t in range(M)]
        Ks = [set(itertools.combinations(K, 2)) for K in itertools.combinations(range(n), k)]
        a = [0.0] * M; b = [0.0] * M
        for x in range(1 << N):
            wt = bin(x).count('1'); L = sum(c[i] for i in range(N) if x >> i & 1) % M
            a[L] += p ** wt * (1 - p) ** (N - wt)
            for KE in Ks:
                if all(x >> i & 1 for i, e in enumerate(E) if e in KE):
                    free = N - len(KE); wf = wt - len(KE)
                    b[L] += p ** wf * (1 - p) ** (free - wf) / len(Ks)
        phin = [1.0 + 0j] * M; phiK = [0j] * M
        for t in range(M):
            for i in range(N): phin[t] *= (1 - p + p * w[(t * c[i]) % M])
            for KE in Ks:
                v = 1 + 0j
                for i, e in enumerate(E):
                    v *= w[(t * c[i]) % M] if e in KE else (1 - p + p * w[(t * c[i]) % M])
                At = {E[i] for i in range(N) if (t * c[i]) % M}
                if not (At & KE) and abs(v - phin[t]) > 1e-12: bad[1] += 1
                phiK[t] += v / len(Ks)
        a2 = [sum(phin[t] * w[(-t * r) % M] for t in range(M)).real / M for r in range(M)]
        b2 = [sum(phiK[t] * w[(-t * r) % M] for t in range(M)).real / M for r in range(M)]
        if max(abs(x - y) for x, y in zip(a + b, a2 + b2)) > 1e-12: bad[0] += 1
        tv = sum(abs(x - y) for x, y in zip(a, b)) / 2
        bound = sum(abs(phin[t] - phiK[t]) for t in range(1, M)) / 2
        best = max(abs(sum((a[r] - b[r]) * g[r] for r in range(M))) / 2 for g in itertools.product((-1, 1), repeat=M))
        if best > tv + 1e-12 or tv > bound + 1e-12: bad[2] += 1
        cases += 1
    print('cases', cases, 'failures (1)', bad[0], '(2)', bad[1], '(3)', bad[2])

if __name__ == '__main__':
    _main()
