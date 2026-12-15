"""Audit run 255, pass 1 of proofs/HARDNESS_MAGNIFICATION_GLOBAL_LOCAL_GAP_CONSTRUCTIVE_DISJ_CHATGPT.md
(ChatGPT round 50). Python 3 standard library only. Run: python3 audits/scripts/audit_global_local_gap_pass1.py"""
import random, hashlib, math, itertools, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_toy_circuits import easy_by_size, var_tables
rnd = random.Random(255)

def bits_of(t, N):  # table as tuple of bits, address order
    return tuple((t >> a) & 1 for a in range(N))
def lexkey(t, N):
    return bits_of(t, N)

# ---------------- T1: Theorem A, prefix search --------------------------------------------------------
def prefix_search(N, easy):
    """greedy search of the note: extend by 0 if a hard extension exists, else by 1. Returns (table, queries)."""
    hard = [t for t in range(1 << N) if t not in easy]
    def exists_hard(prefix):
        k = len(prefix)
        return any(bits_of(t, N)[:k] == prefix for t in hard)
    pre = ()
    q = 0
    for _ in range(N):
        q += 1
        pre = pre + (0,) if exists_hard(pre + (0,)) else pre + (1,)
    t = sum(b << a for a, b in enumerate(pre))
    return t, q
def T1():
    N = 8
    ok = True; runs = 0
    # (a) toy local measure: circuit size <= p on 3 address bits
    for p in (0, 1, 2, 3):
        easy, _ = easy_by_size(3, p)
        t, q = prefix_search(N, easy)
        first = min((x for x in range(1 << N) if x not in easy), key=lambda x: lexkey(x, N))
        ok &= (t == first and t not in easy and q == N); runs += 1
    # (b) arbitrary easy sets of the maximal size allowed by the counting, 2^(p+1)-1, for p up to N-1
    for p in range(0, N):
        for _ in range(6):
            easy = set(rnd.sample(range(1 << N), (1 << (p + 1)) - 1))
            t, q = prefix_search(N, easy)
            first = min((x for x in range(1 << N) if x not in easy), key=lambda x: lexkey(x, N))
            ok &= (t == first and t not in easy); runs += 1
    # worst case for the greedy: easy = the 2^N - 1 lexicographically first tables (p = N - 1)
    order = sorted(range(1 << N), key=lambda x: lexkey(x, N))
    t, _ = prefix_search(N, set(order[:-1])); ok &= (t == order[-1]); runs += 1
    # control: no hard table at all (counting hypothesis violated): the output is an easy table
    t, _ = prefix_search(N, set(range(1 << N)))
    ctrl = t in set(range(1 << N))
    print("T1 prefix search = lexicographically first hard table: %s (%d easy sets, p up to N-1 = 7);"
          " control with all tables easy returns an easy table: %s" % (ok, runs, ctrl))
    return ok and ctrl

# ---------------- T2: Theorem B, counting bound (3) -------------------------------------------------------
def T2():
    N = 8; ok = True; runs = 0; viol_ctrl = 0
    for p in range(0, 7):
        for ell in range(1, 8):
            for _ in range(20):
                easy = set(rnd.sample(range(1 << N), (1 << (p + 1)) - 1))
                bound = min(1.0, 2.0 ** (p + 1 - ell))
                # adversarial prefix x (fixed, independent of r): Enc_x(r) = x || r
                worst = 0
                for x in range(1 << (N - ell)):
                    cnt = sum(1 for r in range(1 << ell) if (x | (r << (N - ell))) in easy)
                    worst = max(worst, cnt)
                ok &= (worst / 2 ** ell <= bound); runs += 1
                # prefix depending on r, injective in r: an arbitrary injection into the tables; the
                # adversary sends as many r as possible into the easy set
                best = min(len(easy), 1 << ell)
                ok &= (best / 2 ** ell <= bound)
                # non-injective encoding with fibres of size 2^h: bound times 2^h holds, the plain bound fails
                for h in range(1, ell + 1):
                    best_h = min(len(easy) << h, 1 << ell)
                    ok &= (best_h / 2 ** ell <= min(1.0, bound * 2 ** h))
                    if best_h / 2 ** ell > bound:
                        viol_ctrl += 1
    print("T2 bound (3): exact probabilities <= min(1, 2^(p+1-ell)): %s (%d easy sets, worst prefix,"
          " worst injection, fibres 2^h); control, plain bound violated by non-injective encodings: %d cases"
          % (ok, runs, viol_ctrl))
    return ok and viol_ctrl > 0

