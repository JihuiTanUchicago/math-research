#!/usr/bin/env python3
"""Second AI audit, pass 1, of
proofs/HARDNESS_MAGNIFICATION_STUDENT_TEACHER_QUANTIFIERS_AND_QUERY_REDUCTION_CHATGPT.md (round 54).
Standard library only.  The complexity-theoretic statements (Theorems A, C, D, E, Lemma B) are not testable;
the script executes the combinatorial cores on exact toy circuit classes:
S1 Theorem A: prefix search returns an element of Bad iff Bad is nonempty (toy "machines").
S2 Lemma F: random lists of the stated length separate all far pairs of the class of all functions of
   AND/OR/NOT circuit size <= s on n inputs (exact class by enumeration of gate lists).
S3 Theorem H: for EVERY admissible gap test B (adversarial in the gap), every good list Q, every promised
   target and every consistent hypothesis D, the final label is correct.
S4 Lemma G: shift-cover arithmetic.  S5 Section 3 boundary: lexicographically first unrealized prefix."""
import random, itertools, math
from fractions import Fraction as Fr
rng = random.Random(54)
pc = lambda x: bin(x).count("1")

def circuit_class(n, s):
    """truth tables (ints of 2^n bits) of all nodes of all AND/OR/NOT gate lists with <= s gates (NOT charged)."""
    N = 1 << n; full = (1 << N) - 1
    inputs = tuple(sum(((x >> i) & 1) << x for x in range(N)) for i in range(n))
    best = {t: 0 for t in inputs}
    seen = set()
    def rec(nodes, k):
        if k == s: return
        key = (frozenset(nodes), k)
        if key in seen: return
        seen.add(key)
        new = set()
        for a in nodes: new.add(full ^ a)
        for a, b in itertools.combinations(nodes, 2): new.add(a & b); new.add(a | b)
        for t in new:
            if t in nodes: continue
            if best.get(t, 99) > k + 1: best[t] = k + 1
            rec(nodes + (t,), k + 1)
    rec(inputs, 0)
    return best

def S1():
    cnt = 0
    for N in range(1, 9):
        for _ in range(40):
            acc = set(x for x in range(1 << N) if rng.random() < rng.choice([0.0, 0.05, 0.5, 1.0]))
            pal = lambda x: all(((x >> i) & 1) == ((x >> (N - 1 - i)) & 1) for i in range(N))
            if rng.random() < 0.3: acc = set(x for x in range(1 << N) if pal(x))        # a correct machine: no counterexample
            bad = set(x for x in range(1 << N) if pal(x) != (x in acc))
            ext = lambda u, k: any((x >> (N - k)) == u for x in bad)                     # the PH predicate
            if not ext(0, 0): assert not bad; cnt += 1; continue
            u = 0
            for k in range(1, N + 1):
                u = (u << 1) if ext(u << 1, k) else (u << 1) | 1
            assert u in bad; cnt += 1
    print("S1 Theorem A: prefix search on %d toy machines (lengths 1..8): returns a genuine error iff one exists" % cnt)

def S2(cls, n, name):
    N = 1 << n; fs = sorted(cls); L = math.log2(len(fs))
    out = []
    for eta in (Fr(1, 8), Fr(1, 4)):
        far = [(a, b) for a, b in itertools.combinations(fs, 2) if pc(a ^ b) >= eta * N]
        q = math.ceil(2 * L * math.log(2) / eta) + 1
        ok = 0; T = 40
        for _ in range(T):
            Q = 0
            for _ in range(q): Q |= 1 << rng.randrange(N)
            ok += all((a ^ b) & Q for a, b in far)
        assert ok > 0
        out.append("eta=%s: q=%d, %d far pairs, %d/%d random lists separate all" % (eta, q, len(far), ok, T))
    print("S2 Lemma F (%s, %d functions, L=%.1f): " % (name, len(fs), L) + "; ".join(out))

