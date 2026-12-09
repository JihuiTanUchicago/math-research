"""Round 1644 (R685): R679 for k-linear forms, exact check for k = 4 (and k = 3 as control).
bias(T; S) = E_(x_1..x_(k-1) in F2^S) 1[T(x_1, ..., x_(k-1), .) vanishes on F2^S] = E_(x_1..x_(k-2)) 2^(-rank M),
M[c][b] = T(x_1, ..., x_(k-2), e_b, e_c) restricted to S. Claim: E_S bias(T; S) <= bias(T)^(a^k),
a = log2(1/(1 - q/(2k))), S q-random. Also the one-mode lemma for the last mode with q1 = q, exact.
Full enumeration over S and over the inputs; N = 3, 4; random 4-linear forms of several densities and the diagonal."""
import itertools, math, random

def rank_rows(rows):
    basis = []
    for v in rows:
        for b in basis: v = min(v, v ^ b)
        if v: basis.append(v)
    return len(basis)

def bias(T, k, S, last=None):
    S = list(S); L = list(S) if last is None else list(last)
    if not S or not L: return 1.0
    m = len(S); tot = 0.0; cnt = 0
    for xs in itertools.product(range(1 << m), repeat=k - 2):
        rows = []
        for c in L:
            v = 0
            for j, b in enumerate(S):
                s = 0
                for idx in itertools.product(*[[S[t] for t in range(m) if x >> t & 1] for x in xs]):
                    s ^= T[idx + (b, c)]
                if s: v |= 1 << j
            rows.append(v)
        tot += 2.0 ** (-rank_rows(rows)); cnt += 1
    return tot / cnt

def rand_form(N, k, d, rng):
    return {idx: (1 if rng.random() < d else 0) for idx in itertools.product(range(N), repeat=k)}

def _main():
    rng = random.Random(1644); badT = badO = 0; nT = 0; worst = 9e9
    for k in (3, 4):
        for N in (3, 4):
            forms = [rand_form(N, k, d, rng) for d in (0.1, 0.25, 0.5) for _ in range(2)]
            forms.append({idx: (1 if len(set(idx)) == 1 else 0) for idx in itertools.product(range(N), repeat=k)})
            for T in forms:
                full = list(range(N)); b0 = bias(T, k, full)
                if b0 >= 1: continue
                sb = {S: bias(T, k, S) for s in range(N + 1) for S in itertools.combinations(full, s)}
                for q in (0.4, 0.8, 1.0):
                    a = -math.log2(1 - q / (2 * k))
                    E = sum(q ** len(S) * (1 - q) ** (N - len(S)) * v for S, v in sb.items())
                    nT += 1
                    if E > b0 ** (a ** k) + 1e-12: badT += 1
                    if E < 1: worst = min(worst, math.log2(E) / (a ** k * math.log2(b0)))
                    a1 = -math.log2(1 - q / 2)
                    EO = sum(q ** len(W) * (1 - q) ** (N - len(W)) * bias(T, k, full, W) for s in range(N + 1) for W in itertools.combinations(full, s))
                    if EO > b0 ** a1 + 1e-12: badO += 1
    print('theorem cases', nT, 'failures', badT, 'min slack ratio %.1f' % worst, '; one-mode lemma failures', badO)

if __name__ == '__main__':
    _main()