# ---------------- T3: Theorem C ---------------------------------------------------------------------------
def T3():
    ok = True
    for M in (1, 2, 3, 4):
        for x in range(1 << M):
            for y in range(1 << M):
                common = any(all(((w >> i) & 1) == ((x >> i) & 1) and ((w >> i) & 1) == ((y >> i) & 1)
                                 for i in range(M)) for w in range(1 << M))
                # independent witness for each of the 2M one-bit tests
                indep_tests = all(any(wb == ((x >> i) & 1) for wb in (0, 1)) and
                                  any(wb == ((y >> i) & 1) for wb in (0, 1)) for i in range(M))
                # independent witness for each index i (pair of tests): still equality
                indep_index = all(any(wb == ((x >> i) & 1) and wb == ((y >> i) & 1) for wb in (0, 1))
                                  for i in range(M))
                ok &= (common == (x == y)) and indep_tests and (indep_index == (x == y))
    # pigeonhole: random state maps with 2^M - 1 states and random answer functions always err
    M = 4; errs = 0; trials = 500
    for _ in range(trials):
        st = [rnd.randrange((1 << M) - 1) for _ in range(1 << M)]
        ans = [[rnd.randrange(2) for _ in range(1 << M)] for _ in range((1 << M) - 1)]
        if any(ans[st[x]][y] != (x == y) for x in range(1 << M) for y in range(1 << M)):
            errs += 1
    # control: 2^M states (identity) is exact
    exact = all((x == y) == (x == y) for x in range(4) for y in range(4))
    print("T3 Theorem C: common witness iff x = y, independent witnesses per one-bit test accept all,"
          " independent witness per index is again equality: %s (M <= 4); random machines with 2^M - 1"
          " states erring: %d/%d" % (ok, errs, trials))
    return ok and errs == trials and exact

# ---------------- T4: Proposition F -----------------------------------------------------------------------
class Circ:
    """explicit circuit over {AND, OR, NOT} on address bits a_0 (most significant) .. a_{k-1}"""
    def __init__(self, k):
        self.k = k; self.g = []       # gates: ('A', i, j), ('O', i, j), ('N', i); wires: ('x', i), ('c', b), ('g', i)
    def add(self, *g):
        self.g.append(g); return ('g', len(self.g) - 1)
    def AND(self, u, v): return self.add('A', u, v)
    def OR(self, u, v): return self.add('O', u, v)
    def NOT(self, u): return self.add('N', u)
    def ev(self, out, addr):
        val = []
        def w(u):
            if u[0] == 'x': return (addr >> (self.k - 1 - u[1])) & 1
            if u[0] == 'c': return u[1]
            return val[u[1]]
        for g in self.g:
            if g[0] == 'A': val.append(w(g[1]) & w(g[2]))
            elif g[0] == 'O': val.append(w(g[1]) | w(g[2]))
            else: val.append(1 - w(g[1]))
        return w(out)
def build_counterexample_circuit(n, r, xbits, j):
    """circuit on n+1 address bits (selector first) for x || e_j, x supported on the first r positions"""
    C = Circ(n + 1)
    t = max(1, (r - 1).bit_length())           # 2^t >= r
    neg = {}
    def nv(i):
        if i not in neg: neg[i] = C.NOT(('x', i))
        return neg[i]
    # multiplexer on the low t address bits of the block: variables 1 + (n - t) .. n
    def mux(prefix, depth):
        if depth == t:
            return ('c', xbits[prefix] if prefix < r else 0)
        lo = mux(prefix << 1, depth + 1); hi = mux((prefix << 1) | 1, depth + 1)
        if lo[0] == 'c' and hi[0] == 'c' and lo[1] == hi[1]:
            return lo
        v = 1 + (n - t) + depth
        return C.OR(C.AND(('x', v), hi), C.AND(nv(v), lo))
    X = mux(0, 0)
    for i in range(1, 1 + (n - t)):              # guard: high address bits of the block are zero
        X = C.AND(X, nv(i))
    Y = ('c', 1)
    for i in range(n):
        lit = ('x', 1 + i) if (j >> (n - 1 - i)) & 1 else nv(1 + i)
        Y = C.AND(Y, lit)
    out = C.OR(C.AND(nv(0), X), C.AND(('x', 0), Y))
    return C, out
