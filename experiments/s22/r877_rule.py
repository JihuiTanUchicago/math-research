# Rule of Lemma B-cons incl. killer exception; up to K patterns per support (blocking b/c supports and i_p).
import sys, itertools, random
sys.path.insert(0,'experiments/s22')
from r877_pat import matchings, support, linear_ok, connected, tight, pattern_sat
from r876_rule import pims
def info(cells,d,sol):
    R2=[p for p in range(d) if sol['type'][p]=='R2']; ip=sol['i']; own={ip[g]:g for g in range(d)}
    j={p:[k for k in sol['S'][p] if k!=ip[p]][0] for p in R2}; owner={p:own[j[p]] for p in R2}
    oncyc=set()
    for p in R2:
        q=p; seen=[]
        while q in R2 and q not in seen: seen.append(q); q=owner[q]
        if q in seen: oncyc|=set(seen[seen.index(q):])
    def cellwith(p,k):
        return [t for t in (0,1) if set(sol['b'][cells[2*p+t][1]])=={k} or set(sol['c'][cells[2*p+t][2]])=={k}]
    G={}; OWN={}
    for p in R2:
        if p in oncyc: continue
        jc=cellwith(p,j[p]); ic=cellwith(p,ip[p])
        kids=[r for r in R2 if owner[r]==p and r not in oncyc]
        OWN[p]=owner[p]
        G[p]=dict(j=jc[0] if len(jc)==1 else None, i=ic[0] if len(ic)==1 else None, typed=owner[p] not in R2, kids=kids)
    return G,OWN
def structural_killer(p,g,cells,d,G,owner_of):
    # Lemma B-killer: the i-cell w of p shares one value with a child's j-cell x_r, and the typed owner o of p
    # joins a value of w (one cell of o) to the other value of x_r (the other cell of o).
    if not g['typed'] or g['i'] is None: return False
    w=cells[2*p+g['i']]; o=owner_of[p]; oc=[cells[2*o],cells[2*o+1]]
    for r in g['kids']:
        if G[r]['j'] is None: continue
        x=cells[2*r+G[r]['j']]
        for f in (1,2):
            if w[f]==x[f]:
                h=3-f
                for a,b in ((0,1),(1,0)):
                    if any(oc[a][e]==w[e] for e in (1,2)) and oc[b][h]==x[h]: return True
    return False
def ok(ch,cells,d,G,owner_of):
    for p,g in G.items():
        if g['j'] is None: continue
        want_j=structural_killer(p,g,cells,d,G,owner_of)
        if (ch[p]==g['j'])!=want_j: return False
    return True
if __name__=='__main__':
    d=int(sys.argv[1]); mode=sys.argv[2]; K=int(sys.argv[3]); FK=len(sys.argv)>4 and sys.argv[4]=='force'
    M=list(matchings(2*d)); seen=set(); st=dict(sup=0,pat=0,kidsgroups=0,killers=0,fail=0)
    pairs=itertools.product(M,M) if mode=='all' else ((random.choice(M),random.choice(M)) for _ in range(int(mode)))
    for mb,mc in pairs:
        if any(a//2==b//2 for a,b in mb+mc): continue
        cells=support(d,mb,mc)
        if tuple(cells) in seen or not linear_ok(cells) or not connected(cells): continue
        seen.add(tuple(cells)); P=pims(cells,d)
        if not P or not tight(cells): continue
        st['sup']+=1; blocks=[]
        for _ in range(K):
            sol=pattern_sat(cells,d,blocks=blocks,force_killer=FK)
            if not sol: break
            blocks.append(sol); st['pat']+=1
            G,OWN=info(cells,d,sol)
            if any(g['kids'] and g['typed'] for g in G.values()): st['kidsgroups']+=1
            if any(structural_killer(p,g,cells,d,G,OWN) for p,g in G.items()): st['killers']+=1
            if not any(ok(ch,cells,d,G,OWN) for ch in P):
                st['fail']+=1; print('FAIL',cells,sol,flush=True)
    print(d,st)
