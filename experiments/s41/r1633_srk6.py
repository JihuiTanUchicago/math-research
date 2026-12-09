"""Round 1633 (R674): C1480 at N = 6 with the fast exact slice rank of r1632 (srk_fast).
Forms: random of densities 0.05, 0.1, 0.2, 0.4 and the diagonal form. For every coordinate set S (64 sets) srk(T_S)
is computed exactly; chat(q) = -log2 E_q 2^(-srk(T_S)) / (q^3 srk(T)) for q = 1/2, 1/3.
Exact check: the full-form srk agrees with min over the identity srk(T) <= srk(T_S) + 3 (6 - abs S) (0 violations)
and srk(diagonal) = 6."""
import random, itertools, math, sys, time
sys.path.insert(0, '.')
from r1632_srk5 import srk_fast, restrict, rand_form

def _main():
    rng = random.Random(1633); n = 6
    forms = [(str(d), rand_form(n, d, rng)) for d in (0.05, 0.1, 0.2, 0.4)]
    forms.append(('diag', [[[1 if a == b == c else 0 for c in range(n)] for b in range(n)] for a in range(n)]))
    worst = {0.5: 9e9, 1 / 3: 9e9}; viol = 0
    for name, T in forms:
        t0 = time.time()
        sr = {}
        for k in range(n + 1):
            for S in itertools.combinations(range(n), k):
                sr[S] = srk_fast(restrict(T, S), k) if k else 0
        s = sr[tuple(range(n))]
        for S, v in sr.items():
            if s > v + 3 * (n - len(S)): viol += 1
        if s == 0: continue
        ch = {}
        for q in (0.5, 1 / 3):
            E = sum(q ** len(S) * (1 - q) ** (n - len(S)) * 2.0 ** (-v) for S, v in sr.items())
            ch[q] = -math.log2(E) / (q ** 3 * s); worst[q] = min(worst[q], ch[q])
        print('form', name, 'srk', s, 'chat(1/2) %.3f chat(1/3) %.3f' % (ch[0.5], ch[1 / 3]), 'time %.0f s' % (time.time() - t0), flush=True)
    print('identity violations', viol)
    print('min chat at N = 6: q=1/2 %.3f q=1/3 %.3f' % (worst[0.5], worst[1 / 3]))

if __name__ == '__main__':
    _main()