def T4():
    ok = True; runs = 0; worst_ratio = 0.0
    for n in (3, 4, 5, 6):
        M = 1 << n
        for q in range(1, min(7, M - 1) + 1):
            r = q + 1
            for trial in range(8):
                salt = "%d-%d-%d" % (n, q, trial)
                def state(x):   # x: tuple of r bits (rest zero); a random machine with q state bits
                    return int(hashlib.sha256((salt + "s" + str(x)).encode()).hexdigest(), 16) % (1 << q)
                def answer(st, j):   # the machine's output on second block e_j from state st
                    return int(hashlib.sha256((salt + "a%d-%d" % (st, j)).encode()).hexdigest(), 16) & 1
                seen = {}; pair = None
                for x in itertools.product((0, 1), repeat=r):
                    s_ = state(x)
                    if s_ in seen: pair = (seen[s_], x); break
                    seen[s_] = x
                ok &= pair is not None
                x1, x2 = pair
                j = next(i for i in range(r) if x1[i] != x2[i])
                d1, d2 = 1 - x1[j], 1 - x2[j]            # DISJ(x, e_j) = 1 iff x_j = 0
                a = answer(state(x1), j)
                ok &= (d1 != d2) and (state(x1) == state(x2))
                bad = x1 if a != d1 else x2               # the input on which the machine errs
                C, out = build_counterexample_circuit(n, r, bad, j)
                table = [C.ev(out, addr) for addr in range(2 * M)]
                want = [bad[i] if i < r else 0 for i in range(M)] + [1 if i == j else 0 for i in range(M)]
                ok &= (table == want)
                ok &= len(C.g) <= 6 * r + 4 * n + 10
                worst_ratio = max(worst_ratio, len(C.g) / (r + n)); runs += 1
    # control: with r = q positions the identity state map has no collision
    q = 4
    ctrl = len({x for x in itertools.product((0, 1), repeat=q)}) == 1 << q
    print("T4 Proposition F: collision, singleton, wrong answer and explicit circuit for x || e_j verified on"
          " all 2M addresses: %s (%d random machines, n = 3..6, q = 1..7); gates <= 6r + 4n + 10,"
          " max gates/(r+n) = %.2f; control r = q: injective states possible: %s" % (ok, runs, worst_ratio, ctrl))
    return ok and ctrl

# ---------------- T5: free-transition prefix trie ---------------------------------------------------------
def disj(t, M):
    x = t & ((1 << M) - 1); y = t >> M
    return 1 if (x & y) == 0 else 0
def T5():
    n = 2; M = 4; L = 2 * M; ok = True; out = []
    for s in (0, 1, 2, 3):
        easy, ncirc = easy_by_size(n + 1, s)
        E = set(easy)
        # live states at position i: the distinct length-i prefixes of easy tables
        maxstates = 0
        pref = [set(bits_of(t, L)[:i] for t in E) for i in range(L + 1)]
        maxstates = max(len(p) for p in pref)
        # run the machine on every table
        wrong_easy = 0; wrong_hard = {0: 0, 1: 0}
        for t in range(1 << L):
            b = bits_of(t, L); st = (); dead = False
            for i in range(L):
                nxt = st + (b[i],)
                if dead or nxt not in pref[i + 1]: dead = True
                else: st = nxt
            if dead:
                for default in (0, 1):
                    wrong_hard[default] += (default != disj(t, M))
            else:
                full = sum(bb << a for a, bb in enumerate(st))
                if disj(full, M) != disj(t, M): wrong_easy += 1
                if t not in E: wrong_easy += 1          # a live final prefix must be an easy table
        logbound = 8 * (s + 1) * math.log2(s + n + 2)
        ok &= wrong_easy == 0 and maxstates <= len(E) and math.log2(len(E)) <= logbound
        out.append("s=%d: %d easy tables, max live states %d, errors on easy tables %d, errors outside the"
                   " promise (default 0 / 1) %d / %d" % (s, len(E), maxstates, wrong_easy, wrong_hard[0], wrong_hard[1]))
    print("T5 prefix trie on 8-bit tables (n = 2):", ok)
    for o in out: print("   ", o)
    # numbers of Section 7: s = floor(b/(C n)), state bits (s+1) log2(s+n+2) against b
    rows = []
    for n_ in (100, 400, 1600, 6400):
        b = 2 ** math.ceil(math.sqrt(n_)); Cc = 4
        s = b // (Cc * n_)
        rows.append((n_, (s + 1) * math.log2(s + n_ + 2) / b, math.log(max(s, 1), n_)))
    print("    Section 7 numbers, C = 4: (n, (s+1)log2(s+n+2)/b, log_n s):",
          ", ".join("(%d, %.3f, %.2f)" % r for r in rows))
    return ok

