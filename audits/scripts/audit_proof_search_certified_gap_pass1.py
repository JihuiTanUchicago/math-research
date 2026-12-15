#!/usr/bin/env python3
"""Second AI audit, run 246: proofs/HARDNESS_MAGNIFICATION_PROOF_SEARCH_CERTIFIED_GAP_AND_OWF_CHATGPT.md
(ChatGPT round 59). Tests of the parts that are proved in the note itself (the imported theorems of
Atserias-Muller, PAP, Haken are not testable here). Python 3 standard library only.
Literals: +v / -v (v >= 1). Clauses: frozensets of literals.
"""
import itertools, random, sys, time
from fractions import Fraction
random.seed(2460)
t0 = time.time()

# ------------------------------------------------------------------ S1: Cutting Planes refutation of PHP_h
# A line is (coeffs dict var->int, rhs) meaning sum coeffs*x >= rhs. Rules: axiom, nonnegative integer
# combination, division by c > 0 dividing all coefficients with rounding up of the right-hand side.
def cp_php(h):
    P = h + 1
    var = lambda i, j: (i, j)
    axioms = set()
    lines = []          # (coeffs, rhs, justification)
    def add(co, rhs, just):
        co = {k: v for k, v in co.items() if v}
        lines.append((co, rhs, just)); return len(lines) - 1
    def comb(parts):    # parts: list of (multiplier >= 0, line index)
        co = {}; rhs = 0
        for m, k in parts:
            assert m >= 0
            for v, c in lines[k][0].items(): co[v] = co.get(v, 0) + m * c
            rhs += m * lines[k][1]
        return add(co, rhs, ("comb", parts))
    def div(k, c):
        co, rhs, _ = lines[k]
        assert c > 0 and all(v % c == 0 for v in co.values())
        return add({v: x // c for v, x in co.items()}, -((-rhs) // c), ("div", k, c))   # ceil(rhs / c)
    pig = [add({var(i, j): 1 for j in range(h)}, 1, "axiom pigeon") for i in range(P)]
    excl = {}
    for j in range(h):
        for i in range(P):
            for k in range(i + 1, P):
                excl[i, k, j] = add({var(i, j): -1, var(k, j): -1}, -1, "axiom hole")   # x_ij + x_kj <= 1
    holes = []
    for j in range(h):
        cur = excl[0, 1, j]                       # S <= 1 on the first two pigeons
        for k in range(2, P):                     # S has k variables; add pigeon k
            s1 = comb([(1, excl[i, k, j]) for i in range(k)])          # S + k x <= k
            s2 = comb([(1, s1), (k - 1, cur)])                         # k S + k x <= 2k - 1
            cur = div(s2, k)                                           # S + x <= floor((2k-1)/k) = 1
            assert lines[cur][1] == -1 and set(lines[cur][0].values()) == {-1} and len(lines[cur][0]) == k + 1
        holes.append(cur)
    fin = comb([(1, k) for k in holes] + [(1, k) for k in pig])        # 0 >= (h + 1) - h = 1
    assert lines[fin][0] == {} and lines[fin][1] == 1
    # semantic soundness of every line on all 0/1 points for small h (independent of the rule checker)
    if h <= 3:
        vs = [var(i, j) for i in range(P) for j in range(h)]
        for bits in itertools.product((0, 1), repeat=len(vs)):
            a = dict(zip(vs, bits))
            if all(sum(c * a[v] for v, c in lines[k][0].items()) >= lines[k][1] for k in pig + list(excl.values())):
                raise AssertionError("PHP satisfiable?")
        # each derived line is implied over the integers by its premises: check division steps pointwise
        for co, rhs, just in lines:
            if just[0] == "div":
                pco, prhs, _ = lines[just[1]]
                for bits in itertools.product((0, 1), repeat=len(vs)):
                    a = dict(zip(vs, bits))
                    if sum(c * a[v] for v, c in pco.items()) >= prhs:
                        assert sum(c * a[v] for v, c in co.items()) >= rhs
    mx = max([abs(c) for co, _, _ in lines for c in co.values()] + [abs(r) for _, r, _ in lines])
    return len(lines), mx
for h in range(1, 9):
    L, mx = cp_php(h)
    print("S1 PHP_%d: CP refutation verified, %d lines (h^3 = %d), largest integer %d" % (h, L, h ** 3, mx))

# ------------------------------------------------------------------ S2: Section 2, disjoint padding
def resolve(c1, c2, x):
    return frozenset((c1 - {x}) | (c2 - {-x}))

def closure_single_component(A, B):
    """every clause derivable by pure resolution from A and B (disjoint variables) lies in one component"""
    va = {abs(l) for c in A for l in c}; vb = {abs(l) for c in B for l in c}
    known = set(A) | set(B); frontier = list(known)
    while frontier:
        c = frontier.pop()
        for d in list(known):
            for l in c:
                if -l in d:
                    r = resolve(c, d, l)
                    vr = {abs(t) for t in r}
                    assert vr <= va or vr <= vb
                    if r not in known and len(known) < 20000: known.add(r); frontier.append(r)
    return len(known), frozenset() in known

def random_unsat(vars_, nclauses):
    while True:
        cl = set()
        for _ in range(nclauses):
            k = random.randint(1, min(3, len(vars_)))
            cl.add(frozenset(random.choice((1, -1)) * v for v in random.sample(vars_, k)))
        if not any(all(any((l > 0) == bool(a >> i & 1) for l in c for i, v in enumerate(vars_) if abs(l) == v)
                       for c in cl) for a in range(1 << len(vars_))):
            return sorted(cl, key=sorted)

def random_refutation(axioms, allvars):
    """Resolution refutation WITH weakening (also by literals of the other component, also producing
    tautologies), from a DPLL tree with a random variable order per branch. Lines: (clause, rule, parents)."""
    lines = []
    def emit(c, rule, par):
        lines.append((frozenset(c), rule, par)); return len(lines) - 1
    def rec(assign):
        fals = [c for c in axioms if all(-l in assign for l in c)]
        if fals:
            k = emit(random.choice(fals), "axiom", ())
        else:
            free = [v for v in allvars if v not in assign and -v not in assign]
            x = random.choice(free)
            k0 = rec(assign | {-x}); k1 = rec(assign | {x})     # clause of k0 may contain x, of k1 may contain -x
            c0, c1 = lines[k0][0], lines[k1][0]
            if x not in c0:
                if random.random() < 0.5: k = k0; c0 = None
                else: k0 = emit(c0 | {x}, "weak", (k0,)); c0 = lines[k0][0]
            if c0 is not None:
                if -x not in c1:
                    k1 = emit(c1 | {-x}, "weak", (k1,)); c1 = lines[k1][0]
                k = emit(resolve(c0, c1, x), "res:%d" % x, (k0, k1))
        if random.random() < 0.3 and lines[k][0]:                 # gratuitous weakening, removed again
            y = random.choice(allvars); s = random.choice((1, -1)) * y
            c = lines[k][0]
            if s not in c:
                kw = emit(c | {s}, "weak", (k,))
                # resolve the junk literal away against a second weakened copy
                kw2 = emit(c | {-s}, "weak", (k,))
                k = emit(resolve(lines[kw][0], lines[kw2][0], s) if s > 0 else resolve(lines[kw2][0], lines[kw][0], -s),
                         "res:%d" % abs(s), (kw, kw2) if s > 0 else (kw2, kw))
        return k
    k = rec(frozenset())
    assert lines[k][0] == frozenset()
    if k != len(lines) - 1: emit(frozenset(), "weak", (k,))     # trivial weakening so that the last line is empty
    return lines

def check_refutation(lines, axioms, weakening):
    for c, rule, par in lines:
        if rule == "axiom": assert c in axioms
        elif rule == "weak": assert weakening and lines[par[0]][0] <= c
        else:
            x = int(rule[4:]); assert x in lines[par[0]][0] and -x in lines[par[1]][0]
            assert c == resolve(lines[par[0]][0], lines[par[1]][0], x)
    assert lines[-1][0] == frozenset()

def simulate(lines):
    """the note's subclause simulation; returns pure-resolution lines and, for each old line, its new index"""
    new = []; where = []
    for c, rule, par in lines:
        if rule == "axiom":
            new.append((c, "axiom", ())); where.append(len(new) - 1)
        elif rule == "weak":
            where.append(where[par[0]])
        else:
            x = int(rule[4:]); a, b = where[par[0]], where[par[1]]
            if x not in new[a][0]: where.append(a)
            elif -x not in new[b][0]: where.append(b)
            else:
                new.append((resolve(new[a][0], new[b][0], x), rule, (a, b))); where.append(len(new) - 1)
        assert new[where[-1]][0] <= c
    return new, where

stats = {"A": 0, "B": 0}; tot = 0; maxshrink = 0
for trial in range(400):
    na = random.randint(1, 3); nb = random.randint(1, 3)
    VA = list(range(1, na + 1)); VB = list(range(na + 1, na + nb + 1))
    A = random_unsat(VA, random.randint(2, 7)); B = random_unsat(VB, random.randint(2, 7))
    if trial < 60:
        size, has_empty = closure_single_component(A, B); assert has_empty
    lines = random_refutation(A + B, VA + VB)
    check_refutation(lines, set(A + B), True)
    new, where = simulate(lines)
    end = where[-1]; assert new[end][0] == frozenset()
    anc = set(); stack = [end]
    while stack:
        k = stack.pop()
        if k in anc: continue
        anc.add(k); stack.extend(new[k][2])
    order = sorted(anc); idx = {k: i for i, k in enumerate(order)}
    comp = [(new[k][0], new[k][1], tuple(idx[p] for p in new[k][2])) for k in order]
    vs = {abs(l) for c, _, _ in comp for l in c}
    side = "A" if vs <= set(VA) else "B"
    assert vs <= set(VA) or vs <= set(VB)
    check_refutation(comp, set(A) if side == "A" else set(B), False)     # pure Resolution refutation of ONE component
    assert len(comp) <= len(lines)
    stats[side] += 1; tot += 1; maxshrink = max(maxshrink, len(lines) - len(comp))
print("S2 disjoint padding: 400 random refutations with weakening (cross-component literals, tautologies) of"
      " A AND B; subclause simulation + ancestor trace gives a pure Resolution refutation of one component,"
      " never longer: %d of A, %d of B (largest saving %d lines); closure of 60 pairs single-component"
      % (stats["A"], stats["B"], maxshrink))

# ------------------------------------------------------------------ S3: Lemma C and the selector gadget
def restrict(F, lits):
    out = []
    for c in F:
        if any(l in lits for l in c): continue
        out.append(frozenset(l for l in c if -l not in lits))
    return out
def sat(F, n):
    for a in range(1 << n):
        lits = {(v if a >> (v - 1) & 1 else -v) for v in range(1, n + 1)}
        if all(any(l in lits for l in c) for c in F): return lits
    return None
def unit_refutable(F):
    """the 'short proof' predicate of the toy system Q: refuted by unit propagation"""
    F = [set(c) for c in F]
    while True:
        if any(len(c) == 0 for c in F): return True
        u = next((next(iter(c)) for c in F if len(c) == 1), None)
        if u is None: return False
        F = [c - {-u} for c in F if u not in c]
def lemmaC(F, n, adversary):
    pref = set()
    for v in range(1, n + 1):
        G = restrict(F, pref | {-v})
        if sat(G, n): side = "SAT"
        elif unit_refutable(G): side = "UNSAT"
        else: side = adversary()
        pref.add(-v if side == "SAT" else v)
    return all(any(l in pref for l in c) for c in F)
def has_property(F, n):
    def rec(pref, v):
        if v > n: return True
        for b in (-v, v):
            G = restrict(F, pref | {b})
            if sat(G, n):
                if not rec(pref | {b}, v + 1): return False
            elif not unit_refutable(G): return False
        return True
    return rec(set(), 1)
n = 5; withp = without = failed_ctrl = 0
for _ in range(600):
    F = [frozenset(random.choice((1, -1)) * v for v in random.sample(range(1, n + 1), random.choice((2, 3))))
         for _ in range(random.randint(8, 16))]
    if not sat(F, n): 
        for adv in (lambda: "SAT", lambda: "UNSAT"): assert not lemmaC(F, n, adv)   # final check never passes
        continue
    if has_property(F, n):
        withp += 1
        for adv in (lambda: "SAT", lambda: "UNSAT", lambda: random.choice(("SAT", "UNSAT"))):
            assert lemmaC(F, n, adv)
    else:
        without += 1
        if not lemmaC(F, n, lambda: "SAT"): failed_ctrl += 1
print("S3 Lemma C (toy Q = unit propagation, separator adversarial off the promise): %d satisfiable CNFs with the"
      " property, assignment always found; %d without it, of which the search fails on %d (control)"
      % (withp, without, failed_ctrl))
assert withp > 20 and failed_ctrl > 0
for _ in range(200):
    H = random_unsat([2, 3, 4], random.randint(3, 8))
    F = [frozenset(c | {1}) for c in H]
    assert sat(F, 4) and sorted(map(sorted, restrict(F, {-1}))) == sorted(map(sorted, H))
    assert restrict(F, {1}) == []
print("S3 selector gadget: F = AND (b OR C) is satisfiable and F|b=0 is H literally, 200 random unsatisfiable H")

# ------------------------------------------------------------------ S4: Theorem B, reverse direction
# all-length padding arithmetic
def iroot(t, B):
    r = int(round(t ** (1.0 / B)))
    while r ** B > t: r -= 1
    while (r + 1) ** B <= t: r += 1
    return r
for B in (1, 2, 3, 4):
    p = lambda lam: lam ** B - 3 * lam if B > 1 else lam        # a seed length <= lam^B
    for t in range(1, 4000):
        lam = iroot(t, B)
        assert lam ** B <= t < (lam + 1) ** B and p(lam) <= t
    for lam in range(1, 12):
        assert (lam + 1) ** B - lam ** B <= B * (lam + 1) ** (B - 1)
print("S4 all-length padding: lambda = floor(t^(1/B)), seed fits in t bits, at most B (lambda+1)^(B-1) lengths"
      " per lambda, B = 1..4")
# toy witnessed sampler: many seeds give the same formula with different proofs; any preimage of T gives a
# valid refutation of the SAME formula
POOL = [random_unsat([1, 2, 3], 6) for _ in range(8)]
def sampler(r):
    F = POOL[r >> 5]
    st = random.getstate(); random.seed(r)
    pi = random_refutation(F, [1, 2, 3]); random.setstate(st)
    return F, pi
outs = {r: sampler(r) for r in range(256)}
proofs = set()
for r in range(256):
    for r2 in range(256):
        if outs[r2][0] == outs[r][0]:
            check_refutation(outs[r2][1], set(outs[r][0]), True)
    proofs.add((r >> 5, tuple(outs[r][1])))
print("S4 toy sampler: every preimage of T(r) = F_r carries a valid refutation of F_r (256 seeds, 8 formulas,"
      " %d distinct proofs)" % len(proofs))
print("ALL TESTS PASSED (%.0f s)" % (time.time() - t0))
