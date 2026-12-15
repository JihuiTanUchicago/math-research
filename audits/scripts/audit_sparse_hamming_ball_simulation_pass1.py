#!/usr/bin/env python3
"""Second AI audit, run 246: proofs/MONOTONE_SPARSE_HAMMING_BALL_SIMULATION_CHATGPT.md (ChatGPT round 15).

Independent of the note's own check (Section 5), which evaluates f on the "retained" vectors. Here the dual-rail
circuit C is a genuine AND/OR formula on 2n literals (minterm form or maxterm form of a formula WITH negations)
and is evaluated on the substituted literal pairs (x_i, P_i) / (0, 1), consistent or not, exactly as the
construction prescribes. Python 3 standard library only.
"""
import itertools, math, random, sys, time
from functools import lru_cache
random.seed(246)
t0 = time.time()
pc = lambda v: bin(v).count("1")

def monotone_functions(n):
    N = 1 << n
    out = []
    for tt in range(1 << N):
        ok = True
        for x in range(N):
            if tt >> x & 1:
                for i in range(n):
                    if not (tt >> (x | 1 << i) & 1):
                        ok = False; break
                if not ok: break
        if ok: out.append(tt)
    return out

def random_monotone(n):
    tt = 0
    gens = [random.randrange(1, 1 << n) for _ in range(random.randint(1, 4))]
    for x in range(1 << n):
        if any(x & g == g for g in gens): tt |= 1 << x
    return tt

def make_dual(tt, n, form, maxw=None):
    """AND/OR formula on literals (p_i for x_i, q_i for NOT x_i). form 'min': OR of minterms; 'max': AND of
    maxterms. maxw: keep only minterms of weight <= maxw (circuit correct only on weight <= maxw)."""
    full = (1 << n) - 1
    if form == "min":
        ms = [m for m in range(1 << n) if tt >> m & 1 and (maxw is None or pc(m) <= maxw)]
        return lambda p, q: any((p & m) == m and (q & (full ^ m)) == (full ^ m) for m in ms)
    zs = [z for z in range(1 << n) if not tt >> z & 1]
    # maxterm of z: OR_{i: z_i=0} x_i  OR  OR_{i: z_i=1} NOT x_i
    return lambda p, q: all((p & (full ^ z)) or (q & z) for z in zs)

def maps(coords, D):
    for vals in itertools.product(range(D), repeat=len(coords)):
        yield dict(zip(coords, vals))

def perfect_subfamily(coords, D):
    """random maps until every subset of <= D coordinates is injectively coloured by one of them"""
    need = [s for a in range(1, D + 1) for s in itertools.combinations(coords, a)]
    fam = []
    while need:
        h = {i: random.randrange(D) for i in coords}
        left = [s for s in need if len({h[i] for i in s}) < len(s)]
        if len(left) < len(need): fam.append(h); need = left
    return fam or [{i: 0 for i in coords}]

def sec1(C, Acoords, D, fam, xA, pB, qB, guard=True, across=all):
    """T for H(A,B) = f(A,B) OR [|A| > D]; B literals untouched (pB, qB)."""
    Amask = sum(1 << i for i in Acoords)
    if D == 0:
        return bool(xA) or C(pB, qB | Amask)
    res = []
    for h in fam:
        cnt = [0] * D
        for i in Acoords:
            if xA >> i & 1: cnt[h[i]] += 1
        coll = any(c >= 2 for c in cnt)
        P = 0
        for i in Acoords:
            if cnt[h[i]] - (xA >> i & 1) >= 1: P |= 1 << i
        Th = coll
        if not Th:
            for S in range(1 << D):
                if guard and any((S >> j & 1) and cnt[j] == 0 for j in range(D)): continue
                p = pB; q = qB
                for i in Acoords:
                    if S >> h[i] & 1:
                        p |= xA & (1 << i); q |= P & (1 << i)
                    else:
                        q |= 1 << i
                if C(p, q): Th = True; break
        res.append(Th)
    return across(res)