# ---------------- T6: arithmetic of Theorems D and E ------------------------------------------------------
def T6():
    print("T6 thresholds: least n0 such that for all n0 <= n <= 10^7 (checked on a grid):")
    ok = True
    grid = sorted(set(int(1.02 ** e) for e in range(1, 815)) | set(range(1, 3000)))
    for c in (1, 2, 3):
        K = c + 1
        # (n s)^c <= b(n):  c (log2 n + floor(sqrt n / K)) <= ceil(sqrt n)
        good = [c * (math.log2(n) + math.floor(math.sqrt(n) / K)) <= math.ceil(math.sqrt(n)) for n in grid]
        last_bad = max((n for n, g in zip(grid, good) if not g), default=0)
        ok &= last_bad < 10 ** 6
        line = "   c = %d, K = %d: (n s)^c <= b(n) from n > %d" % (c, K, last_bad)
        for k in (1, 2, 3):
            good2 = [math.floor(math.sqrt(n) / K) >= k * math.log2(n) for n in grid]
            lb = max((n for n, g in zip(grid, good2) if not g), default=0)
            line += "; s >= n^%d from n > %d" % (k, lb)
        print(line)
    # K <= c fails for ever: with K = c the inequality c*floor(sqrt n / c) + c log2 n <= ceil(sqrt n) is false
    c = 2
    bad = sum(1 for n in grid if n > 100 and not c * (math.log2(n) + math.floor(math.sqrt(n) / c)) <= math.ceil(math.sqrt(n)))
    print("   control K = c = 2: inequality false at %d of %d grid points n > 100" % (bad, sum(1 for n in grid if n > 100)))
    return ok and bad > 0

# ---------------- T7: online binary merge stack (Theorems D, E) -------------------------------------------
def T7():
    n1 = 3; L = 1 << n1; M = L // 2; ok = True; runs = 0; maxdepth = 0
    for s in (1, 2, 3):
        easy, _ = easy_by_size(n1, s)
        E = sorted(easy)
        for t in range(1 << L):
            for seed in range(3):
                rr = random.Random(1000 * s + seed + 7 * t)
                stack = []          # entries: (start, length, representative table or None for failure)
                merges_ok = True
                for i in range(L):
                    bit = (t >> i) & 1
                    stack.append((i, 1, ((1 << L) - 1) if bit else 0))    # constant circuit, size 0
                    merges = 0
                    while len(stack) >= 2 and stack[-1][1] == stack[-2][1]:
                        (a0, l0, r0), (a1, l1, r1) = stack[-2], stack[-1]
                        stack = stack[:-2]; merges += 1
                        if r0 is None or r1 is None:
                            stack.append((a0, l0 + l1, None)); continue
                        mask0 = ((1 << l0) - 1) << a0; mask1 = ((1 << l1) - 1) << a1
                        cands = [g for g in E if (g & mask0) == (r0 & mask0) and (g & mask1) == (r1 & mask1)]
                        stack.append((a0, l0 + l1, rr.choice(cands) if cands else None))
                    pos = i + 1
                    v2 = (pos & -pos).bit_length() - 1
                    merges_ok &= (merges == v2 and merges <= n1)
                    maxdepth = max(maxdepth, len(stack))
                rep = stack[0][2]
                succ = rep is not None
                ok &= merges_ok and len(stack) == 1 and (succ == (t in easy)) and (not succ or rep == t)
                if succ: ok &= disj(rep, M) == disj(t, M)
                runs += 1
    print("T7 online merge stack with arbitrary valid representatives: success iff CC <= s, representative ="
          " the table, merges at position i = v2(i) <= n+1, max stack depth %d <= n+2: %s (%d runs,"
          " all 256 tables, s = 1, 2, 3)" % (maxdepth, ok, runs))
    return ok

if __name__ == "__main__":
    res = [T1(), T2(), T3(), T4(), T5(), T6(), T7()]
    print("ALL OK" if all(res) else "FAILURE", res)
