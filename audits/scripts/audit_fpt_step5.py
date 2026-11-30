# Second AI audit, checklist item 6: proofs/FPT_STEP5_EXTENSION.md, Lemmas X1 to X3
# and the extension loop of the algorithm.  Written independently of the author's
# test.  Run: python3 audits/scripts/audit_fpt_step5.py
import random, itertools, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_fpt_step3_4alt import mul, contr, vec, rank_rows, support_rows, rank2, span_basis, quart, Jmap, apply_lin

def solve(cols, target):
    # one solution x (bitmask over columns) of sum x_i cols[i] = target, and nullity; None if unsolvable
    piv = {}; nullity = 0
    for idx, v in enumerate(cols):
        comb = 1 << idx
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h][0]; comb ^= piv[h][1]
            else:
                piv[h] = (v, comb); break
        if v == 0:
            nullity += 1
    x = 0; v = target
    while v:
        h = v.bit_length() - 1
        if h not in piv:
            return None, nullity
        v ^= piv[h][0]; x ^= piv[h][1]
    return x, nullity

def run(seed, trials, n, dX, m, errrank):
    rnd = random.Random(seed)
    dO = n - dX
    Xm = (1 << dX) - 1; Om = ((1 << n) - 1) ^ Xm
    q2 = [(1 << i) | (1 << j) for i in range(n) for j in range(i + 1, n)]
    mon3 = [a | b | c for a, b, c in itertools.combinations([1 << i for i in range(n)], 3)]
    idx3 = {mm: i for i, mm in enumerate(mon3)}
    def enc(P):
        v = 0
        for mm in P:
            v |= 1 << idx3[mm]
        return v
    x3mask = 0
    for mm in mon3:
        if mm & Om == 0:
            x3mask |= 1 << idx3[mm]
    stats = dict(hyp=0, hyp_ok=0, nohyp=0, nohyp_unique_right=0, nohyp_unique_wrong=0, nohyp_notunique=0, nohyp_nosol=0)
    for _ in range(trials):
        G = [set(rnd.sample(q2, rnd.randint(3, 9))) for _ in range(m)]
        E = []
        for j in range(m):
            e = set()
            for _r in range(errrank // 2):
                e ^= mul(vec(rnd.randrange(1, 1 << n)), vec(rnd.randrange(1, 1 << n)))
            E.append(e)
        M = [[0] * m for _ in range(m)]
        while not any(any(r) for r in M):
            for j in range(m):
                for k in range(j + 1, m):
                    M[j][k] = M[k][j] = rnd.randint(0, 1)
        F = [G[j] ^ E[j] for j in range(m)]
        Q = quart(F, M)
        rk = [rank2(E[j], n) for j in range(m)]
        S = [span_basis(support_rows(E[j], n)) for j in range(m)]
        inj_S = all(rank_rows([s & Xm for s in S[j]]) == len(S[j]) for j in range(m))
        # hypothesis of X1 on the SUM (alternative step 4) -- recorded, not required
        cols = []
        for j in range(m):
            for i in range(n):
                l = [0] * m; l[j] = 1 << i
                cols.append(enc(Jmap(F, E, M, l)))
        rJ = rank_rows(cols)
        J_inj = (rJ == sum(rk))
        pi_inj_imJ = (rank_rows([c & x3mask for c in cols]) == rJ)
        hyp = inj_S and J_inj and pi_inj_imJ
        # ---- what the algorithm sees: pi (coordinates), G, M, Q, and the guessed e_j
        e = [{mm for mm in E[j] if mm & Om == 0} for j in range(m)]
        GX = [{mm for mm in G[j] if mm & Om == 0} for j in range(m)]
        FX = [GX[j] ^ e[j] for j in range(m)]
        if inj_S:
            # X1: rank e_j = rank E_j ; (4,0) identity of X2
            assert all(rank2(e[j], n) == rk[j] for j in range(m)), 'X1 rank'
            assert quart(FX, M) == {mm for mm in Q if mm & Om == 0}, '(4,0) identity'
        # J_X on (X^*)^m
        colsX = []
        for j in range(m):
            for i in range(dX):
                l = [0] * m; l[j] = 1 << i
                colsX.append(enc(Jmap(FX, e, M, l)))
        need_null = sum(dX - rank2(e[j], n) for j in range(m))   # nullity when J_X is injective on (+) T_j^*
        ok = True; unique = True; ls = []
        for k in range(dO):
            ok_bit = 1 << (dX + k)
            Qk = {mm ^ ok_bit for mm in Q if mm & Om == ok_bit}
            b = set(Qk)
            g = [{mm ^ ok_bit for mm in G[j] if mm & Om == ok_bit} for j in range(m)]
            for i in range(m):
                for j in range(m):
                    if M[i][j]:
                        b ^= mul(FX[i], g[j])
            x, nul = solve(colsX, enc(b))
            if x is None:
                ok = False; break
            if nul != need_null:
                unique = False
            ls.append(x)
        rebuilt = None
        if ok and unique:
            rebuilt = []
            for j in range(m):
                gimg = []
                for i in range(n):
                    v = 1 << i
                    if i < dX:
                        for k in range(dO):
                            if ls[k] >> (j * dX + i) & 1:
                                v |= 1 << (dX + k)
                    gimg.append(v)
                rebuilt.append(apply_lin(gimg, e[j]))
        if hyp:
            stats['hyp'] += 1
            assert ok, 'X2: planted solution must solve the systems'
            assert unique, 'X3: uniqueness fails under the hypotheses'
            assert rebuilt == E, 'X1: rebuilt errors differ from planted'
            stats['hyp_ok'] += 1
        else:
            stats['nohyp'] += 1
            if not ok:
                # if pi is injective on the S_j the planted l^k is a solution (X2 needs only that)
                assert not inj_S, 'X2 fails with pi injective on supports'
                stats['nohyp_nosol'] += 1
            elif not unique:
                stats['nohyp_notunique'] += 1
            elif rebuilt == E:
                stats['nohyp_unique_right'] += 1
            else:
                stats['nohyp_unique_wrong'] += 1
                assert not inj_S, 'unique but wrong although pi is injective on supports'
    print('n=%d dimX=%d m=%d err rank<=%d, %d instances: hypotheses (pi inj on S_j, J inj, Lambda^3 pi inj on im J) hold in %d, '
          'all of them: unique solution = planted (%d). Without hypotheses %d: no solution %d, not unique %d, unique and right %d, unique and wrong %d'
          % (n, dX, m, errrank, trials, stats['hyp'], stats['hyp_ok'], stats['nohyp'], stats['nohyp_nosol'],
             stats['nohyp_notunique'], stats['nohyp_unique_right'], stats['nohyp_unique_wrong']))

if __name__ == '__main__':
    run(1, 150, 9, 6, 3, 2)
    run(2, 150, 10, 7, 4, 2)
    run(3, 80, 10, 8, 3, 4)
    run(4, 80, 11, 8, 2, 4)
    # (log2 n)^k <= n + k^(2k) + 16^k
    import math
    for k in range(1, 9):
        for L in list(range(1, 400)) + [1000, 5000]:
            assert L ** k <= 2 ** L + k ** (2 * k) + 16 ** k
    print('inequality (log2 n)^k <= n + k^(2k) + 16^k: OK for k <= 8, log2 n in 1..399, 1000, 5000')
    print('ALL CHECKS PASSED')