def sec2(Hc, Bcoords, Dm, fam, x, guard=True):
    """Q = [d_- <= Dm] AND H; Hc(xA, pB, qB) is the Section-1 circuit."""
    Bmask = sum(1 << i for i in Bcoords)
    xA = x & ~Bmask
    if Dm == 0:
        return (x & Bmask) == Bmask and Hc(xA, Bmask, 0)
    for psi in fam:
        z = [0] * Dm
        for i in Bcoords:
            if not x >> i & 1: z[psi[i]] += 1
        if any(c >= 2 for c in z): continue
        R = 0
        for i in Bcoords:
            if z[psi[i]] - (1 - (x >> i & 1)) == 0: R |= 1 << i
        V = True
        for S in range(1 << Dm):
            if guard and any((S >> j & 1) and z[j] == 0 for j in range(Dm)): continue      # guard OR_{j in S} U_j
            p = 0; q = 0
            for i in Bcoords:
                if S >> psi[i] & 1:
                    p |= x & (1 << i); q |= R & (1 << i)
                else:
                    p |= 1 << i
            if not Hc(xA, p, q): V = False; break
        if V: return True
    return False

# ---- T1: Section 1, all 168 monotone functions on 4 variables, D = 1..4, all maps, both formula shapes
n = 4; full = 15; MF = monotone_functions(4)
assert len(MF) == 168
cnt = 0
for tt in MF:
    for form in ("min", "max"):
        C = make_dual(tt, n, form)
        for D in (1, 2, 3, 4):
            fam = list(maps(list(range(n)), D))
            for x in range(16):
                want = bool(tt >> x & 1) or pc(x) > D
                assert sec1(C, list(range(n)), D, fam, x, 0, 0) == want, (tt, form, D, x)
                cnt += 1
print("T1 Section 1, n = 4: all 168 monotone f, minterm and maxterm dual rails, D = 1..4, all maps: %d cases OK" % cnt)

# ---- T2: n = 5, 6: random monotone f, random perfect subfamilies (only perfectness is used); promise version
cnt = 0; famsizes = {}
for n in (5, 6):
    for _ in range(25):
        tt = random_monotone(n)
        for D in (1, 2, 3):
            fam = perfect_subfamily(list(range(n)), D)
            famsizes.setdefault((n, D), []).append(len(fam))
            Cs = [make_dual(tt, n, "min"), make_dual(tt, n, "max"), make_dual(tt, n, "min", maxw=D)]
            for x in range(1 << n):
                want = bool(tt >> x & 1) or pc(x) > D
                for C in Cs:
                    assert sec1(C, list(range(n)), D, fam, x, 0, 0) == want
                    cnt += 1
print("T2 Section 1, n = 5, 6: 25 random f each, random perfect families (sizes up to %s), incl. circuits correct"
      " only on weight <= D: %d cases OK" % ({k: max(v) for k, v in famsizes.items()}, cnt))

# ---- T3: negative controls (the 'Important detail' paragraph)
def find_bad(**kw):
    for tt in MF:
        C = make_dual(tt, 4, "min")
        for D in (1, 2):
            fam = list(maps([0, 1, 2, 3], D))
            for x in range(16):
                if sec1(C, [0, 1, 2, 3], D, fam, x, 0, 0, **kw) != (bool(tt >> x & 1) or pc(x) > D):
                    return (tt, D, x)
bad1 = find_bad(guard=False); bad2 = find_bad(across=any)
# Finding (MINOR 1): the note says that dropping the occupancy guards "would be unsound". It is not: on an
# empty selected colour the substituted pair is (0, 0) <= (0, 1), so the unguarded copy is dominated by the
# guarded copy for S minus the empty colours. No counterexample exists among all 168 functions:
assert bad1 is None and bad2 is not None
cnt = 0
for n_ in (5, 6):
    for _ in range(20):
        tt = random_monotone(n_)
        for D in (1, 2, 3):
            fam = perfect_subfamily(list(range(n_)), D)
            for C in (make_dual(tt, n_, "min"), make_dual(tt, n_, "max")):
                for x in range(1 << n_):
                    assert sec1(C, list(range(n_)), D, fam, x, 0, 0, guard=False) == (bool(tt >> x & 1) or pc(x) > D)
                    cnt += 1
print("T3 controls: OR across colourings is wrong at (truth table, D, x) = %s, as the note says; WITHOUT the"
      " occupancy guards the circuit is still exact (n = 4 all f; n = 5, 6: %d cases): the note's remark that"
      " this 'would be unsound' is false (harmless)" % (bad2, cnt))

