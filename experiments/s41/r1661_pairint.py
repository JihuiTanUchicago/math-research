"""Round 1661 (R702): pair integration in degree 4, exact at N = 4.
Generators (integer lifts: qt = sum a_ef x_e x_f over integers, W = sum w_e x_e):
  G1 = e(qt1 qt2 / 2)   (classical: q1 q2),        bilinear data A1, A2 alternating (a mod 2);
  G2 = e(qt W / 4),                                 data A (alternating), D = diag(w mod 2);
  G3 = e(W1 W2 / 8),                                data D1, D2 diagonal.
S(B, B2) = the symmetric 4-linear form sum over the 3 pairings of {1,2,3,4} of [B(x_i,x_j) B2(x_k,x_l) + B2(x_i,x_j) B(x_k,x_l)].
Claims checked for random data:
  (1) T_G[abcd] = S(B, B2)[abcd] for distinct a, b, c, d;
  (2) repeated-index entries of T_G (the realizable fill-in): T_G[aabc] = S(B,B2)[a,a,b,c] + S(B,B2)[b,b,a,c] + S(B,B2)[c,c,a,b] ... is
      tested against all 2^3 subset-sums of the three candidates S[aabc], S[abbc], S[abcc] (reports which sum fits), and
      T_G[aaab] against S[aaab], S[aabb], S[abbb] subset-sums; T_G[aaaa] against S[aaaa];
  (3) every generator is a function of at most two non-classical polynomials of degree <= 3 (qt mod 4 is a degree-3 non-classical
      polynomial qt/4, W/8 has degree 3), by construction."""
import itertools, math, cmath, random

N = 4

def form_of(val):
    T = {}
    for idx in itertools.product(range(N), repeat=4):
        d = 0.0
        for eps in range(16):
            y = 0
            for t in range(4):
                if eps >> t & 1: y ^= 1 << idx[t]
            d += val(y) * (1 if bin(eps).count('1') % 2 == 0 else -1)
        v = d % 1.0
        T[idx] = 1 if abs(v - 0.5) < 1e-6 else 0
    return T

def Sform(B, B2):
    S = {}
    for idx in itertools.product(range(N), repeat=4):
        v = 0
        for (i, j), (k, l) in (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))):
            v ^= B[idx[i]][idx[j]] & B2[idx[k]][idx[l]]
            v ^= B2[idx[i]][idx[j]] & B[idx[k]][idx[l]]
        S[idx] = v
    return S

def qt(y, a): return sum(c for (e, f), c in a.items() if y >> e & 1 and y >> f & 1)
def lin(y, w): return sum(w[i] for i in range(N) if y >> i & 1)

def _main():
    rng = random.Random(1661); bad1 = 0; fits = {'C': {}, 'Q': {}, 'L': {}}
    pairs = list(itertools.combinations(range(N), 2))
    for trial in range(30):
        kind = trial % 3
        a1 = {p: rng.randrange(4) for p in pairs}; a2 = {p: rng.randrange(4) for p in pairs}
        w1 = [rng.randrange(8) for _ in range(N)]; w2 = [rng.randrange(8) for _ in range(N)]
        alt = lambda a: [[(a[(min(i, j), max(i, j))] & 1) if i != j else 0 for j in range(N)] for i in range(N)]
        dia = lambda w: [[(w[i] & 1) if i == j else 0 for j in range(N)] for i in range(N)]
        if kind == 0: val = lambda y: qt(y, a1) * qt(y, a2) / 2; B, B2 = alt(a1), alt(a2)
        elif kind == 1: val = lambda y: qt(y, a1) * lin(y, w1) / 4; B, B2 = alt(a1), dia(w1)
        else: val = lambda y: lin(y, w1) * lin(y, w2) / 8; B, B2 = dia(w1), dia(w2)
        T = form_of(val); S = Sform(B, B2)
        for idx in itertools.permutations(range(N), 4):
            if T[idx] != S[idx]: bad1 += 1
        for a, b, c in itertools.permutations(range(N), 3):
            cands = [S[(a, a, b, c)], S[(a, b, b, c)], S[(a, b, c, c)]]
            for m in range(8):
                if sum(cands[i] for i in range(3) if m >> i & 1) % 2 == T[(a, a, b, c)]:
                    fits['C'][(kind, m)] = fits['C'].get((kind, m), 0) + 1
        for a, b in itertools.permutations(range(N), 2):
            cands = [S[(a, a, a, b)], S[(a, a, b, b)], S[(a, b, b, b)]]
            for m in range(8):
                if sum(cands[i] for i in range(3) if m >> i & 1) % 2 == T[(a, a, a, b)]:
                    fits['Q'][(kind, m)] = fits['Q'].get((kind, m), 0) + 1
        for a in range(N):
            for m in range(2):
                if (S[(a, a, a, a)] * m) % 2 == T[(a, a, a, a)]:
                    fits['L'][(kind, m)] = fits['L'].get((kind, m), 0) + 1
    print('(1) distinct-index mismatches T_G versus S(B, B2):', bad1)
    tot = {'C': 10 * 24, 'Q': 10 * 12, 'L': 10 * 4}
    for key in ('C', 'Q', 'L'):
        for kind in range(3):
            full = [m for m in range(8 if key != 'L' else 2) if fits[key].get((kind, m), 0) == tot[key]]
            print('(2) entry type', key, 'generator G%d' % (kind + 1), 'subset sums of candidates that always fit:', full)

if __name__ == '__main__':
    _main()
