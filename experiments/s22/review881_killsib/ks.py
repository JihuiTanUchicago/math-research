import itertools, sys, random, time
sys.path.insert(0, '/tmp/revks')
from pat import matchings, support, linear_ok, connected, has_pim
from rule import tight_fast, patterns, is_pim

# Test of Lemma B-killsib: killer p with typed owner o; o's choice as prescribed by (c);
# all rank-2 off-cycle choices universal as in the restated rule; o universal unless (c) cross case fixes it;
# other typed groups existential.

def analyse(cells, d, sol):
    b, c, Sd, ty = sol['b'], sol['c'], sol['S'], sol['type']
    bs = lambda z: b[cells[z][1]]; cs = lambda z: c[cells[z][2]]
    van = lambda z: not bs(z) or not cs(z)
    def bad(z):
        p = z // 2
        if van(z): return False
        if ty[p] == 'c':
            return any(cells[u][1] == cells[z][1] and u // 2 != p and ty[u // 2] == 'b' and not van(u) for u in range(2 * d))
        if ty[p] == 'b':
            return any(cells[u][2] == cells[z][2] and u // 2 != p and ty[u // 2] == 'c' and not van(u) for u in range(2 * d))
        return False
    adm = lambda z: not van(z) and not bad(z)
    free = lambda g: ty[g] != 'R2' and adm(2 * g) and adm(2 * g + 1)
    Pset = [p for p in range(d) if ty[p] == 'R2']
    jj = {p: next(iter(Sd[p] - {p})) for p in Pset}
    owner = dict(jj)
    oncyc = {}
    for p in Pset:
        q = p; seen = []
        while q in Pset and q not in seen:
            seen.append(q); q = owner[q]
        oncyc[p] = (q == p)
    cyclen = {}
    for p in Pset:
        if oncyc[p]:
            q = owner[p]; L = 1
            while q != p: q = owner[q]; L += 1
            cyclen[p] = L
    icell = lambda p: [z for z in (2 * p, 2 * p + 1) if bs(z) == {p} or cs(z) == {p}]
    jcell = lambda p: [z for z in (2 * p, 2 * p + 1) if bs(z) == {jj[p]} or cs(z) == {jj[p]}]
    share = lambda u, v: cells[u][1] == cells[v][1] or cells[u][2] == cells[v][2]
    info = {'flags': []}
    def killer(p):
        o = owner[p]
        if ty[o] == 'R2' or oncyc[p] or not icell(p): return None
        w = icell(p)[0]
        for r in Pset:
            if r == p or owner[r] != p or oncyc[r]: continue
            for xr in jcell(r):
                if cells[w][1] == cells[xr][1] and ty[o] == 'b' and free(o):
                    if {cells[2 * o][2], cells[2 * o + 1][2]} == {cells[w][2], cells[xr][2]}: return (w, r, xr)
                if cells[w][2] == cells[xr][2] and ty[o] == 'c' and free(o):
                    if {cells[2 * o][1], cells[2 * o + 1][1]} == {cells[w][1], cells[xr][1]}: return (w, r, xr)
        return None
    forall = {}; exists = {}; ofix = {}
    kills = {}
    for p in Pset:
        both = [2 * p, 2 * p + 1]
        if oncyc[p]:
            if cyclen[p] == 2: exists[p] = both
            else:
                ic = icell(p); forall[p] = [z for z in both if z not in ic] if ic else both
            continue
        jc = jcell(p); K = killer(p)
        if K:
            w, r, xr = K; o = owner[p]; wbar = w ^ 1
            kills.setdefault(o, []).append(p)
            info['flags'].append(('killer', p))
            if not jc or jc[0] != wbar: info['flags'].append(('wbar_not_j', p))
            forall[p] = [wbar]
            ocells = [2 * o, 2 * o + 1]
            # siblings whose j-cell shares a value with wbar
            for q in Pset:
                if q == p or owner[q] != o or oncyc[q]: continue
                for xq in jcell(q):
                    if share(xq, wbar):
                        info['flags'].append(('sibshare', p, q))
                        # cross contact of o with q: o's non-vanishing cell sharing across type a value with a cell of q
                        f = 1 if ty[o] == 'b' else 2
                        cc = [u for u in ocells if not van(u) and any(cells[u][f] == cells[z][f] for z in (2 * q, 2 * q + 1))]
                        if cc:
                            info['flags'].append(('sibshare_cross', p, q))
                            if any(cells[u][f] != cells[xq][f] for u in cc): info['flags'].append(('cross_not_at_xq', p, q))
                            ofix.setdefault(o, set()).update(u for u in ocells if not share(u, xq))
                        else:
                            info['flags'].append(('sibshare_nocross', p, q))
        else:
            forall[p] = [z for z in both if z not in jc] if jc else both
    for o, L in kills.items():
        if len(L) > 1: info['flags'].append(('two_killers_same_owner', o, tuple(L)))
    typed = [g for g in range(d) if ty[g] != 'R2']
    for g in typed:
        if g in ofix:
            forall[g] = sorted(ofix[g])
            if len(forall[g]) != 1: info['flags'].append(('ofix_not_unique', g))
        elif g in kills:
            forall[g] = [z for z in (2 * g, 2 * g + 1) if adm(z)]   # (b): either cell harmless -> universal
        else:
            exists[g] = [z for z in (2 * g, 2 * g + 1) if adm(z)]
    fk = sorted(forall); ek = sorted(exists)
    allok = True; failing = []
    for fc in itertools.product(*[forall[p] for p in fk]):
        ok = any(is_pim(cells, list(fc) + list(ec)) for ec in itertools.product(*[exists[g] for g in ek]))
        if not ok: allok = False; failing.append(fc)
    # control: in (c)-cross cases, does the opposite o choice fail? (sensitivity)
    ctrl = None
    if ofix:
        ctrl = True
        for o in ofix:
            alt = dict(forall); alt[o] = [z for z in (2 * o, 2 * o + 1) if z not in ofix[o]]
            fk2 = sorted(alt)
            ok_all = all(any(is_pim(cells, list(fc) + list(ec)) for ec in itertools.product(*[exists[g] for g in ek]))
                         for fc in itertools.product(*[alt[p] for p in fk2]))
            if ok_all: ctrl = False
    info.update(allok=allok, failing=failing, ctrl=ctrl, P=Pset, owner=owner)
    return info

def run(d, mode, cap, seed, tlimit, shard=0, nsh=1):
    random.seed(seed)
    M = list(matchings(2 * d))
    pairs = itertools.product(M, M) if mode == 'all' else ((random.choice(M), random.choice(M)) for _ in range(int(mode)))
    seen = set(); st = dict(supp=0, tight_pim=0, pats=0, killer=0, sibshare=0, sib_cross=0, sib_nocross=0,
                            fail=0, fail_sib=0, two_killers=0, wbar_not_j=0, cross_not_at_xq=0, ofix_not_unique=0,
                            ctrl_oppfails=0, capped=0)
    t0 = time.time(); shown = 0; ex_shown = 0
    for ix, (mb, mc) in enumerate(pairs):
        if ix % nsh != shard: continue
        if time.time() - t0 > tlimit: st['timeout'] = 1; break
        if any(a // 2 == b2 // 2 for a, b2 in mb + mc): continue
        cells = support(d, mb, mc); key = tuple(cells)
        if key in seen: continue
        seen.add(key)
        if not linear_ok(cells) or not connected(cells): continue
        st['supp'] += 1
        if not has_pim(cells, d) or not tight_fast(cells): continue
        st['tight_pim'] += 1
        n = 0
        for sol in patterns(cells, d, cap):
            n += 1; st['pats'] += 1
            info = analyse(cells, d, sol)
            fl = [f[0] for f in info['flags']]
            if 'killer' in fl: st['killer'] += 1
            else: continue
            sib = 'sibshare' in fl
            st['sibshare'] += sib; st['sib_cross'] += 'sibshare_cross' in fl; st['sib_nocross'] += 'sibshare_nocross' in fl
            st['two_killers'] += 'two_killers_same_owner' in fl; st['wbar_not_j'] += 'wbar_not_j' in fl
            st['cross_not_at_xq'] += 'cross_not_at_xq' in fl; st['ofix_not_unique'] += 'ofix_not_unique' in fl
            if info['ctrl']: st['ctrl_oppfails'] += 1
            if sib and ex_shown < 2:
                ex_shown += 1; print('EX', cells, sol['type'], info['flags'])
            if not info['allok']:
                st['fail'] += 1; st['fail_sib'] += sib
                if shown < 6:
                    shown += 1
                    print('FAIL', cells, 'types', sol['type'], 'S', {p: sorted(v) for p, v in sol['S'].items()})
                    print('   b', {v: sorted(s) for v, s in sol['b'].items()}, 'c', {v: sorted(s) for v, s in sol['c'].items()})
                    print('   flags', info['flags'], 'failing', info['failing'][:4])
                    sys.stdout.flush()
        if n >= cap: st['capped'] += 1
    st['time'] = round(time.time() - t0)
    print(d, mode, 'cap', cap, 'shard', shard, nsh, st); sys.stdout.flush()

if __name__ == '__main__':
    a = sys.argv
    run(int(a[1]), a[2], int(a[3]), int(a[4]) if len(a) > 4 else 0, float(a[5]) if len(a) > 5 else 470,
        int(a[6]) if len(a) > 6 else 0, int(a[7]) if len(a) > 7 else 1)
