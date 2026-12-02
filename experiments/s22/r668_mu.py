# Round 668: exact certified substitution invariant mu on small cell graphs (value degree <= 2, linear).
# Q(Z) <= mu(Z) over every field, where
#   mu(empty) = 0,
#   mu(Z) = 1 + max_{x in Z} min_{pairs {f,g}} muhat(Z - x - N_f(x) - N_g(x)),
#   muhat(W) = max(mu(W), max over values v of muhat(W - cells(v)))   (value deletions),
# because a patterned decomposition of <r> has a covering cell x for index 1, killing x's f- and g-values maps
# <r> to <r-1> on a value-deletion of Z - cells(x_f) - cells(x_g).
import sys, itertools, functools, random, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from r644_sat import build, opt, sat

def make(V, E):
    n = len(V); nb = [dict() for _ in range(n)]
    for u, v, c in E: nb[u][c] = v; nb[v][c] = u
    return n, nb

def solver(n, nb):
    full = (1 << n) - 1
    def nbr(x, mask): return {c: y for c, y in nb[x].items() if mask >> y & 1}
    @functools.lru_cache(None)
    def nuind(mask):
        cells = [x for x in range(n) if mask >> x & 1]; best = 0
        # branch-free brute force over independent sets (small n)
        def rec(i, I, Imask):
            nonlocal best
            if len(I) + (len(cells) - i) <= best: return
            if i == len(cells):
                for z in cells:
                    if not Imask >> z & 1:
                        N = nbr(z, mask)
                        if len(N) == 3 and all(Imask >> y & 1 for y in N.values()): return
                best = max(best, len(I)); return
            x = cells[i]
            if not any(Imask >> y & 1 for y in nbr(x, mask).values()):
                rec(i + 1, I + [x], Imask | 1 << x)
            rec(i + 1, I, Imask)
        rec(0, [], 0); return best
    @functools.lru_cache(None)
    def mu(mask):
        if mask == 0: return 0
        worst = 0
        for x in range(n):
            if not mask >> x & 1: continue
            N = nbr(x, mask); best = None
            for f, g in itertools.combinations((1, 2, 3), 2):
                d = 1 << x
                for c in (f, g):
                    if c in N: d |= 1 << N[c]
                v = muhat(mask & ~d); best = v if best is None else min(best, v)
            worst = max(worst, best)
        return 1 + worst
    @functools.lru_cache(None)
    def muhat(mask):
        if mask == 0: return 0
        best = mu(mask)
        for x in range(n):
            if not mask >> x & 1: continue
            N = nbr(x, mask)
            best = max(best, muhat(mask & ~(1 << x)) if len(N) < 3 else 0)  # private value of x
            for c, y in N.items():
                if y > x: best = max(best, muhat(mask & ~(1 << x) & ~(1 << y)))
        return best
    return full, nuind, mu, muhat

if __name__ == '__main__':
    # one-clause R136 gadget
    V, E = build(3, [(1, 2, 3)]); n, nb = make(V, E); full, nuind, mu, muhat = solver(n, nb)
    print('one-clause gadget: cells', n, 'nu_ind', nuind(full), 'mu', mu(full), flush=True)
    # claw
    Vc = list(range(4)); Ec = [(0, 1, 1), (0, 2, 2), (0, 3, 3)]; n2, nb2 = make(Vc, Ec); f2, nu2, mu2, _ = solver(n2, nb2)
    print('claw: nu_ind', nu2(f2), 'mu', mu2(f2))
    # triangle (W) and C5
    for name, Ex in [('W', [(0, 1, 1), (1, 2, 2), (2, 0, 3)]), ('C5', [(0, 1, 1), (1, 2, 2), (2, 3, 1), (3, 4, 2), (4, 0, 3)])]:
        k = max(max(u, v) for u, v, _ in Ex) + 1; nn, nbb = make(list(range(k)), Ex); ff, nuu, muu, _ = solver(nn, nbb)
        print(name, 'nu_ind', nuu(ff), 'mu', muu(ff))