def S3(cls, n, eps, name):
    N = 1 << n; fs = sorted(cls); eta = eps / 4
    lo, hi = eta * N, 2 * eta * N                # distance <= lo: B rejects; >= hi: B accepts; between: arbitrary
    tested = 0; worstgap = Fr(1); qs = []
    for mode in ("accept-all-in-gap", "reject-all-in-gap", "random", "random"):
        r2 = random.Random(len(mode) + tested)
        memo = {}
        def B(a, b):
            dist = pc(a ^ b)
            if dist >= hi: return True
            if dist <= lo: return False
            if mode[0] == "a": return True
            if mode[1] == "e": return False
            if (a, b) not in memo: memo[(a, b)] = r2.random() < 0.5       # not even symmetric
            return memo[(a, b)]
        # a good list: not Bad(Q), i.e. no ordered pair with B = 1 agreeing on Q.  Greedy random search.
        def bad(Q):
            groups = {}
            for f in fs: groups.setdefault(f & Q, []).append(f)
            for g in groups.values():
                for a in g:
                    for b in g:
                        if a != b and B(a, b): return True
            return False, groups
        # start from the full cube (always good) and delete addresses in random order while the list stays good:
        # an inclusion-minimal good list, the least favourable kind
        Q = (1 << N) - 1
        res = bad(Q); assert res is not True
        order = list(range(N)); r2.shuffle(order)
        for a in order:
            r_ = bad(Q & ~(1 << a))
            if r_ is not True: Q &= ~(1 << a); res = r_
        groups = res[1]; qs.append(pc(Q))
        for grp in groups.values():
            for C in grp:
                m = Fr(pc(C), N)
                if abs(m - Fr(1, 2)) < eps: continue                      # target not promised
                for D in grp:                                              # EVERY consistent hypothesis
                    assert pc(C ^ D) < hi                                  # distance fraction < eps / 2
                    mD = Fr(pc(D), N)
                    # Lemma G on D, threshold 1/2, margin eps/2: defined (and correct) exactly when
                    assert abs(mD - Fr(1, 2)) >= eps / 2 and (mD > Fr(1, 2)) == (m > Fr(1, 2))
                    worstgap = min(worstgap, abs(mD - Fr(1, 2)))
                    tested += 1
    print("S3 Theorem H (%s, n=%d, eps=%s, eta=%s): 4 gap tests (two extreme, two random and asymmetric), good lists of %s addresses; "
          "%d (promised target, consistent hypothesis) pairs: label always correct, |mean(D)-1/2| >= %s >= eps/2"
          % (name, n, eps, eta, qs, tested, worstgap))

def S4():
    for R in range(1, 400):
        e = Fr(1, 10 * R)
        assert (R + 1) * e < 1                              # NO: R+1 shifts cannot cover
        assert R * 1 + (R + 1) * math.log2(float(e)) < 0    # YES: 2^R e^(R+1) < 1, random shifts cover every tape
    print("S4 Lemma G: with error < 1/(10R), R+1 shifts: 2^R (1/10R)^(R+1) < 1 and (R+1)/(10R) < 1 for R = 1..399")

def S5(cls4, n, s):
    N = 1 << n; fs = set(cls4)
    for P in range(1, N + 1):
        real = set(f & ((1 << P) - 1) for f in fs)
        if len(real) < 1 << P:
            # lexicographic order on prefixes read from address 0 upwards
            key = lambda u: tuple((u >> i) & 1 for i in range(P))
            u = min((u for u in range(1 << P) if u not in real), key=key)
            assert u not in fs                               # zero-filled table has circuit size > s
            print("S5 Section 3 boundary: n=%d, size <= %d (%d functions): first unrealized prefix has length %d <= ceil(log2 #functions)+1 = %d; "
                  "its zero-fill %s is outside the class" % (n, s, len(fs), P, math.ceil(math.log2(len(fs))) + 1, format(u, "0%db" % N)[::-1]))
            assert P <= math.ceil(math.log2(len(fs))) + 1
            return
    raise AssertionError

S1()
c43 = circuit_class(4, 3); c44 = circuit_class(4, 4); c53 = circuit_class(5, 3)
c82 = circuit_class(8, 2); c72 = circuit_class(7, 2)
S2(c82, 8, "n=8, size<=2"); S2(c53, 5, "n=5, size<=3 (q > 2^n: nearly vacuous)")
S3(c82, 8, Fr(1, 4), "size<=2"); S3(c82, 8, Fr(1, 8), "size<=2"); S3(c72, 7, Fr(1, 4), "size<=2")
S3(c53, 5, Fr(1, 4), "size<=3"); S3(c44, 4, Fr(1, 4), "size<=4")
S4(); S5(c43, 4, 3); S5(c44, 4, 4)
print("ALL TESTS PASSED")
