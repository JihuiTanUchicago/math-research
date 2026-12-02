# Round 694: rigorous (any field) non-fullness certificates for the 19 d = 3 all-pairs obstructions via the hybrid
# bound of round 669 (substitution + slice covering + split + Q(claw) = 2).
import ast, itertools
import r669_hybrid as Hy
from r668_mu import make
lines = [l for l in open('r694_d3.txt') if l.startswith('[(')]
ok = 0
for l in lines:
    H = ast.literal_eval(l.strip())
    E = []
    for i, j in itertools.combinations(range(len(H)), 2):
        for f in range(3):
            if H[i][f] == H[j][f]: E.append((i, j, f + 1))
    n, nb = make(list(range(len(H))), E)
    full, nuind, bound, tau = Hy.hybrid(n, nb)
    b = bound(full); ok += (b <= 2)
    print(H, 'nu_ind', nuind(full), 'hybrid bound', b, 'tau', tau(full))
print('certified Q <= 2 (non-full) for', ok, 'of', len(lines))
