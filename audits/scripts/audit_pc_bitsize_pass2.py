#!/usr/bin/env python3
"""Audit pass 2 of proofs/ALGEBRAIC_CERTIFICATES_CLAUDE.md (row 26c-17c), run 310.

Degree-d polynomial calculus (PC) closure in the sense of Clegg, Edmonds, Impagliazzo:
V = least subspace of polynomials of degree <= d that contains the axioms and is closed under
f -> x_j f for f in V with deg f <= d - 1.  The system is refutable in degree d iff 1 in V.

Modes
  squaring : the family x_1 - 2, x_{i+1} - x_i^2 (feasible, small integer data): the reduced
             echelon basis of the degree-2 closure over Q contains x_i - 2^(2^(i-1)), so the
             canonical output of the degree-bounded Groebner algorithm has 2^(n-1)-bit entries.
  primes   : Lemma P (refutable over Q in degree d => refutable in degree d modulo every prime
             outside the finite set S read off the run over Q), on fixed examples and random
             systems; lists the primes where refutability fails, and the converse failures.
Standard library only.
"""
import sys, random
from fractions import Fraction
from itertools import combinations_with_replacement


def monomials(m, d):
    mons = []
    for k in range(d + 1):
        for c in combinations_with_replacement(range(m), k):
            e = [0] * m
            for i in c:
                e[i] += 1
            mons.append(tuple(e))
    # degree-compatible order: index grows with degree; the monomial 1 has index 0
    return mons


class Field:
    def __init__(self, p=None):
        self.p = p

    def conv(self, a):
        if self.p is None:
            return Fraction(a)
        a = Fraction(a)
        return a.numerator * pow(a.denominator, -1, self.p) % self.p

    def inv(self, a):
        return 1 / a if self.p is None else pow(a, -1, self.p)

    def red(self, a):
        return a if self.p is None else a % self.p


def closure(axioms, m, d, F, record=None):
    """axioms: list of dicts monomial -> integer.  Returns (basis, idx): reduced echelon basis
    {leading index: row dict index -> value}.  record: a set collecting the integers whose
    prime divisors may be 'bad' (numerators of pivots, denominators of entries), over Q only."""
    mons = monomials(m, d)
    idx = {mo: i for i, mo in enumerate(mons)}
    deg = [sum(mo) for mo in mons]
    basis = {}

    def reduce(row):
        # full reduction: afterwards no monomial of the row is a leading monomial of the basis
        row = {k: v for k, v in row.items() if v != 0}
        done = False
        while not done:
            done = True
            for lead in sorted(row, reverse=True):
                if lead in basis:
                    c = row[lead]
                    for k, v in basis[lead].items():
                        nv = F.red(row.get(k, 0) - c * v)
                        if nv == 0:
                            row.pop(k, None)
                        else:
                            row[k] = nv
                    done = False
                    break
        return row

    def insert(row):
        row = reduce(row)
        if not row:
            return False
        lead = max(row)
        c = row[lead]
        if record is not None:
            record.add(abs(Fraction(c).numerator))
            record.add(Fraction(c).denominator)
        ci = F.inv(c)
        row = {k: F.red(v * ci) for k, v in row.items()}
        # keep the basis reduced
        for l, b in basis.items():
            if lead in b:
                c2 = b[lead]
                for k, v in row.items():
                    nv = F.red(b.get(k, 0) - c2 * v)
                    if nv == 0:
                        b.pop(k, None)
                    else:
                        b[k] = nv
        basis[lead] = row
        if record is not None:
            for b in basis.values():
                for v in b.values():
                    record.add(Fraction(v).denominator)
        return True

    def times(row, j):
        out = {}
        for k, v in row.items():
            e = list(mons[k])
            e[j] += 1
            out[idx[tuple(e)]] = v
        return out

    queue = []
    for ax in axioms:
        queue.append({idx[mo]: F.conv(v) for mo, v in ax.items() if F.conv(v) != 0})
    changed = True
    for row in queue:
        insert(row)
    while changed:
        changed = False
        # elements of V of degree <= d - 1 = span of basis rows with leading degree <= d - 1
        for lead in sorted(basis):
            if deg[lead] <= d - 1:
                for j in range(m):
                    if insert(times(dict(basis[lead]), j)):
                        changed = True
    return basis, idx


