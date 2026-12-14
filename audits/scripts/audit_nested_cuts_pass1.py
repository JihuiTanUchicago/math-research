#!/usr/bin/env python3
"""Audit run 219, second unit: proofs/CLIQUE_NESTED_CUTS_CHATGPT.md. New code, standard library only.
N1 forward direction on random circuits with t NOT gates (n = 4, 5; t = 1, 2, 3):
   x -> z(x) is antitone for the lex order; F_1 of the backward recursion equals [z(x) <=lex w] for EVERY w
   (not only on the actual prefix); A_0 = 1; R_i = {z = w_i}; H(x, w_i) = f on R_i and is monotone in x.
N2 converse formula f = OR_i (A_i AND H_i AND NOT A_(i+1)) on the decompositions of N1.
N3 size-free consistency with Markov's theorem, n = 3, all 256 functions: a nested decomposition with K regions
   exists iff the maximal number of decreases of f along a chain is <= K - 1 (K = 1, 2, 4).
N4 boundary cover: every comparable pair x <= y with f(x) = 0, f(y) = 1 is separated by some A_i or by some H_i.
"""
import random, itertools
random.seed(2190)

def make_circuit(n, t, size):
    """gates: ('in', i) | ('and', a, b) | ('or', a, b) | ('not', a); exactly t NOT gates; output = last gate."""
    while True:
        g = [('in', i) for i in range(n)]
        notpos = sorted(random.sample(range(size), t))
        for k in range(size):
            if k in notpos: g.append(('not', random.randrange(len(g))))
            else: g.append((random.choice(['and', 'or']), random.randrange(len(g)), random.randrange(len(g))))
        return g

def run(g, n, x, zfix=None):
    """zfix None: real evaluation, returns (out, z). zfix = tuple: NOT outputs replaced by the bits of zfix
    (monotone skeleton H(x, z)); returns (out, B) with B_i = input of the i-th NOT."""
    v = []; z = []; B = []
    for gate in g:
        if gate[0] == 'in': v.append(x >> gate[1] & 1)
        elif gate[0] == 'and': v.append(v[gate[1]] & v[gate[2]])
        elif gate[0] == 'or': v.append(v[gate[1]] | v[gate[2]])
        else:
            B.append(v[gate[1]])
            if zfix is None: v.append(1 - v[gate[1]]); z.append(v[-1])
            else: v.append(zfix[len(B) - 1])
    return (v[-1], tuple(z)) if zfix is None else (v[-1], tuple(B))

def leq(x, y): return x & y == x

def n1n2n4():
    cases = 0; nonmono_f = 0
    for trial in range(400):
        n = random.choice([4, 5]); t = random.choice([1, 2, 3]); g = make_circuit(n, t, random.randint(t + 3, 14))
        X = range(1 << n); f = {}; z = {}
        for x in X: f[x], z[x] = run(g, n, x)
        pairs = [(x, y) for x in X for y in X if leq(x, y)]
        for x, y in pairs: assert z[y] <= z[x]          # tuple order = lex order, z_1 most significant
        if any(f[x] > f[y] for x, y in pairs): nonmono_f += 1
        W = sorted(itertools.product((0, 1), repeat=t), reverse=True); K = len(W)
        A = []
        for w in W:
            Aw = {}
            for x in X:
                Bw = run(g, n, x, w)[1]   # B_i(x, w_<i): the i-th NOT input only depends on earlier z's
                F = 1
                for i in reversed(range(t)):
                    F = (Bw[i] & F) if w[i] == 0 else (Bw[i] | F)
                Aw[x] = F
                assert F == (1 if z[x] <= w else 0)
            A.append(Aw)
        A.append({x: 0 for x in X})
        assert all(A[0][x] == 1 for x in X)
        H = [{x: run(g, n, x, w)[0] for x in X} for w in W]
        for i in range(K):
            for x, y in pairs: assert A[i][x] <= A[i][y] and H[i][x] <= H[i][y] and A[i][x] >= A[i + 1][x]
            for x in X:
                inR = A[i][x] == 1 and A[i + 1][x] == 0
                assert inR == (z[x] == W[i])
                if inR: assert H[i][x] == f[x]
        for x in X:
            assert f[x] == max(A[i][x] & H[i][x] & (1 - A[i + 1][x]) for i in range(K))
        for x, y in pairs:
            if f[x] == 0 and f[y] == 1:
                assert any(A[i][x] != A[i][y] for i in range(1, K)) or any(H[i][x] < H[i][y] for i in range(K))
        cases += 1
    print("N1, N2, N4: %d random circuits (n = 4, 5; t = 1, 2, 3), %d with non-monotone f, no exception" % (cases, nonmono_f))

def n3():
    n = 3; X = range(8); pairs = [(x, y) for x in X for y in X if leq(x, y)]
    mono = [m for m in range(256) if all((m >> x & 1) <= (m >> y & 1) for x, y in pairs)]
    assert len(mono) == 20
    chains = [c for c in itertools.permutations(range(3))]
    def dec(f):
        best = 0
        for c in chains:
            x = 0; seq = [f & 1]
            for i in c: x |= 1 << i; seq.append(f >> x & 1)
            best = max(best, sum(1 for a, b in zip(seq, seq[1:]) if a > b))
        return best
    def mono_on(f, R):   # f monotone on the set R (bitmask of points)
        return all(not (R >> x & 1 and R >> y & 1) or (f >> x & 1) <= (f >> y & 1) for x, y in pairs)
    full = 255
    for K in (1, 2, 4):
        ok = set()
        cuts = [c for c in itertools.product(mono, repeat=K - 1) if all(c[i] & c[i + 1] == c[i + 1] for i in range(K - 2))]
        regs = set()
        for c in cuts:
            A = (full,) + c + (0,)
            regs.add(tuple(A[i] & ~A[i + 1] for i in range(K)))
        for f in range(256):
            if any(all(mono_on(f, R) for R in rg) for rg in regs): ok.add(f)
        want = {f for f in range(256) if dec(f) <= K - 1}
        assert ok == want, (K, len(ok), len(want))
        print("N3 n = 3, K = %d: %d functions have a nested decomposition = %d with at most %d decreases on a chain" % (K, len(ok), len(want), K - 1))

n1n2n4(); n3()
