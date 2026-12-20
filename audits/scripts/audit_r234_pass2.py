#!/usr/bin/env python3
"""Auditor script, run 307 (2026-12-20), pass 2 of proofs/PARAMETERIZED_SUBRANK_CLAUDE.md (R234).
Standard library only.  Self-contained small-bias family over F_p (replaces the citation in the derandomisation):
  D = { (Tr(y x^i))_{i = 0..m-1} : x, y in F_{p^l} },  |D| <= p^{2l},  bias <= (m - 1) / p^l.
Mode bias: exact maximal bias of D over all nonzero a in F_p^m.
Mode hit : D meets every tested affine subspace {Mx = b} of codimension c, with |Pr - p^-c| <= (1 - p^-c) eps.
"""
import sys, itertools, cmath, random
sys.dont_write_bytecode = True

def field(p, l):
    """F_{p^l}: elements = tuples of length l (coefficients, low degree first)."""
    def pmulmod(a, b, f):
        r = [0] * (2 * l - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b): r[i + j] = (r[i + j] + x * y) % p
        for d in range(2 * l - 2, l - 1, -1):
            c = r[d]
            if c:
                for j in range(l + 1): r[d - l + j] = (r[d - l + j] - c * f[j]) % p
        return tuple(r[:l])
    def irreducible(f):
        # f monic of degree l: irreducible iff x^(p^l) = x mod f and gcd-type condition; here checked by trial division
        for dg in range(1, l // 2 + 1):
            for low in itertools.product(range(p), repeat=dg):
                g = list(low) + [1]
                r = list(f)
                for d in range(l, dg - 1, -1):
                    c = r[d]
                    if c:
                        for j in range(dg + 1): r[d - dg + j] = (r[d - dg + j] - c * g[j]) % p
                if not any(r): return False
        return True
    for low in itertools.product(range(p), repeat=l):
        f = list(low) + [1]
        if irreducible(f): break
    els = list(itertools.product(range(p), repeat=l))
    mul = lambda a, b: pmulmod(a, b, f)
    one = tuple([1] + [0] * (l - 1))
    def power(a, e):
        r = one
        while e:
            if e & 1: r = mul(r, a)
            a = mul(a, a); e >>= 1
        return r
    def trace(a):
        s = [0] * l; z = a
        for _ in range(l):
            s = [(u + v) % p for u, v in zip(s, z)]; z = power(z, p)
        assert not any(s[1:]), "trace not in the prime field"
        return s[0]
    return els, mul, one, trace

def family(p, l, m):
    els, mul, one, trace = field(p, l)
    D = []
    for x in els:
        pw = [one]
        for _ in range(m - 1): pw.append(mul(pw[-1], x))
        for y in els:
            D.append(tuple(trace(mul(y, z)) for z in pw))
    return D

def max_bias(D, p, m):
    w = [cmath.exp(2j * cmath.pi * t / p) for t in range(p)]
    best = 0.0
    for a in itertools.product(range(p), repeat=m):
        if not any(a): continue
        s = sum(w[sum(u * v for u, v in zip(a, x)) % p] for x in D)
        best = max(best, abs(s) / len(D))
    return best

def rank_mod(M, p):
    M = [r[:] for r in M]; rk = 0
    for c in range(len(M[0])):
        piv = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = pow(M[rk][c], p - 2, p)
        M[rk] = [v * inv % p for v in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]; M[i] = [(u - f * v) % p for u, v in zip(M[i], M[rk])]
        rk += 1
    return rk

mode = sys.argv[1]
if mode == "bias":
    for p, l, m in [(2, 4, 5), (2, 5, 6), (2, 6, 6), (3, 2, 4), (3, 3, 4), (3, 4, 5), (5, 2, 4)]:
        D = family(p, l, m); b = max_bias(D, p, m)
        print("F_%d, l = %d, m = %d: |D| = %d, exact maximal bias = %.6f, bound (m - 1)/p^l = %.6f, ok: %s"
              % (p, l, m, len(D), b, (m - 1) / p ** l, b <= (m - 1) / p ** l + 1e-9))
elif mode == "hit":
    random.seed(307)
    for p, l, m, c, trials in [(2, 6, 6, 3, 1500), (2, 7, 6, 4, 800), (3, 4, 5, 2, 600)]:
        D = family(p, l, m); eps = max_bias(D, p, m); worst = 0.0; least = 1.0; done = 0
        assert (1 - p ** -c) * eps < p ** -c
        while done < trials:
            M = [[random.randrange(p) for _ in range(m)] for _ in range(c)]
            if rank_mod(M, p) < c: continue
            done += 1
            cnt = {}
            for x in D:
                key = tuple(sum(u * v for u, v in zip(r, x)) % p for r in M); cnt[key] = cnt.get(key, 0) + 1
            for b in itertools.product(range(p), repeat=c):
                pr = cnt.get(b, 0) / len(D)
                worst = max(worst, abs(pr - p ** -c) / ((1 - p ** -c) * eps)); least = min(least, pr)
        print("F_%d, m = %d, |D| = %d, bias %.5f, codimension %d: %d systems x all right-hand sides; least Pr = %.5f (> 0: %s), "
              "max |Pr - p^-c| / ((1 - p^-c) eps) = %.3f" % (p, m, len(D), eps, c, trials, least, least > 0, worst))
