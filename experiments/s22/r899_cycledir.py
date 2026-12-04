# r899: test the cycle-direction lemma proposed in proofs/REVIEW_TOGGLE_AGENT.md.
# For p rank-2 off the owner cycles whose edge lies on a cycle of H_c' (resp. H_b') all of whose other edges are typed:
#  (A) o_p is typed, of the graph's type, and lies on the cycle;
#  (B) all forced groups on the cycle point the same way around it (no two consecutive forced groups point at each
#      other), and the forced group nearest to p in the pointing direction is o_p;
#  (C) consequently p's edges never lie on such cycles in both graphs;
#  (X) cross contact (o type b, b_w = b_x): every forced group on the H_b' cycle points toward c_x (dually).
# usage: python3 r899_cycledir.py d mode K pim|nopim      (mode = all | number of random samples)
import sys, itertools, random
sys.path.insert(0,'experiments/s22')
from r877_pat import matchings, support, linear_ok, connected, tight, pattern_sat
from r876_rule import pims
def check(cells,d,sol,st):
    t=sol['type']; ip=sol['i']; own={ip[g]:g for g in range(d)}
    R2=[p for p in range(d) if t[p]=='R2']
    j={p:[k for k in sol['S'][p] if k!=ip[p]][0] for p in R2}; owner={p:own[j[p]] for p in R2}
    oncyc=set()
    for p in R2:
        q=p; seen=[]
        while q in R2 and q not in seen: seen.append(q); q=owner[q]
        if q in seen: oncyc|=set(seen[seen.index(q):])
    def van(x): return not sol['b'][cells[x][1]] or not sol['c'][cells[x][2]]
    def badcell(x):
        g=x//2
        if van(x) or t[g] not in ('b','c'): return False
        f=1 if t[g]=='c' else 2; other='b' if t[g]=='c' else 'c'
        return any(y!=x and cells[y][f]==cells[x][f] and t[y//2]==other and not van(y) for y in range(2*d))
    def adm(x): return not van(x) and not badcell(x)
    bad=[]; cyc_of={}
    for gtype,f in (('c',1),('b',2)):
        edges={g:(cells[2*g][f],cells[2*g+1][f]) for g in range(d) if t[g] in (gtype,'R2')}
        for p in R2:
            if p in oncyc: continue
            # walk around from value of cell 2p (x) away from p
            v0=cells[2*p][f]; vend=cells[2*p+1][f]; seq=[]; cur=v0; prev=p; ok=True
            while True:
                nxt=[g for g in edges if g!=prev and cur in edges[g] and g not in seq and g!=p]
                if not nxt: ok=False; break
                g=nxt[0]; cx=2*g if cells[2*g][f]==cur else 2*g+1; far=cx^1
                seq.append((g,cx,far)); cur=cells[far][f]; prev=g
                if cur==vend: break
            if not ok: continue
            if any(t[g]=='R2' for g,_,_ in seq): st['cyc_r2']+=1; continue
            st['cyc']+=1; o=owner[p]; cyc_of.setdefault(p,set()).add(gtype)
            groups=[g for g,_,_ in seq]
            if t[o]!=gtype or o not in groups: bad.append(('A',gtype,p,o,groups)); continue
            fr=[(g,cx,far) for g,cx,far in seq if not (adm(cx) and adm(far))]
            if any(adm(cx)==adm(far) for g,cx,far in fr): bad.append(('two-or-zero-adm',gtype,p,fr)); continue
            if fr: st['cyc_forced']+=1
            if any(g!=o for g,_,_ in fr): st['cyc_forced_nono']+=1
            dirs=[adm(far) for g,cx,far in fr]  # True = points forward (toward y's value)
            if len(set(dirs))>1: bad.append(('B-mixed',gtype,p,o,groups,dirs)); continue
            if fr:
                nearest = fr[-1][0] if dirs[0] else fr[0][0]
                if nearest!=o: bad.append(('B-nearest',gtype,p,o,groups,dirs))
            # cross contact check (X): o of type other than... o has graph type here; cross contact of o with p is
            # a shared value of the OTHER coordinate between a non-vanishing cell of o and a cell of p
            g2=2 if f==1 else 1
            for z in (2*p,2*p+1):
                for wc in (2*o,2*o+1):
                    if not van(wc) and cells[wc][g2]==cells[z][g2]:
                        st['cross']+=1
                        # z is the cell 'x' of B-cross; forced groups must point toward z's value in this graph
                        if fr:
                            toward_x = (not dirs[0]) if z==2*p else dirs[0]
                            if not toward_x: bad.append(('X',gtype,p,o,groups,dirs,z))
    for p,ts in cyc_of.items():
        if len(ts)==2: bad.append(('C-both',p))
    return bad
if __name__=="__main__":
    d=int(sys.argv[1]); mode=sys.argv[2]; K=int(sys.argv[3]); pim=sys.argv[4]
    seed=int(sys.argv[5]) if len(sys.argv)>5 else 1; random.seed(seed)
    import time; T=float(sys.argv[6]) if len(sys.argv)>6 else 1e9; t0=time.time(); st_done=True
    M=list(matchings(2*d)); seen=set(); st=dict(sup=0,pat=0,cyc=0,cyc_r2=0,cyc_forced=0,cyc_forced_nono=0,cross=0,bad=0)
    pairs=itertools.product(M,M) if mode=='all' else ((random.choice(M),random.choice(M)) for _ in range(int(mode)))
    for mb,mc in pairs:
        if time.time()-t0>T: st_done=False; break
        if any(a//2==b//2 for a,b in mb+mc): continue
        cells=support(d,mb,mc)
        if tuple(cells) in seen or not linear_ok(cells) or not connected(cells): continue
        seen.add(tuple(cells))
        if pim=='pim' and not pims(cells,d): continue
        if not tight(cells): continue
        st['sup']+=1; blocks=[]
        for _ in range(K):
            sol=pattern_sat(cells,d,blocks=blocks)
            if not sol: break
            blocks.append(sol); st['pat']+=1
            b=check(cells,d,sol,st)
            if b:
                st['bad']+=1
                if st['bad']<=3: print('BAD',cells,sol,b,flush=True)
    print(d,mode,K,pim,'complete' if st_done else 'stopped at time limit %ds'%T,st,flush=True)
