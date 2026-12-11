#!/usr/bin/env python3
"""Audit run 157 (R828; MILESTONE_B Section 656). Independent of r1788_cert.py; the linear systems are built by
rows() below (same conditions as consistent() of audit_r1772_r1773_linear.py, run 151, but kept per group).
Unknowns u[i,j,k] = coordinate k of B(e_i, e_j), i < j, B a normal form on F2^r (B(e_i, e_i) = e_i). For a directed
cycle c_0 -> c_1 -> ... -> c_(L-1) -> c_0 of points of F2^r:
  group ('A', j): B(c_j, c_(j+1)) = c_j;
  group ('I', j): f(B(c_j, e_m)) = 0 for all m and all functionals f vanishing on c_j and c_(j-1).
Modes
  pairs L [n seed]  : the author's family: c_0..c_(L-3) a basis, c_(L-2) = S1, c_(L-1) = S2 (all pairs, or n sampled)
  canon L c [n seed]: ALL configurations of L distinct nonzero points spanning dimension L - c, up to GL (greedy
                      basis in cycle order: every configuration is equivalent to exactly one); reports how many have
                      a cyclic window of L - c consecutive independent points (= the author's family up to rotation
                      when c = 2) and how many systems are consistent
  mincert L         : corank one, c_(L-1) = sum over S: the true minimum number of groups of an inconsistent
                      subsystem (exhaustive over subsets of groups by increasing size), next to a greedy-minimal one
  selftest          : independent cycles must be consistent
"""
import sys, itertools, random


def par(x):
    return bin(x).count('1') & 1


def rows(r, c):
    L = len(c)

    def var(i, j, k):
        if i > j:
            i, j = j, i
        return 1 << ((i * r + j) * r + k)

    def Bpe(p, m):
        res = []
        for k in range(r):
            mask = 0
            for i in range(r):
                if i != m and (p >> i) & 1:
                    mask ^= var(i, m, k)
            res.append((mask, (p >> m) & 1 if k == m else 0))
        return res

    G = {}
    for j in range(L):
        p, s, q = c[j], c[(j + 1) % L], c[j - 1]
        bp = [Bpe(p, m) for m in range(r)]
        g = []
        for k in range(r):
            mask, cc = 0, (p >> k) & 1
            for m in range(r):
                if (s >> m) & 1:
                    mask ^= bp[m][k][0]
                    cc ^= bp[m][k][1]
            g.append((mask, cc))
        G[('A', j)] = g
        red = []
        fb = []
        for f in range(1, 1 << r):
            if par(f & p) or par(f & q):
                continue
            h = f
            for b in red:
                h = min(h, h ^ b)
            if h:
                red.append(h)
                fb.append(f)
        g = []
        for f in fb:
            for m in range(r):
                mask, cc = 0, 0
                for k in range(r):
                    if (f >> k) & 1:
                        mask ^= bp[m][k][0]
                        cc ^= bp[m][k][1]
                g.append((mask, cc))
        G[('I', j)] = g
    return G


def solvable(rws):
    piv = {}
    for mask, c in rws:
        while mask:
            h = mask.bit_length() - 1
            if h in piv:
                pm, pc = piv[h]
                mask ^= pm
                c ^= pc
            else:
                piv[h] = (mask, c)
                break
        else:
            if c:
                return False
    return True


def cons(r, c):
    G = rows(r, c)
    return solvable([x for g in G.values() for x in g])


def rank(vs):
    red = []
    for v in vs:
        for b in red:
            v = min(v, v ^ b)
        if v:
            red.append(v)
    return len(red)


def canon(L, cdep):
    """canonical configurations with exactly cdep non-basis points"""
    r = L - cdep

    def rec(seq, k, left):
        if len(seq) == L:
            if left == 0:
                yield tuple(seq)
            return
        if L - len(seq) > left:
            yield from rec(seq + [1 << k], k + 1, left)
        if left:
            used = set(seq)
            for v in range(1, 1 << k):
                if v not in used:
                    yield from rec(seq + [v], k, left - 1)
    yield from rec([1], 1, cdep)


def main():
    a = sys.argv[1:]
    if a[0] == 'selftest':
        print('independent cycles consistent:', [cons(L, [1 << i for i in range(L)]) for L in range(3, 9)])
    elif a[0] == 'pairs':
        L = int(a[1]); D = L - 2
        cand = [S for S in range(1, 1 << D) if bin(S).count('1') >= 2]
        allp = [(x, y) for x in cand for y in cand if x != y]
        n = len(allp)
        if len(a) > 2 and int(a[2]) < n:
            allp = random.Random(int(a[3])).sample(allp, int(a[2]))
        good = sum(cons(D, [1 << i for i in range(D)] + [x, y]) for x, y in allp)
        print('pairs L = %d, d = %d: %d of %d pairs tested, consistent %d' % (L, D, len(allp), n, good), flush=True)
    elif a[0] == 'canon':
        L, cd = int(a[1]), int(a[2]); r = L - cd
        confs = list(canon(L, cd))
        n = len(confs)
        win = [c for c in confs if any(rank([c[(i + t) % L] for t in range(r)]) == r for i in range(L))]
        ws = set(win)
        nowin = [c for c in confs if c not in ws]
        test = confs
        if len(a) > 3 and int(a[3]) < n:
            rng = random.Random(int(a[4]))
            test = nowin + rng.sample(win, max(0, int(a[3]) - len(nowin)))
        good = 0
        for c in test:
            if cons(r, c):
                good += 1
                print('CONSISTENT', c)
        print('canon L = %d, r = %d: %d configurations, %d with an independent window of %d consecutive points, '
              '%d without; tested %d (all without a window are included), consistent %d'
              % (L, r, n, len(win), r, n - len(win), len(test), good), flush=True)
        if nowin:
            print('  example without window:', [bin(v)[2:] for v in nowin[0]])
    elif a[0] == 'mincert':
        L = int(a[1]); D = L - 1
        prof = {}; gprof = {}; worst = []
        for S in range(1, 1 << D):
            if bin(S).count('1') < 2:
                continue
            G = rows(D, [1 << i for i in range(D)] + [S])
            keys = sorted(G)
            keep = list(keys)
            for g in keys:
                trial = [h for h in keep if h != g]
                if not solvable([x for h in trial for x in G[h]]):
                    keep = trial
            gprof[len(keep)] = gprof.get(len(keep), 0) + 1
            m = None
            for s in range(1, len(keep) + 1):
                for sub in itertools.combinations(keys, s):
                    if not solvable([x for h in sub for x in G[h]]):
                        m = s; best = sub
                        break
                if m:
                    break
            prof[m] = prof.get(m, 0) + 1
            if m >= L - 2:
                worst.append((bin(S)[2:].zfill(D)[::-1], m, best))
        print('L = %d: greedy-minimal profile %s; true minimum profile %s' % (L, sorted(gprof.items()), sorted(prof.items())), flush=True)
        for w in worst:
            print('  S (bit i = c_i) %s minimum %d: %s' % w)


main()
