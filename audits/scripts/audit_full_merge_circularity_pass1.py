"""Audit run 255, pass 1 of proofs/HARDNESS_MAGNIFICATION_FULL_MERGE_CIRCULARITY_CHATGPT.md (ChatGPT round 45).
Python 3 standard library only. Run: python3 audits/scripts/audit_full_merge_circularity_pass1.py
Representatives are handled at the level of Boolean functions (truth tables): a "circuit of size <= s" is
any element of the set EASY of functions with circuit complexity <= s (basis AND, OR, NOT, free constants)."""
import random, math, sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_toy_circuits import easy_by_size, var_tables

# ---------------- U1: Theorem B on a toy scale -------------------------------------------------------------
def U1():
    k, nx, s = 3, 2, 3
    nv = k + nx; N = 1 << nv
    easy5, ncirc = easy_by_size(nv, s)
    easyH, _ = easy_by_size(k, s)
    easyX, _ = easy_by_size(nx, s)
    hardH = [h for h in range(1 << (1 << k)) if h not in easyH]
    phis = sorted(easyX)                      # the formulas phi allowed as local circuits: CC(phi) <= s
    def F(H, phi):                            # F(h, x) = H(h) AND phi(x); h = the k leading address bits
        t = 0
        for a in range(N):
            h = a >> nx; x = a & ((1 << nx) - 1)
            if (H >> h) & 1 and (phi >> x) & 1: t |= 1 << a
        return t
    ok = True; pairs = 0
    for H in hardH:
        for phi in phis:
            ok &= ((F(H, phi) in easy5) == (phi == 0)); pairs += 1
    # control: an easy H does not work
    Heasy = [h for h in easyH if easyH[h] <= 1 and h not in (0, 255)]
    ctrl = sum(1 for H in Heasy for phi in phis if phi != 0 and F(H, phi) in easy5)
    # restriction lemma: fixing a variable to a constant never leaves EASY (free constants)
    vs, full = var_tables(nv)
    rest_ok = True; nrest = 0
    for f in easy5:
        for i in range(nv):
            sh = 1 << (nv - 1 - i)
            lowmask = full & ~vs[i]                 # addresses with variable i = 0
            f0 = f & lowmask; f0 |= f0 << sh        # restriction to x_i = 0, as a function of all variables
            f1 = (f & vs[i]) >> sh; f1 |= f1 << sh
            rest_ok &= (f0 in easy5 and easy5[f0] <= easy5[f]) and (f1 in easy5 and easy5[f1] <= easy5[f])
            nrest += 2
    print("U1 Theorem B, toy (k = 3, 2 formula variables, s = 3, %d circuits enumerated, %d easy functions on"
          " 5 variables): FEAS accepts iff phi = 0 for all %d pairs (H hard: %d functions, phi: %d): %s;"
          " control, easy H with phi != 0 accepted: %d cases; restrictions never increase the size: %s (%d)"
          % (ncirc, len(easy5), pairs, len(hardH), len(phis), ok, ctrl, rest_ok, nrest))
    return ok and ctrl > 0 and rest_ok

# ---------------- U2: counting in Theorem B ----------------------------------------------------------------
def U2():
    # circuits of size <= s on k inputs over the full binary basis: each gate = type (16) and two
    # predecessors among inputs, two constants and gates; one output wire.
    ok = True; Cc = 8; B = 16; worst = 0.0; checked = 0; small = []
    for s in list(range(1, 2000)) + [10 ** e for e in range(4, 13)]:
        k = math.ceil(math.log2(B * s * math.log2(s + 2)))
        q = 2 ** k
        # log2 of the number of circuit descriptions of size <= s
        logcount = math.log2(s + 1) + s * (4 + 2 * math.log2(s + k + 2)) + math.log2(s + k + 2)
        ok &= logcount <= Cc * s * math.log2(s + k + 2)
        ok &= q > Cc * s * math.log2(s + k + 2)                # H harder than s exists
        if not q > Cc * (s + 3) * math.log2(s + 3 + k + 2):    # H harder than s + 3 (slack for constants)
            small.append(s)
        ok &= q <= 2 * B * s * math.log2(s + 2)
        worst = max(worst, Cc * s * math.log2(s + k + 2) / q); checked += 1
    # exact toy count
    e3, _ = easy_by_size(3, 3)
    ok &= max(small) < 6
    print("U2 counting: log2 #circuits <= 8 s log2(s+k+2), q = 2^k > 8 s log2(s+k+2) and q <= 32 s log2(s+2)"
          " with B = 16: %s (%d values of s up to 10^12, max ratio %.3f); the version with slack,"
          " q > 8 (s+3) log2(s+k+5), fails only for s in %s; exact toy: %d of 256 functions"
          " on 3 variables have size <= 3" % (ok, checked, worst, small, len(e3)))
    # MMW regime: q <= d = s^2 / (100 log2 s) from which s?
    f = lambda t: 2 * B * t * math.log2(t + 2) <= t * t / (100 * math.log2(t))
    lo, hi = 2, 10 ** 9
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if f(mid): hi = mid
        else: lo = mid
    first = hi
    ok &= all(f(first * j) for j in (1, 2, 10, 1000, 10 ** 6)) and not f(first - 1)
    print("    q <= d = s^2/(100 log2 s) holds exactly from s = %d on (bound q <= 32 s log2(s+2), B = 16)" % first)
    return ok

