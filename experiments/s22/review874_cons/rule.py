import itertools, sys, random, time
import numpy as np
from pysat.solvers import Glucose4
from pysat.card import CardEnc, EncType
sys.path.insert(0, '/tmp/revcons')
from pat import matchings, support, linear_ok, connected, has_pim

def tight_fast(cells):
    vals = [sorted(set(c[f] for c in cells)) for f in range(3)]
    idx = {}; n = 0
    for f in range(3):
        for v in vals[f]: idx[(f, v)] = n; n += 1
    M = np.zeros((len(cells), n))
    for r, c in enumerate(cells):
        for f in range(3): M[r, idx[(f, c[f])]] = 1
    rk = np.linalg.matrix_rank(M)
    for f in range(3):
        for v, w in itertools.combinations(vals[f], 2):
            e = np.zeros(n); e[idx[(f, v)]] = 1; e[idx[(f, w)]] = -1
            if np.linalg.matrix_rank(np.vstack([M, e])) == rk: return False
    return True

def encode(cells, d):
    cnt = [0]
    def new(): cnt[0] += 1; return cnt[0]
    bv = sorted(set(c[1] for c in cells)); cv = sorted(set(c[2] for c in cells))
    B = {(v, k): new() for v in bv for k in range(d)}
    C = {(v, k): new() for v in cv for k in range(d)}
    I = {(p, k): new() for p in range(d) for k in range(d)}
    S = {(p, k): new() for p in range(d) for k in range(d)}
    R2 = {p: new() for p in range(d)}; TB = {p: new() for p in range(d)}
    P = {}; cl = []
    for i, c in enumerate(cells):
        for k in range(d):
            for l in range(d):
                v = new(); P[(i, k, l)] = v
                cl += [[-v, B[(c[1], k)]], [-v, C[(c[2], l)]], [v, -B[(c[1], k)], -C[(c[2], l)]]]
    def card(lits, kind, bound):
        enc = getattr(CardEnc, kind)(lits=lits, bound=bound, top_id=cnt[0], encoding=EncType.seqcounter)
        cnt[0] = max(cnt[0], enc.nv); return enc.clauses
    for p in range(d):
        cl += card([I[(p, k)] for k in range(d)], 'equals', 1)
        for k in range(d): cl.append([-I[(p, k)], S[(p, k)]])
        cl += card([S[(p, k)] for k in range(d)], 'atmost', 2)
        for k, l in itertools.combinations(range(d), 2):
            cl.append([R2[p], -S[(p, k)], -S[(p, l)]])
        aux = []
        for k, l in itertools.combinations(range(d), 2):
            a = new(); aux.append(a); cl += [[-a, S[(p, k)]], [-a, S[(p, l)]]]
        cl.append([-R2[p]] + aux)
        x, y = 2 * p, 2 * p + 1
        for k in range(d):
            for z in (x, y):
                cl.append([-R2[p], S[(p, k)], -B[(cells[z][1], k)]])
                cl.append([-R2[p], S[(p, k)], -C[(cells[z][2], k)]])
                cl.append([R2[p], -TB[p], S[(p, k)], -B[(cells[z][1], k)]])
                cl.append([R2[p], TB[p], S[(p, k)], -C[(cells[z][2], k)]])
            cl.append([-S[(p, k)], P[(x, k, k)], P[(y, k, k)]])
            for l in range(d):
                if k != l:
                    cl += [[-P[(x, k, l)], P[(y, k, l)]], [P[(x, k, l)], -P[(y, k, l)]]]
        # TB only meaningful for typed groups: fix TB=0 for rank-2 to avoid duplicate patterns
        cl.append([-R2[p], -TB[p]])
    for k in range(d):
        cl += card([I[(p, k)] for p in range(d)], 'atmost', 1)
    for p in range(d): cl.append([I[(p, p)]])   # symmetry: i_p = p
    proj = list(B.values()) + list(C.values()) + list(S.values()) + list(R2.values()) + list(TB.values())
    return cl, proj, (bv, cv, B, C, S, R2, TB)

def decode(ms, d, maps):
    bv, cv, B, C, S, R2, TB = maps
    return {'b': {v: frozenset(k for k in range(d) if B[(v, k)] in ms) for v in bv},
            'c': {v: frozenset(k for k in range(d) if C[(v, k)] in ms) for v in cv},
            'S': {p: frozenset(k for k in range(d) if S[(p, k)] in ms) for p in range(d)},
            'type': {p: ('R2' if R2[p] in ms else ('b' if TB[p] in ms else 'c')) for p in range(d)}}

def patterns(cells, d, cap):
    cl, proj, maps = encode(cells, d)
    s = Glucose4(bootstrap_with=cl); n = 0
    while n < cap and s.solve():
        m = s.get_model(); ms = set(l for l in m if l > 0)
        yield decode(ms, d, maps); n += 1
        s.add_clause([-v if v in ms else v for v in proj])
    s.delete()

