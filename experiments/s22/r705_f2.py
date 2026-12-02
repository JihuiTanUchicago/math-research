# Round 705: F2 fullness (Q >= 4 by SAT) of the d = 4 obstructions of r705_d4.txt, incremental output.
import ast, sys
from r698_pure import model
L = [ast.literal_eval(l) for l in open('r705_d4.txt').read().splitlines()[2:]]
a, b = int(sys.argv[1]), int(sys.argv[2]); nf = 0
for i in range(a, min(b, len(L))):
    H = L[i]; f = model([4, 1 + max(x[1] for x in H), 1 + max(x[2] for x in H)], H, 4) is not None
    nf += f; print(i, 'full' if f else 'not full', flush=True)
print('DONE', a, b, 'full', nf)
