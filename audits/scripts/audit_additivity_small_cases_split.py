"""Audit run 161: Lemma SPLIT of papers/additivity_small_cases.tex, tested exhaustively on small direct sums.
T1 on V1 = <x0..x_{n1-1}>, T2 on V2 = <x_{n1}..>, all subspaces K of linear forms (every dimension) that kill T1 + T2.
Checks: with a = dim K cap V1, b = dim K cap V2, c = dim K - a - b:
 (i) either both reductions T_i mod (K cap V_i) vanish, or c >= 3 and both are nonzero;
 (ii) in the second case, each reduction lies in Lambda^3 of the c-dimensional space C_i = projection of K to V_i modulo K cap V_i
      (tested as: reduction is killed by ... equivalently T_i in (K cap V_i) + Lambda^3(pi_i(K))).
Usage: python3 audit_additivity_small_cases_split.py"""
import itertools, random, sys
def mono_mul(a, b): return None if a & b else a | b
def reduce_mod(T, K, n):
    """T: set of monomial bitmasks; K: list of linear forms (bitmask of variables). Returns T mod (K) in normal form."""
    K = list(K); basis = []
    for v in K:
        for b in basis:
            if v >> (b.bit_length()-1) & 1: v ^= b
        if v:
            basis = [b ^ v if b >> (v.bit_length()-1) & 1 else b for b in basis] + [v]
    T = set(T)
    for b in basis:
        p = b.bit_length()-1; rest = b ^ (1 << p); new = set()
        for m in T:
            if not m >> p & 1: new ^= {m}; continue
            m2 = m ^ (1 << p)
            for j in range(n):
                if rest >> j & 1 and not m2 >> j & 1: new ^= {m2 | 1 << j}
        T = new
    return frozenset(T)
def span(vs):
    S = {0}
    for v in vs: S |= {s ^ v for s in S}
    return frozenset(S)
def subspaces(n):
    seen = {frozenset({0})}; frontier = [frozenset({0})]
    while frontier:
        nxt = []
        for S in frontier:
            for v in range(1, 1 << n):
                if v not in S:
                    S2 = frozenset(S | {s ^ v for s in S})
                    if S2 not in seen: seen.add(S2); nxt.append(S2)
        frontier = nxt
    return seen
def dim(S): return len(S).bit_length()-1
def run(n1, n2, T1, T2, subs):
    n = n1 + n2; M1 = (1 << n1) - 1; M2 = ((1 << n2) - 1) << n1; T = set(T1) ^ set(T2); stats = {}
    for K in subs:
        if reduce_mod(T, [v for v in K if v], n): continue
        K1 = [v for v in K if v and v & M2 == 0]; K2 = [v for v in K if v and v & M1 == 0]
        a = dim(span(K1)); b = dim(span(K2)); c = dim(K) - a - b
        r1 = reduce_mod(T1, K1, n); r2 = reduce_mod(T2, K2, n)
        if bool(r1) != bool(r2): return "FAIL one reduction zero", K
        if r1:
            if c < 3: return "FAIL c < 3", K
            # reduction in Lambda^3 of the projection: killing any hyperplane-complement... test: mod (K1 + P1) where P1 = pi_1(K),
            # the reduction has at most 'one cubic in c variables': check T1 in (K1) + Lambda^3(span(K1, pi_1 K)) by dimension count:
            P1 = span([v & M1 for v in K]); P2 = span([v & M2 for v in K])
            if dim(P1) - a != c or dim(P2) - b != c: return "FAIL graph", K
            # T1 mod (K1) must die after killing any 1 further form of P1 that lowers the c-space to c - 1 < 3 when c == 3
            if c == 3 and (reduce_mod(T1, list(P1), n) or reduce_mod(T2, list(P2), n)): return "FAIL not in Lambda^3 C", K
            if c == 3:
                for v in P1:
                    if v and v not in span(K1) and reduce_mod(T1, K1 + [v], n): return "FAIL essential variables", K
        key = (dim(K), a, b, c, bool(r1)); stats[key] = stats.get(key, 0) + 1
    return stats
if __name__ == "__main__":
    tri = lambda *t: sum(1 << i for i in t)
    subs6 = subspaces(6)
    print("subspaces of F_2^6:", len(subs6))
    print("xuv + x'u'v':", sorted(run(3, 3, {tri(0,1,2)}, {tri(3,4,5)}, subs6).items()))
    random.seed(161); bad = 0
    monos3 = [tri(*t) for t in itertools.combinations(range(3), 3)]
    subs7 = subspaces(7); print("subspaces of F_2^7:", len(subs7))
    m4 = [tri(*t) for t in itertools.combinations(range(4), 3)]; m3 = [tri(4,5,6)]
    for T1bits in range(1, 16):
        T1 = {m4[i] for i in range(4) if T1bits >> i & 1}
        r = run(4, 3, T1, set(m3), subs7)
        if not isinstance(r, dict): bad += 1; print("FAIL", T1bits, r)
    print("all 15 nonzero cubics in 4 variables + xuv, all subspaces of F_2^7: failures", bad)
