#!/usr/bin/env python3
"""Second AI audit, run 160: papers/invariant_lower_bound.tex, Sections 2-4 (Steps 1-3).
Independent end-to-end test of the Fourier reduction and of Lemma 'ineq' / Proposition 'avg'
on H_g-invariant triples T1 + T2 + T3 = Q_C over F_2 (general code, every g).
Usage: python3 audit_invariant_lb_fourier.py   (standard library only)"""
import random, itertools, math
random.seed(160)

def make_field(p):
    d = 1
    while pow(2, d, p) != 1: d += 1
    n = (1 << d) - 1
    for poly in range(1 << d, 1 << (d + 1)):
        exp = [1]; x = 1
        for _ in range(n):
            x <<= 1
            if x >> d: x ^= poly
            exp.append(x)
            if x == 1: break
        if len(exp) == n + 1 and exp[-1] == 1 and 0 not in exp and len(set(exp[:-1])) == n: break
    exp = exp[:-1]; log = {v: i for i, v in enumerate(exp)}
    mul = lambda a, b: 0 if a == 0 or b == 0 else exp[(log[a] + log[b]) % n]
    inv = lambda a: exp[(-log[a]) % n]
    zeta = exp[n // p]
    z = [1]
    for _ in range(p - 1): z.append(mul(z[-1], zeta))
    assert len(set(z)) == p and mul(z[-1], zeta) == 1
    return mul, inv, z

def rankK(M, mul, inv):
    M = [row[:] for row in M]; r = 0
    for c in range(len(M[0]) if M else 0):
        piv = next((i for i in range(r, len(M)) if M[i][c]), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]; iv = inv(M[r][c])
        M[r] = [mul(iv, x) for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [x ^ mul(f, y) for x, y in zip(M[i], M[r])]
        r += 1
    return r

def rank2(rows):
    rows = list(rows); r = 0
    while rows:
        v = rows.pop()
        if not v: continue
        r += 1; lb = v & -v
        rows = [w ^ v if w & lb else w for w in rows]
    return r

def run(p, forms, g, trials=3, nP=4000):
    mul, inv, z = make_field(p)
    lg = forms[g]
    e = next(c for c in itertools.product(range(p), repeat=2) if (lg[0]*c[0]+lg[1]*c[1]) % p == 1)
    h = next(c for c in itertools.product(range(p), repeat=2) if (lg[0]*c[0]+lg[1]*c[1]) % p == 0 and c != (0, 0))
    ks = [k for k in range(4) if k != g]
    mu = [(forms[k][0]*e[0]+forms[k][1]*e[1]) % p for k in ks]
    nu = [(forms[k][0]*h[0]+forms[k][1]*h[1]) % p for k in ks]
    assert all(nu)
    Q = set((a, tuple((mu[i]*a+nu[i]*b) % p for i in range(3))) for a in range(p) for b in range(p))
    # independent check that Q is the code form: labels (l_1(c),..,l_4(c))
    code = set(tuple((f[0]*c0+f[1]*c1) % p for f in forms) for c0 in range(p) for c1 in range(p))
    assert set((w[g], tuple(w[k] for k in ks)) for w in code) == Q and len(Q) == p*p
    plane = [r for r in itertools.product(range(p), repeat=3) if sum(n*x for n, x in zip(nu, r)) % p == 0]
    tau = lambda r: sum(m*x for m, x in zip(mu, r)) % p
    # Lemma 'forms'
    for f1, f2 in itertools.combinations([lambda r: r[0], lambda r: r[1], lambda r: r[2], tau], 2):
        assert len(set((f1(r), f2(r)) for r in plane)) == p*p
    def orbit(X):
        out = set()
        for t in range(p):
            for (a, u) in X: out ^= {(a, tuple((u[i]+nu[i]*t) % p for i in range(3)))}
        return out
    def fourier(T):
        F = {}
        for a in range(p):
            ent = [u for (aa, u) in T if aa == a]
            for r in itertools.product(range(p), repeat=3):
                s = 0
                for u in ent: s ^= z[(-(r[0]*u[0]+r[1]*u[1]+r[2]*u[2])) % p]
                F[a, r] = s
        return F
    stats = []
    for trial in range(trials):
        A = [random.randrange(3) for _ in range(p)]
        def noise():
            X = set((random.randrange(p), tuple(random.randrange(p) for _ in range(3))) for _ in range(random.randrange(0, 4)))
            return orbit(X)
        N, N2 = noise(), noise()
        T = [set(x for x in Q if A[x[0]] == i) for i in range(3)]
        T[0] ^= N; T[1] ^= N; T[1] ^= N2; T[2] ^= N2
        assert T[0] ^ T[1] ^ T[2] == Q
        for Ti in T: assert orbit(Ti) == Ti          # p odd: orbit sum of an invariant tensor is itself
        FQ = fourier(Q)
        for (a, r), v in FQ.items():
            assert v == (z[(-a*tau(r)) % p] if r in plane else 0)
        dims = []
        for i in range(3):
            F = fourier(T[i])
            assert all(v == 0 for (a, r), v in F.items() if r not in plane)
            j, l = [x for x in range(3) if x != i]
            rows = {}
            for (a, u) in T[i]:
                rows[a, u[i]] = rows.get((a, u[i]), 0) | 1 << (u[j]*p+u[l])
            rk = rank2(rows.values())
            d = {}
            for rho in range(p):
                line = [r for r in plane if r[i] == rho]
                assert len(line) == p
                d[rho] = rankK([[F[a, r] for r in line] for a in range(p)], mul, inv)
            assert rk == sum(d.values()), (rk, d)
            dims.append(d)
        cost = sum(sum(d.values()) for d in dims)
        best = 0
        for _ in range(nP):
            kind = random.randrange(3)
            if kind == 0:   # one point per value of tau, random subset
                P = [random.choice([r for r in plane if tau(r) == c]) for c in range(p) if random.random() < 0.7]
            elif kind == 1:  # a full line of one class
                i = random.randrange(3); rho = random.randrange(p); P = [r for r in plane if r[i] == rho]
            else:            # few points
                P = []
                for r in random.sample(plane, 3):
                    if tau(r) not in [tau(q) for q in P]: P.append(r)
            if not P: continue
            assert len(set(tau(r) for r in P)) == len(P)
            rhs = sum(dims[i][rho] for i in range(3) for rho in set(r[i] for r in P))
            assert len(P) <= rhs, (P, rhs)
            ratio = len(P) / max(len(set(r[i] for r in P)) for i in range(3))
            assert cost >= p*ratio - 1e-9
            best = max(best, p*ratio)
        assert cost >= p**(2-math.log(2, 3))/3
        stats.append((cost, [sum(d.values()) for d in dims], round(best, 2)))
    return stats

if __name__ == '__main__':
    for p in (3, 5, 7):
        for lam in (2, 3, 4):
            if lam % p in (0, 1): continue
            forms = [(1, 0), (0, 1), (1, 1), (1, lam % p)]
            for g in range(4):
                print('p', p, 'lambda', lam, 'g', g + 1, 'cost, block ranks, best p|P|/max:', run(p, forms, g))
    # a code not of the form (a, b, a+b, a+lambda b) in these coordinates
    print('p 7 forms (1,3),(2,1),(1,1),(4,1) g 2:', run(7, [(1, 3), (2, 1), (1, 1), (4, 1)], 1))
    print('ALL CHECKS PASSED')