def is_pim(cells, picks):
    S = [cells[z] for z in picks]
    if len(set(c[1] for c in S)) < len(S) or len(set(c[2] for c in S)) < len(S): return False
    cb = set(c[1] for c in S); cc = set(c[2] for c in S); ps = set(picks)
    for z, c in enumerate(cells):
        if z not in ps and c[1] in cb and c[2] in cc: return False
    return True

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
    owner = {p: jj[p] for p in Pset}  # i_q = q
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
    def icell(p):
        L = [z for z in (2 * p, 2 * p + 1) if bs(z) == {p} or cs(z) == {p}]
        return L
    def jcell(p):
        L = [z for z in (2 * p, 2 * p + 1) if bs(z) == {jj[p]} or cs(z) == {jj[p]}]
        return L
    info = {'flags': []}
    for p in Pset:
        if len(icell(p)) > 1 or len(jcell(p)) > 1 or (icell(p) and jcell(p) and icell(p)[0] == jcell(p)[0]):
            info['flags'].append(('S3viol', p))
    def killer(p):
        o = owner[p]
        if ty[o] == 'R2' or oncyc[p]: return False
        if not icell(p): return False
        w = icell(p)[0]
        for r in Pset:
            if r == p or owner[r] != p or oncyc[r]: continue
            for xr in jcell(r):
                if cells[w][1] == cells[xr][1] and ty[o] == 'b' and free(o):
                    if {cells[2 * o][2], cells[2 * o + 1][2]} == {cells[w][2], cells[xr][2]}: return True
                if cells[w][2] == cells[xr][2] and ty[o] == 'c' and free(o):
                    if {cells[2 * o][1], cells[2 * o + 1][1]} == {cells[w][1], cells[xr][1]}: return True
        return False
    forall = {}; exists = {}
    for p in Pset:
        both = [2 * p, 2 * p + 1]
        if oncyc[p]:
            if cyclen[p] == 2: exists[p] = both
            else:
                ic = icell(p)
                forall[p] = [z for z in both if z not in ic] if ic else both
        else:
            jc = jcell(p)
            if killer(p):
                info['flags'].append(('killer', p))
                if not jc: info['flags'].append(('killer_no_j', p)); forall[p] = both
                else: forall[p] = jc
            else:
                forall[p] = [z for z in both if z not in jc] if jc else both
    typed = [g for g in range(d) if ty[g] != 'R2']
    for g in typed:
        exists[g] = [z for z in (2 * g, 2 * g + 1) if adm(z)]
        if not exists[g]: info['flags'].append(('noadm', g))
    fk = sorted(forall); ek = sorted(exists)
    allok = True; anyok = False; failing = []
    for fc in itertools.product(*[forall[p] for p in fk]):
        ok = False
        for ec in itertools.product(*[exists[g] for g in ek]):
            picks = list(fc) + list(ec)
            if is_pim(cells, picks): ok = True; break
        if ok: anyok = True
        else: allok = False; failing.append(fc)
    # unrestricted: any PIM with typed admissible picks
    unr = any(is_pim(cells, list(rc) + list(ec)) for rc in itertools.product(*[[2*p, 2*p+1] for p in Pset])
              for ec in itertools.product(*[[z for z in (2*g, 2*g+1) if adm(z)] for g in typed]))
    info.update(allok=allok, anyok=anyok, failing=failing, unr=unr, P=Pset, owner=owner, oncyc=oncyc,
                ntyped_owner=sum(1 for p in Pset if ty[owner[p]] != 'R2'))
    return info

def run(d, mode, cap, seed, tlimit, shard=0, nsh=1):
    random.seed(seed)
    M = list(matchings(2 * d))
    pairs = itertools.product(M, M) if mode == 'all' else ((random.choice(M), random.choice(M)) for _ in range(int(mode)))
    seen = set(); st = dict(supp=0, tight_pim=0, pats=0, fail_all=0, fail_any=0, unr_fail=0, killer=0, flags=0, capped=0,
                            multiR2=0, typedowner=0)
    t0 = time.time(); shown = 0
    for ix, (mb, mc) in enumerate(pairs):
        if ix % nsh != shard: continue
        if time.time() - t0 > tlimit: st['timeout'] = 1; break
        if any(a // 2 == b2 // 2 for a, b2 in mb + mc): continue
        cells = support(d, mb, mc)
        key = tuple(cells)
        if key in seen: continue
        seen.add(key)
        if not linear_ok(cells) or not connected(cells): continue
        st['supp'] += 1
        if not has_pim(cells, d): continue
        if not tight_fast(cells): continue
        st['tight_pim'] += 1
        n = 0
        for sol in patterns(cells, d, cap):
            n += 1; st['pats'] += 1
            info = analyse(cells, d, sol)
            if any(f[0] == 'killer' for f in info['flags']): st['killer'] += 1
            if any(f[0] != 'killer' for f in info['flags']): st['flags'] += 1
            if len(info['P']) >= 2: st['multiR2'] += 1
            if info['ntyped_owner'] >= 1: st['typedowner'] += 1
            if not info['unr']: st['unr_fail'] += 1
            if not info['allok']:
                st['fail_all'] += 1
                if not info['anyok']: st['fail_any'] += 1
                if shown < 6:
                    shown += 1
                    print('FAIL', 'anyok' if info['anyok'] else 'none', cells)
                    print('   types', sol['type'], 'S', {p: sorted(v) for p, v in sol['S'].items()})
                    print('   b', {v: sorted(s) for v, s in sol['b'].items()}, 'c', {v: sorted(s) for v, s in sol['c'].items()})
                    print('   flags', info['flags'], 'owner', info['owner'], 'cyc', info['oncyc'], 'failing', info['failing'][:4], 'unr', info['unr'])
                    sys.stdout.flush()
        if n >= cap: st['capped'] += 1
    st['time'] = round(time.time() - t0)
    print(d, mode, 'cap', cap, st); sys.stdout.flush()

if __name__ == '__main__':
    d = int(sys.argv[1]); mode = sys.argv[2]; cap = int(sys.argv[3]); seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    tl = float(sys.argv[5]) if len(sys.argv) > 5 else 500
    sh = int(sys.argv[6]) if len(sys.argv) > 6 else 0; nsh = int(sys.argv[7]) if len(sys.argv) > 7 else 1
    run(d, mode, cap, seed, tl, sh, nsh)
