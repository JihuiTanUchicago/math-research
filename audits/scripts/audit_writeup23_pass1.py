"""Audit run 214, second unit (write-up Section 23; R716, R717, R720). Pure standard library, new code.
Part A  R720: J4 (1 iff the four indices are distinct) equals over F2 the sum of the 10 products of block forms
        over the set partitions of {1,2,3,4} with blocks of size <= 2 (N = 5, 6, all N^4 entries); the other 5
        partitions have even Moebius coefficient; C(w, 4) mod 2 = bit 2 of w for w < 4096.
Part B  R716, R717 on normal forms M_x z = x o z + A(x, z), A alternating bilinear with values in F2^d:
        rank dominance #{x : rank M_x <= t} <= sum_(j<=t) C(d, j) for all t, linear independence of the rank-one
        fibres, and the Abel consequence sum_x 2^(d - rank M_x) <= 3^d; all 512 forms at d = 3, random forms at
        d = 4, 5, 6, 7 plus a hostile family (A with few nonzero values).
"""
import itertools, math, random

def set_partitions(s):
    if not s: yield []; return
    first, rest = s[0], s[1:]
    for p in set_partitions(rest):
        yield [[first]] + p
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]

def partA():
    parts = list(set_partitions([0, 1, 2, 3]))
    small = [p for p in parts if max(len(b) for b in p) <= 2]
    odd = [p for p in parts if all(((-1) ** (len(b) - 1) * math.factorial(len(b) - 1)) % 2 for b in p)]
    assert len(parts) == 15 and len(small) == 10 and sorted(map(str, small)) == sorted(map(str, odd))
    for N in (5, 6):
        bad = 0
        for idx in itertools.product(range(N), repeat=4):
            j4 = 1 if len(set(idx)) == 4 else 0
            v = 0
            for p in small:
                if all(len({idx[i] for i in b}) == 1 for b in p): v ^= 1
            bad += (v != j4)
        print('  Part A: N = %d, %d entries, mismatches %d (10 of 15 partitions)' % (N, N ** 4, bad))
        assert bad == 0
    assert all((math.comb(w, 4) & 1) == (w >> 2 & 1) for w in range(4096))
    print('  Part A: C(w,4) mod 2 = bit 2 of w for all w < 4096')

def rank(rows):
    r = 0; rows = list(rows)
    while rows:
        p = rows.pop()
        if p:
            r += 1; low = p & -p
            rows = [x ^ p if x & low else x for x in rows]
    return r

def check_form(d, A):
    """A[(i, j)] for i < j: value in F2^d (bitmask). Returns (dominance ok, R1 independent, sum 2^(d-r) <= 3^d, |R1|)."""
    cnt = [0] * (d + 1); R1 = []; tot = 0
    for x in range(1 << d):
        cols = []
        for j in range(d):
            c = (1 << j) if x >> j & 1 else 0
            for i in range(d):
                if i != j and x >> i & 1: c ^= A[(min(i, j), max(i, j))]
            cols.append(c)
        r = rank(cols); cnt[r] += 1; tot += 1 << (d - r)
        if r == 1: R1.append(x)
        # normal form sanity: M_x x = x
        mx = 0
        for j in range(d):
            if x >> j & 1: mx ^= cols[j]
        assert mx == x
    dom = all(sum(cnt[:t + 1]) <= sum(math.comb(d, j) for j in range(t + 1)) for t in range(d + 1))
    return dom, rank(R1) == len(R1), tot <= 3 ** d, len(R1)

def partB():
    rng = random.Random(2140)
    d = 3; pairs = list(itertools.combinations(range(d), 2)); res = [0, 0, 0]; mx = 0
    for code in range(1 << 9):
        A = {pr: code >> (3 * t) & 7 for t, pr in enumerate(pairs)}
        a, b, c, n1 = check_form(d, A); res[0] += a; res[1] += b; res[2] += c; mx = max(mx, n1)
    print('  Part B: d = 3, all 512 forms: dominance %d, R1 independent %d, |Z| <= 27 %d, max |R1| = %d' % (res[0], res[1], res[2], mx))
    assert res == [512, 512, 512]
    for d, trials in ((4, 4000), (5, 1500), (6, 400), (7, 100)):
        pairs = list(itertools.combinations(range(d), 2)); res = [0, 0, 0]; mx = 0
        for tr in range(trials):
            if tr % 2 == 0: A = {pr: rng.randrange(1 << d) for pr in pairs}
            else:
                vals = [0] + [rng.randrange(1 << d) for _ in range(2)]
                A = {pr: rng.choice(vals) for pr in pairs}
            a, b, c, n1 = check_form(d, A); res[0] += a; res[1] += b; res[2] += c; mx = max(mx, n1)
        print('  Part B: d = %d, %d forms (half dense, half with at most two nonzero values): dominance %d, R1 independent %d, |Z| <= 3^d %d, max |R1| = %d'
              % (d, trials, res[0], res[1], res[2], mx))
        assert res == [trials] * 3

if __name__ == '__main__':
    partA(); partB()