def refutable(axioms, m, d, F, record=None):
    basis, idx = closure(axioms, m, d, F, record)
    return 0 in basis  # leading index 0 = the monomial 1, i.e. the row is the constant 1


def primes_upto(n):
    s = [True] * (n + 1)
    out = []
    for i in range(2, n + 1):
        if s[i]:
            out.append(i)
            for j in range(i * i, n + 1, i):
                s[j] = False
    return out


def mono(m, *vs):
    e = [0] * m
    for v in vs:
        e[v] += 1
    return tuple(e)


def squaring(nmax):
    print("family S_n = {x_1 - 2, x_{i+1} - x_i^2 (i < n)}: feasible, coefficients in {1, -1, -2}")
    for n in range(2, nmax + 1):
        ax = [{mono(n, 0): 1, mono(n): -2}]
        for i in range(n - 1):
            ax.append({mono(n, i + 1): 1, mono(n, i, i): -1})
        basis, idx = closure(ax, n, 2, Field())
        ok = 0 not in basis
        row = basis.get(idx[mono(n, n - 1)])
        want = {idx[mono(n, n - 1)]: Fraction(1), 0: Fraction(-2 ** (2 ** (n - 1)))}
        bits = max(abs(v.numerator).bit_length() for b in basis.values() for v in b.values())
        print("  n = %d: 1 not in V: %s; echelon row with leading x_n is x_n - 2^(2^(n-1)): %s; "
              "largest entry of the reduced basis: %d bits (2^(n-1) + 1 = %d)"
              % (n, ok, row == want, bits, 2 ** (n - 1) + 1))
        # refuted version: add x_n = 0; then p is a good witness prime iff p is odd
        ax2 = ax + [{mono(n, n - 1): 1}]
        r = refutable(ax2, n, 2, Field())
        bad = [p for p in primes_upto(40) if not refutable(ax2, n, 2, Field(p))]
        print("         with the extra axiom x_n: refutable over Q in degree 2: %s; primes < 40 "
              "with no degree-2 refutation mod p: %s" % (r, bad))


def prime_test(seed, trials):
    P = primes_upto(60)
    print("fixed example {x^2 - x, 3x - 6}, degree 2:")
    ax = [{mono(1, 0, 0): 1, mono(1, 0): -1}, {mono(1, 0): 3, mono(1): -6}]
    rec = set()
    print("  over Q:", refutable(ax, 1, 2, Field(), rec),
          "; primes < 60 without refutation:", [p for p in P if not refutable(ax, 1, 2, Field(p))],
          "; recorded integers:", sorted(rec))
    print("fixed example {2x - 1, x - y, 2y - 1 + 0} (feasible over Q, x = y = 1/2), degree 2:")
    ax = [{mono(2, 0): 2, mono(2): -1}, {mono(2, 0): 1, mono(2, 1): -1}]
    print("  over Q:", refutable(ax, 2, 2, Field()),
          "; primes < 60 WITH a refutation:", [p for p in P if refutable(ax, 2, 2, Field(p))])
    rng = random.Random(seed)
    nq = nviol = nconv = nbadpairs = 0
    for t in range(trials):
        m = rng.choice([2, 3])
        d = rng.choice([2, 3])
        mons = monomials(m, 2)
        ax = []
        for _ in range(rng.choice([2, 3, 4])):
            f = {}
            for mo in rng.sample(mons, rng.choice([2, 3])):
                f[mo] = rng.choice([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6])
            ax.append(f)
        rec = set()
        rq = refutable(ax, m, d, Field(), rec)
        for p in P:
            rp = refutable(ax, m, d, Field(p))
            if rq and not rp:
                nbadpairs += 1
                if not any(z % p == 0 for z in rec if z > 1):
                    nviol += 1
                    print("  VIOLATION", ax, d, p)
            if rp and not rq:
                nconv += 1
        nq += rq
    print("random systems: %d, refutable over Q: %d; pairs (system refutable over Q, prime < 60 "
          "without refutation): %d, of which the prime divides no recorded integer (violations of "
          "Lemma P): %d; pairs (not refutable over Q, refutable mod p): %d"
          % (trials, nq, nbadpairs, nviol, nconv))


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "squaring":
        squaring(int(sys.argv[2]) if len(sys.argv) > 2 else 7)
    elif mode == "primes":
        prime_test(310, int(sys.argv[2]) if len(sys.argv) > 2 else 400)
