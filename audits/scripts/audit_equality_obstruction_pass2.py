#!/usr/bin/env python3
"""Second AI audit, pass 2 (run 305) of proofs/R034_TWO_ROW_EQUALITY_OBSTRUCTION.md.

Mode gadget: source of the upper bound p + 1 quoted in the Status paragraph (proofs/R034_GENERALIZATION_03.md,
  Section 2), checked for ANY two distinct rows r, r + s (the file states it for adjacent rows):
  A_b = y_b z_{r+b} + x_{r+s} w_{r+s+lam b},  B_b = y_b z_{r+s+b} + z_{r+b} w_{r+s+lam b} + x_r w_{r+lam b},
  sum_b A_b B_b + (x_r x_{r+s}) (sum_b w_{r+lam b} w_{r+s+lam b}) = x_r T_r + x_{r+s} T_{r+s},
  T_r = sum_b y_b z_{r+b} w_{r+lam b}.
Mode identity: the equality identity on decompositions whose pure products P_i are NONZERO and cancel in groups
  (blocks (ab)(cd) + (ac)(bd) and (F1+F2)G + F1 G + F2 G with general linear forms), random linear parts.
  gamma_q(T) is computed from the monomial definition (elementary symmetric function of the monomials).
Elements of the squarefree commutative algebra over F2 are sets of bitmask monomials. Standard library only.
"""
import sys, random, itertools

def mul(A, B):
    out = set()
    for a in A:
        for b in B:
            if not a & b: out ^= {a | b}
    return out

def add(*Xs):
    out = set()
    for X in Xs: out ^= set(X)
    return out

def gamma(T, k):
    E = [set() for _ in range(k + 1)]; E[0] = {0}
    for m in T:
        for j in range(k, 0, -1):
            E[j] ^= {m | e for e in E[j-1] if not m & e}
    return E[k]

def gadget():
    total = 0
    for p in (3, 5, 7, 9, 11, 13):
        for lam in range(2, p):
            for r in range(p):
                for s in range(1, p):
                    X = lambda i: {1 << (i % p)}
                    Y = lambda i: {1 << (p + i % p)}
                    Z = lambda i: {1 << (2*p + i % p)}
                    W = lambda i: {1 << (3*p + i % p)}
                    row = lambda t: add(*[mul(mul(Y(b), Z(t + b)), W(t + lam*b)) for b in range(p)])
                    S = set()
                    for b in range(p):
                        A = add(mul(Y(b), Z(r + b)), mul(X(r + s), W(r + s + lam*b)))
                        B = add(mul(Y(b), Z(r + s + b)), mul(Z(r + b), W(r + s + lam*b)), mul(X(r), W(r + lam*b)))
                        S ^= mul(A, B)
                    J = add(*[mul(W(r + lam*b), W(r + s + lam*b)) for b in range(p)])
                    S ^= mul(mul(X(r), X(r + s)), J)
                    target = add(mul(X(r), row(r)), mul(X(r + s), row(r + s)))
                    assert S == target, (p, lam, r, s)
                    total += 1
        print("gadget p=%d: identity with p + 1 products holds for all lam in 2..p-1, all r, all s != 0" % p)
    print("gadget: %d cases, all equal" % total)

def identity(seed=305):
    rng = random.Random(seed)
    done = 0; nonzero = 0; nzP = 0
    for trial in range(400):
        n = rng.choice((9, 10, 12))
        lin = lambda: {1 << i for i in range(n) if rng.random() < 0.35} or {1}
        quad = lambda: mul(lin(), lin())
        prods = []
        while True:
            kind = rng.choice("abc")
            if kind == "a":
                a, b, c, d = lin(), lin(), lin(), lin()
                prods += [(mul(a, b), mul(c, d)), (mul(a, c), mul(b, d))]
            elif kind == "b":
                F1, F2, G = quad(), quad(), add(quad(), quad())
                prods += [(add(F1, F2), G), (F1, G), (F2, G)]
            else:
                e, f, g = lin(), lin(), lin()
                prods += [(mul(e, f), mul(e, g))]      # P = 0 individually
            if len(prods) >= rng.choice((2, 3, 4)): break
        q = len(prods)
        if 3*q > n: continue
        rng.shuffle(prods)
        P = [mul(F, G) for F, G in prods]
        assert not add(*P)
        ab = [(lin(), lin()) for _ in range(q)]
        t = [add(mul(a, G), mul(b, F)) for (a, b), (F, G) in zip(ab, prods)]
        T = add(*t)
        lhs = gamma(T, q)
        rhs = set()
        for lab in itertools.product("DSU", repeat=q):
            if lab.count("D") != lab.count("U"): continue
            term = {0}
            for i, L in enumerate(lab):
                if L == "D": term = mul(term, mul(*ab[i]))
                elif L == "U": term = mul(term, P[i])
                else: term = mul(term, t[i])
                if not term: break
            rhs ^= term
        assert lhs == rhs, trial
        done += 1; nonzero += bool(lhs); nzP += any(P)
    print("identity: %d random decompositions (2 to 5 products, 9 to 12 variables): displayed form equals gamma_q(T) in all; "
          "gamma_q(T) nonzero in %d; some P_i nonzero in %d" % (done, nonzero, nzP))

if __name__ == "__main__":
    for mode in sys.argv[1:]:
        {"gadget": gadget, "identity": identity}[mode]()
