# Round 1091: decide existence of a size-R witness. If R > (n+1)/2, no x_i, y_j is a unit (unit lemma), so only
# non-unit pairs are searched (exhaustive). For fields (one factor) every nonzero element is a unit and we normalise
# x_1 = y_1 = 1 (scaling by units preserves the criterion).
import sys, time
from r1091_etale import build, ok
def exists(ks, R):
    n, N, M, unit = build(ks)
    if R > (n + 1) // 2:
        pairs = [(x, y) for x in range(1, N) for y in range(1, N) if M[x][y] and not unit[x] and not unit[y]]
        start = []
    else:
        assert len(ks) == 1
        pairs = [(x, y) for x in range(1, N) for y in range(1, N) if M[x][y]]
        start = [(1, 1)]
    def rec(cur, s):
        if len(cur) == R: return list(cur)
        for i in range(s, len(pairs)):
            p = pairs[i]
            if p in cur: continue
            cur.append(p)
            if ok(M, cur):
                w = rec(cur, i + 1)
                if w: return w
            cur.pop()
        return None
    return n, len(pairs), rec(list(start), 0)
ks = [int(a) for a in sys.argv[1].split(',')]; R = int(sys.argv[2])
t0 = time.time(); n, np_, w = exists(ks, R)
print(f"A = {' x '.join('F_2^'+str(k) for k in ks)}: n = {n}, size-{R} witness exists: {w is not None} ({np_} candidate pairs, {time.time()-t0:.1f}s) {w if w else ''}", flush=True)
