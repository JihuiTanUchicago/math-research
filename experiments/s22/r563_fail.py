"""Round 563: collect coprime quadric pairs with no good weight chamber (biased generator: few components, shared variables),
gather the chamber common factors h_w, and test with Groebner bases whether G1, G2 lie in (h, h') for some two of them."""
import itertools, random, sys
import sympy as sp
exec(open('r562_chamber.py').read().split('\nrng = random')[0])
rng = random.Random(int(sys.argv[1])); trials = int(sys.argv[2]); fails = good = 0
def randquad_b():
    vs = rng.sample(X, rng.randint(3, 4))
    mons = [vs[i] * vs[j] for i in range(len(vs)) for j in range(i, len(vs))]
    return sp.expand(sum(rng.choice([1, -1, 2, 3]) * m for m in rng.sample(mons, rng.randint(2, 3))))
for _ in range(trials):
    G1, G2 = randquad_b(), randquad_b()
    g = sp.gcd(G1, G2)
    if sp.Poly(g, *X).total_degree() > 0 or sp.simplify(G1 / G2).is_number: continue
    hs = set(); okc = False
    for perm in itertools.permutations(range(4)):
        w = [0] * 4
        for r, gg in enumerate(perm): w[gg] = 10 ** r + 0.37 * r
        q1, q2 = lead_basis(G1, G2, w)
        if q2 == 0: continue
        h = sp.gcd(q1, q2)
        if sp.Poly(h, *X).total_degree() == 0: okc = True; break
        hs.add(sp.factor_list(h)[1][0][0] if sp.Poly(h, *X).total_degree() == 1 else h)
    if okc: continue
    fails += 1; found = None
    for h, hp in itertools.combinations(list(hs), 2):
        Gb = sp.groebner([h, hp], *X, order='grevlex')
        if Gb.reduce(G1)[1] == 0 and Gb.reduce(G2)[1] == 0: found = (h, hp); break
    if found is None and len(hs) == 1:
        h = list(hs)[0]
        # try h with each variable
        for v in X:
            Gb = sp.groebner([h, v], *X, order='grevlex')
            if Gb.reduce(G1)[1] == 0 and Gb.reduce(G2)[1] == 0: found = (h, v); break
    good += found is not None
    print(f'FAIL pair: {G1} | {G2} ; chamber factors {hs} ; in (l1,l2): {found}', flush=True)
print(f'failing pairs {fails}, of which in an ideal of two linear forms (among tested): {good}')
