#!/usr/bin/env python3
"""Audit pass 2 of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_05.md (LB20, LB21).

The two items left open by pass 1:
 (1) LB20, proof of the claim, step by step on random bivectors K of F_2^8
     (the exhaustive count is in audit_lb_phase_c_05_pass2.c):
     - rank K = 4, 6, 8: gamma_2(K) != 0 and Supp(gamma_2(K)) = Supp(K);
     - K nondegenerate: iota_x gamma_2(K) = (iota_x K) ^ K, and the linear
       wedge annihilator of this cubic is exactly span(iota_x K), all 255 x.
 (2) LB21, positive and negative controls for the relative one-product
     solver, written from the text:
       K_C(P) = {F in E : FP in C Lambda^4 V},  then  P in F E + C E ?
     planted P = CD + FG in 12 variables (expected: C, F, G in K_C(P), all
     three classes of span(F, G) solvable); P + random quartic (expected:
     K_C(P) = span(C)); and a control that passes the first filter with a
     large K_C(P): P = l * (random cubic), C = l * l', every class tested.
     With 8 variables (argument 8) the cubic lives in 6 variables modulo
     (l, l') and is generically not divisible by a linear form: none solvable
     expected.  With 7 variables (default) every cubic in 5 variables IS
     divisible by a linear form, so many solvable classes are expected.
"""
import itertools, random, sys
random.seed(20261218)

def mul(X, Y):
    out = set()
    for a in X:
        for b in Y:
            if a & b == 0: out ^= {a | b}
    return out

class Red:
    def __init__(self): self.piv = {}
    def red(self, v):
        while v:
            h = v.bit_length() - 1
            if h in self.piv: v ^= self.piv[h]
            else: return v
        return 0
    def full(self, v):
        """canonical remainder (linear in v): clear every pivot position, high to low"""
        for h in sorted(self.piv, reverse=True):
            if v >> h & 1: v ^= self.piv[h]
        return v
    def add(self, v):
        v = self.red(v)
        if v: self.piv[v.bit_length() - 1] = v
        return v != 0

def kernel(vecs):
    piv = {}; ker = []
    for t, v in enumerate(vecs):
        c = 1 << t
        while v:
            h = v.bit_length() - 1
            if h in piv: q, qc = piv[h]; v ^= q; c ^= qc
            else: piv[h] = (v, c); break
        if not v: ker.append(c)
    return ker