# ---------------- U4: choice invariance; U5: union of reachable states -------------------------------------
def build_tree(lo, length, arities):
    if length == 1: return ('leaf', lo, 1, [])
    d = arities[0]; step = length // d
    return ('node', lo, length, [build_tree(lo + i * step, step, arities[1:]) for i in range(d)])
def run(tree, table, E, choose, L, trace=None):
    """returns the representative (truth table) or None; choose(node, query, candidates) picks one"""
    kind, lo, length, ch = tree
    if kind == 'leaf':
        return ((1 << L) - 1) if (table >> lo) & 1 else 0
    reps = [run(c, table, E, choose, L, trace) for c in ch]
    if trace is not None: trace[(lo, length)] = tuple(reps)
    if any(r is None for r in reps): return None
    cands = [g for g in E if all((g ^ r) & (((1 << c[2]) - 1) << c[1]) == 0 for c, r in zip(ch, reps))]
    if not cands: return None
    return choose((lo, length), tuple(reps), cands)
def U4():
    nv = 3; L = 8; ok = True; runs = 0; ctrl_bad = 0
    for s in (1, 2, 3):
        easy, _ = easy_by_size(nv, s); E = sorted(easy)
        for arities in ([2, 2, 2], [4, 2], [2, 4], [8]):
            tree = build_tree(0, L, arities)
            for seed in range(3):
                rr = random.Random(seed * 31 + s)
                for t in range(1 << L):
                    rep = run(tree, t, E, lambda node, q, c: rr.choice(c), L)
                    ok &= ((rep is not None) == (t in easy)) and (rep is None or rep == t); runs += 1
            # control: a solver that only matches its first child is not choice invariant
            def lazy(tree, table):
                kind, lo, length, ch = tree
                if kind == 'leaf': return ((1 << L) - 1) if (table >> lo) & 1 else 0
                reps = [lazy(c, table) for c in ch]
                if any(r is None for r in reps): return None
                c0 = ch[0]; m = ((1 << c0[2]) - 1) << c0[1]
                cands = [g for g in E if (g ^ reps[0]) & m == 0]
                return cands[0] if cands else None
            ctrl_bad += sum(1 for t in range(1 << L) if (lazy(tree, t) is not None) != (t in easy))
    print("U4 choice invariance: root success iff CC(table) <= s, root representative = table: %s (%d runs:"
          " all 256 tables, s = 1, 2, 3, tree shapes 2-2-2, 4-2, 2-4, 8, random valid choices); control,"
          " solver matching one child only: %d wrong root bits" % (ok, runs, ctrl_bad))
    return ok and ctrl_bad > 0
def U5():
    nv = 3; L = 8; ok = True; pairs = 0; feas = 0
    for s in (1, 2):
        easy, _ = easy_by_size(nv, s); E = sorted(easy)
        tree = build_tree(0, L, [2, 2, 2])             # root children [0,4), [4,8): non-leaves
        for D1 in E:
            for D2 in E:
                table = (D1 & 0x0F) | (D2 & 0xF0)
                legal = [True]
                def choose(node, query, cands, D1=D1, D2=D2):
                    lo, length = node
                    if length < L:                      # node inside (or equal to) a child subtree: override
                        D = D1 if lo < 4 else D2
                        if D not in cands: legal[0] = False
                        return D
                    return cands[0]                     # canonical solver elsewhere
                trace = {}
                rep = run(tree, table, E, choose, L, trace)
                ok &= legal[0] and trace[(0, L)] == (D1, D2) and ((rep is not None) == (table in easy))
                pairs += 1; feas += rep is not None
        # consistency of an override as a function of (node, query): the query determines the table on
        # the interval of the node, so the same output is valid for every table reaching the same query
    print("U5 union of reachable states: for every pair (D1, D2) of size <= s the root of the 2-2-2 tree"
          " receives exactly (D1, D2) under a legal strategy: %s (%d pairs, s = 1, 2; %d feasible)" % (ok, pairs, feas))
    return ok

if __name__ == "__main__":
    res = [U1(), U2(), U4(), U5()]
    print("ALL OK" if all(res) else "FAILURE", res)
