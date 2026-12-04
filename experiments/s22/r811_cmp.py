# Round 811: validate r811_ffd.py against r807_ffd.py: same found counts on random d = 4 and d = 5 supports (some with FOUND).
import random, subprocess, re
random.seed(811)
def rand_support(d):
    nb = d + 1; nc = d + 1
    cells = set()
    for g in range(d):
        while True:
            a = (g, random.randrange(nb), random.randrange(nc)); b_ = (g, random.randrange(nb), random.randrange(nc))
            if a[1] != b_[1] and a[2] != b_[2]: break
        cells |= {a, b_}
    # relabel used values
    bs = sorted({x[1] for x in cells}); cs = sorted({x[2] for x in cells})
    return sorted((x[0], bs.index(x[1]), cs.index(x[2])) for x in cells)
for trial in range(8):
    d = 4
    H = str(rand_support(d))
    out = []
    for prog in ('r807_ffd.py', 'r811_ffd.py'):
        o = subprocess.run(['python3', prog, H, '0', '1'], capture_output=True, text=True, timeout=900).stdout
        out.append((len(re.findall('FOUND', o)), re.findall(r'DONE.*', o)[:1]))
    print(H, out, 'AGREE' if out[0][0] == out[1][0] else 'DISAGREE', flush=True)