# ------------------------------------------------------------ (1) LB20
def part1():
    n = 8
    pairs = [(1 << a) | (1 << b) for a, b in itertools.combinations(range(n), 2)]
    def contract(x, S):
        """iota_x for the covector x (mask): derivation, signs irrelevant"""
        out = set()
        for m in S:
            for a in range(n):
                if x >> a & 1 and m >> a & 1: out ^= {m ^ (1 << a)}
        return out
    def gamma2(K):
        K = sorted(K); out = set()
        for i in range(len(K)):
            for j in range(i + 1, len(K)):
                if K[i] & K[j] == 0: out ^= {K[i] | K[j]}
        return out
    def rnd_gl():
        while True:
            rows = [random.randrange(1, 256) for _ in range(n)]
            r = Red()
            if all(r.add(v) for v in rows): return rows
    def form(r, g):
        """sum_{i<r/2} g_{2i} ^ g_{2i+1} as a set of pair masks"""
        out = set()
        for i in range(r // 2):
            for a in range(n):
                for b in range(n):
                    if a != b and g[2 * i] >> a & 1 and g[2 * i + 1] >> b & 1: out ^= {(1 << a) | (1 << b)}
        return out
    print("== LB20, steps of the claim on random bivectors of F_2^8")
    for r in (4, 6, 8):
        ok = 0; T = 150
        for _ in range(T):
            K = form(r, rnd_gl()); g = gamma2(K)
            nullK = sum(1 for x in range(1, 256) if not contract(x, K))
            nullg = sum(1 for x in range(1, 256) if not contract(x, g))
            ok += (len(g) > 0 and nullK == nullg == (1 << (n - r)) - 1
                   and all((not contract(x, K)) == (not contract(x, g)) for x in range(1, 256)))
        print("   rank %d: gamma_2(K) != 0 and iota_x gamma_2(K) = 0 exactly when iota_x K = 0: %d of %d" % (r, ok, T))
    ok = 0; T = 60
    for _ in range(T):
        K = form(8, rnd_gl()); g = gamma2(K); good = True
        for x in range(1, 256):
            v = contract(x, K)                      # a vector: set of singletons
            c3 = contract(x, g)
            if c3 != mul(v, K): good = False; break
            ann = [w for w in range(1, 256) if not mul({1 << a for a in range(n) if w >> a & 1}, c3)]
            vm = sum(v)
            if ann != [vm]: good = False; break
        ok += good
    print("   rank 8: iota_x gamma_2(K) = (iota_x K)^K and its linear annihilator is {iota_x K}, all 255 x: %d of %d" % (ok, T))

# ------------------------------------------------------------ (2) LB21 solver
def solver(n, P, C, enum=True):
    """returns (dim K_C(P), list of class representatives mod C, list of solvable flags)"""
    E = [(1 << a) | (1 << b) for a, b in itertools.combinations(range(n), 2)]
    idx = {}
    def vec(S):
        v = 0
        for m in S:
            if m not in idx: idx[m] = len(idx)
            v |= 1 << idx[m]
        return v
    L4 = [sum(1 << a for a in c) for c in itertools.combinations(range(n), 4)]
    R6 = Red()
    for m in L4: R6.add(vec(mul(C, [m])))
    ker = kernel([R6.full(vec(mul(P, [m]))) for m in E])
    KC = []
    for c in ker: KC.append(frozenset(E[t] for t in range(len(E)) if c >> t & 1))
    # classes modulo C
    elems = {}
    for s in range(1, 1 << len(KC) if enum else 1):
        F = set()
        for t in range(len(KC)):
            if s >> t & 1: F ^= KC[t]
        if not F or F == set(C): continue
        key = min(tuple(sorted(F)), tuple(sorted(F ^ set(C))))
        elems[key] = frozenset(F)
    idx4 = {}
    def vec4(S):
        v = 0
        for m in S:
            if m not in idx4: idx4[m] = len(idx4)
            v |= 1 << idx4[m]
        return v
    RC = Red()
    for m in E: RC.add(vec4(mul(C, [m])))
    p = vec4(P); flags = []
    for F in elems.values():
        R = Red(); R.piv = dict(RC.piv)
        for m in E: R.add(vec4(mul(F, [m])))
        flags.append(R.red(p) == 0)
    return len(KC), list(elems.values()), flags, KC

def in_span(X, gens):
    ms = sorted(set().union(X, *gens)); pos = {m: i for i, m in enumerate(ms)}
    vv = lambda S: sum(1 << pos[m] for m in S)
    R = Red()
    for g in gens: R.add(vv(g))
    return R.red(vv(X)) == 0

def part2():
    print("== LB21, controls for the relative one-product solver")
    n = 12
    E = [(1 << a) | (1 << b) for a, b in itertools.combinations(range(n), 2)]
    L4 = [sum(1 << a for a in c) for c in itertools.combinations(range(n), 4)]
    rq = lambda: frozenset(m for m in E if random.random() < 0.3)
    for trial in range(3):
        C, D, F, G = rq(), rq(), rq(), rq()
        P = mul(C, D) ^ mul(F, G)
        d, cls, flags, KC = solver(n, P, C)
        print("   planted P = CD + FG (n = 12), trial %d: dim K_C(P) = %d ; C, F, G in K_C(P): %s %s %s ; classes mod C: %d ; solvable: %d"
              % (trial, d, in_span(C, KC), in_span(F, KC), in_span(G, KC), len(cls), sum(flags)))
        P2 = P ^ set(random.sample(L4, 5))
        d, cls, flags, KC = solver(n, P2, C)
        print("      same P plus 5 random quartic monomials: dim K_C(P) = %d ; C in K_C(P): %s ; classes: %d ; solvable: %d"
              % (d, in_span(C, KC), len(cls), sum(flags)))
        sys.stdout.flush()
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 7   # 7: one minute; 8: about six minutes (2^21 classes)
    for trial in range(1):
        l = 1                                    # the linear form x_0
        lp = frozenset([1 << 1])                 # l' = x_1 ; C = x_0 x_1
        C = frozenset([3])
        cub = [sum(1 << a for a in c) for c in itertools.combinations(range(1, n), 3)]
        c3 = frozenset(m for m in cub if random.random() < 0.5)
        P = mul([1], c3)
        d, cls, flags, KC = solver(n, P, C)
        print("   P = x_0 * (random cubic), C = x_0 x_1 (n = %d), trial %d: dim K_C(P) = %d ; classes mod C: %d ; solvable: %d"
              % (n, trial, d, len(cls), sum(flags)))
        # positive variant: cubic = l'' * quadric, so P = (x_0 l'')(quadric)
        q = frozenset(m for m in [(1 << a) | (1 << b) for a, b in itertools.combinations(range(2, n), 2)] if random.random() < 0.5)
        P = mul([1 | 4], q)                      # x_0 x_2 * q
        d, cls, flags, KC = solver(n, P, C, enum=False)
        print("      P = (x_0 x_2) * (random quadric): dim K_C(P) = %d ; x_0 x_2 in K_C(P): %s (classes not enumerated)"
              % (d, in_span(frozenset([5]), KC)))

if __name__ == "__main__":
    part1(); sys.stdout.flush(); part2()