# ---- T4: Section 2, n = 4: all anchors, D+, D- in {0,1,2}
def run_sec2(tt, n, form, anchors, Ds, allmaps=True):
    c = 0
    C = make_dual(tt, n, form)
    for a in anchors:
        A = [i for i in range(n) if not a >> i & 1]; B = [i for i in range(n) if a >> i & 1]
        for Dp in Ds:
            famA = list(maps(A, Dp)) if Dp and allmaps else (perfect_subfamily(A, Dp) if Dp else None)
            Hc = lru_cache(maxsize=None)(lambda xA, p, q, Dp=Dp, famA=famA, A=A: sec1(C, A, Dp, famA, xA, p, q))
            # the Section-1 circuit with free B rails computes H exactly on consistent B literals
            for x in range(1 << n):
                xB = sum(1 << i for i in B if x >> i & 1); nB = sum(1 << i for i in B if not x >> i & 1)
                assert Hc(x & ~a, xB, nB) == (bool(tt >> x & 1) or pc(x & ~a) > Dp)
            for Dm in Ds:
                famB = list(maps(B, Dm)) if Dm and allmaps else (perfect_subfamily(B, Dm) if Dm else None)
                for x in range(1 << n):
                    want = pc(a & ~x) <= Dm and (pc(x & ~a) > Dp or bool(tt >> x & 1))
                    assert sec2(Hc, B, Dm, famB, x) == want, (tt, a, Dp, Dm, x)
                    assert sec2(Hc, B, Dm, famB, x, guard=False) == want
                    if Dp == Dm and pc(x ^ a) <= Dp: assert want == bool(tt >> x & 1)
                    c += 1
    return c
cnt = 0
for k, tt in enumerate(MF):
    cnt += run_sec2(tt, 4, "min" if k % 2 else "max", range(16), (0, 1, 2))
print("T4 Section 2, n = 4: all 168 f, all 16 anchors, D+, D- in {0,1,2}, all maps, with and without the U_j guards: %d cases OK (%.0f s)"
      % (cnt, time.time() - t0))
cnt = 0
for _ in range(12):
    tt = random_monotone(5)
    cnt += run_sec2(tt, 5, random.choice(("min", "max")), random.sample(range(32), 6), (1, 2, 3), allmaps=False)
print("T5 Section 2, n = 5: 12 random f, 6 random anchors each, D in {1,2,3}, random perfect families: %d cases OK"
      % cnt)

# ---- T6: family-size arithmetic
for D in range(1, 61):
    for a in range(0, D + 1):
        pr = math.prod((D - i) / D for i in range(a))
        assert pr >= math.factorial(a) / a ** a * (1 - 1e-12) if a else True
        assert pr >= math.exp(-D)
for (n, D) in ((8, 2), (10, 3), (12, 4)):
    subsets = [s for s in itertools.combinations(range(n), D)]
    assert len(subsets) <= (n + 1) ** D
    m = math.ceil(math.exp(D) * D * math.log(n + 1)) + 1
    okc = 0
    for _ in range(20):
        fam = [[random.randrange(D) for _ in range(n)] for _ in range(2 * m)]
        if all(any(len({h[i] for i in s}) == D for h in fam) for s in subsets): okc += 1
    print("T6 n=%d D=%d: %d random maps (twice e^D D ln(n+1) + 1) perfect in %d/20 trials" % (n, D, 2 * m, okc))
print("T6 (D)_a / D^a >= a!/a^a >= e^-D for all a <= D <= 60")

# ---- T7: Section 4, a signed measure supported in a ball has <mu, f> = <mu, Q>
n = 4
for _ in range(200):
    tt = random.choice(MF); a = random.randrange(16); D = random.choice((1, 2))
    mu = {x: random.uniform(-3, 3) for x in range(16) if pc(x ^ a) <= D}
    Qv = lambda x: pc(a & ~x) <= D and (pc(x & ~a) > D or bool(tt >> x & 1))
    assert abs(sum(v * (tt >> x & 1) for x, v in mu.items()) - sum(v * Qv(x) for x, v in mu.items())) < 1e-12
    leak = {x: random.uniform(-1, 1) for x in range(16) if pc(x ^ a) > D}
    lhs = sum(v * ((tt >> x & 1) - Qv(x)) for x, v in leak.items())
    assert lhs <= sum(abs(v) for v in leak.values()) + 1e-12
print("T7 Section 4: <mu, f> = <mu, Q> on the ball and leakage bound, 200 random signed measures")
print("ALL TESTS PASSED (%.0f s)" % (time.time() - t0))
