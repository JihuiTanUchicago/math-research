# Round 1117: brute-force check of the halving reduction (pequalnp L115544/L115547 logic) on v = 6, k = 3, S = {0,1,2}.
# For a monotone B and arbitrary f0, f1 with CLIQUE = (B ? f1 : f0) on all graphs:
#  Case A (exists k-free h inside S with B(h) = 1): with S-touching pairs fixed to h, f1 AND B = CLIQUE on V \ S.
#  Case B (otherwise): with pairs not inside S fixed to 0, f0 OR B = CLIQUE on S.
import itertools, random
v, k = 6, 3; S = {0, 1, 2}
P = list(itertools.combinations(range(v), 2)); idx = {p: i for i, p in enumerate(P)}
def clique(x):
    return any(all(x[idx[(a, b)]] for a, b in itertools.combinations(T, 2)) for T in itertools.combinations(range(v), k))
G = list(itertools.product((0, 1), repeat=len(P)))
CL = {g: clique(g) for g in G}
def random_monotone(rnd):
    # B = OR of a few random ANDs of edge sets (monotone)
    terms = [rnd.sample(range(len(P)), rnd.randint(1, 5)) for _ in range(rnd.randint(1, 6))]
    return lambda x: any(all(x[i] for i in t) for t in terms)
rnd = random.Random(1); fails = 0; caseA = caseB = 0
for trial in range(300):
    B = random_monotone(rnd)
    f1 = {g: (CL[g] if B(g) else rnd.random() < 0.5) for g in G}
    f0 = {g: (CL[g] if not B(g) else rnd.random() < 0.5) for g in G}
    inside = [g for g in G if all(g[idx[p]] == 0 for p in P if not (p[0] in S and p[1] in S))]
    hs = [g for g in inside if not CL[g] and B(g)]
    if hs:
        caseA += 1; h = hs[0]
        touch = [i for i, p in enumerate(P) if p[0] in S or p[1] in S]
        for g in G:
            if any(g[i] != h[i] for i in touch): continue
            out = f1[g] and B(g)
            want = any(all(g[idx[(a, b)]] for a, b in itertools.combinations(T, 2)) for T in itertools.combinations(sorted(set(range(v)) - S), k))
            if out != want: fails += 1
    else:
        caseB += 1
        for g in inside:
            out = f0[g] or B(g)
            if out != CL[g]: fails += 1
print(f"trials=300 caseA={caseA} caseB={caseB} failures={fails}")
open('r1117_out.txt', 'w').write(f"trials=300 caseA={caseA} caseB={caseB} failures={fails}\n")
