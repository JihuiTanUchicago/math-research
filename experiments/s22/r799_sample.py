# Round 799: sample distinct tight connected d = 4 supports with nu_ind = 2 (as in the CEGAR generator), print them.
import sys
sys.argv = ['x', '4', sys.argv[1], '0', sys.argv[2]]
want = int(sys.argv[4])
exec(open('r759_patK.py').read().split('st = Counter()')[0])
seen = set(); out = []
while len(out) < want:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    key = tuple(sorted(H))
    if key in seen or not connected(H) or not tight_lp(H): continue
    seen.add(key)
    if nu_ind(H) != d - 2: continue
    out.append(H); print(H, len(set(x[1] for x in H)), len(set(x[2] for x in H)), flush=True)
