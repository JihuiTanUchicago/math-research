# Test of the proposed Lemma B-many (replacing the 'Many rank-2 groups' paragraph of app:B6).
# usage: python3 manyr2.py d mode K seed T     (mode = all | number of random support samples; T = time limit s)
import sys, itertools, random, time
sys.path.insert(0,'/home/claude/math-research/experiments/s22')
from r877_pat import matchings, support, linear_ok, connected, tight, pattern_sat
from r876_rule import pims
from r877_rule import info, structural_killer
def analyse(cells,d,sol,st,bad):
    t=sol['type']; ip=sol['i']; own={ip[g]:g for g in range(d)}
    R2=[p for p in range(d) if t[p]=='R2']
    if not R2: return
    j={p:[k for k in sol['S'][p] if k!=ip[p]][0] for p in R2}; owner={p:own[j[p]] for p in R2}
    oncyc=set()
    for p in R2:
        q=p; seen=[]
        while q in R2 and q not in seen: seen.append(q); q=owner[q]
        if q in seen: oncyc|=set(seen[seen.index(q):])
    G,OWN=info(cells,d,sol)
    def pick(p):  # rule (R1) pick of an off-cycle rank-2 group (cell index 0/1) or None if undetermined
        g=G[p]
        if g['j'] is None: return None
        return g['j'] if structural_killer(p,g,cells,d,G,OWN) else 1-g['j']
    vec=lambda f,v: set(sol['b'][v] if f==1 else sol['c'][v])
    def van(x): return not sol['b'][cells[x][1]] or not sol['c'][cells[x][2]]
    def badc(x):
        g=x//2
        if van(x) or t[g]=='R2': return False
        f=1 if t[g]=='c' else 2; other='b' if t[g]=='c' else 'c'
        return any(y!=x and cells[y][f]==cells[x][f] and t[y//2]==other and not van(y) for y in range(2*d))
    adm=lambda x: not van(x) and not badc(x)
    free=lambda g: adm(2*g) and adm(2*g+1)
    def walk(z,f,gtype,through_forced):
        # walk from the f-value of cell z (of a rank-2 group) away from z through typed groups of type gtype
        cur=cells[z][f]; came=z; seq=[]; vals=[cur]
        while True:
            oth=[y for y in range(2*d) if y!=came and cells[y][f]==cur]
            if not oth: return ('end',seq,vals,None)
            y=oth[0]; g=y//2
            if t[g]=='R2': return ('r2',seq,vals,y)
            if t[g]!=gtype: return ('cross',seq,vals,None)
            if g in [h for h,_ in seq]: return ('loop',seq,vals,None)
            if not free(g) and not through_forced: return ('forced',seq,vals,y)
            seq.append((g,y)); came=y^1; cur=cells[came][f]; vals.append(cur)
    multi=False
    for p in R2:
        if p in oncyc: continue
        for f,gtype in ((1,'c'),(2,'b')):
            for z in (2*p,2*p+1):
                # (a): maximal free walk
                kind,seq,vals,u2=walk(z,f,gtype,False)
                if kind=='r2' and u2//2!=p and seq:
                    multi=True; p2=u2//2; st['walks']+=1
                    gs=[g for g,_ in seq]; o=owner[p]; o2=owner[p2]
                    a=vec(f,vals[0]); a2=vec(f,vals[-1])
                    cls=None
                    if not set(gs)<= {o,o2}: cls=None
                    elif len(gs)==1 and gs[0]==o==o2 and t[o]!='R2' and a=={j[p]} and a2=={j[p2]} and j[p]==j[p2]: cls='W1'
                    elif len(gs)==2 and gs==[o2,o] and o!=o2 and t[o]!='R2' and t[o2]!='R2' and a=={j[p]} and vec(f,vals[1])=={j[p],j[p2]} and a2=={j[p2]}: cls='W2'
                    elif len(gs)==1 and gs[0]==o and t[o]!='R2' and owner[p2]==p and a=={ip[p],j[p]} and a2=={ip[p]}: cls='W3'
                    elif len(gs)==1 and gs[0]==o2 and t[o2]!='R2' and owner[p]==p2 and a=={ip[p2]} and a2=={ip[p2],j[p2]}: cls='W3m'
                    if cls is None: bad.append(('a-unclassified',p,p2,f,seq,a,a2)); continue
                    st[cls]+=1
                    if cls=='W3': st['W3_killer']+=bool(structural_killer(p,G[p],cells,d,G,OWN))
                    if p2 in oncyc: bad.append(('a-cycle',cls,p,p2)); continue
                    if cls!='W3m':
                        pk=pick(p2)
                        if pk is None or 2*p2+pk==u2: bad.append(('b-endpicked',cls,p,p2,pk,u2))
                        # u is a j-cell too in W1,W2; p's own pick must not be u
                        if cls in ('W1','W2'):
                            pp=pick(p)
                            if pp is None or 2*p+pp==z: bad.append(('b-startpicked',cls,p,p2))
                    else:
                        st['W3m_endpicked']+= (pick(p2) is not None and 2*p2+pick(p2)==u2)
                # stretches through forced groups
                kind,seq,vals,u2=walk(z,f,gtype,True)
                if kind=='r2' and u2//2!=p:
                    multi=True; p2=u2//2
                    fr=[(i,g,y) for i,(g,y) in enumerate(seq) if not free(g)]
                    if fr:
                        st['stretch_forced']+=1
                        i,g,y=fr[-1]  # nearest to p2; y = its cell on p's side
                        toward_p2 = adm(y^1)
                        if toward_p2:
                            st['stretch_toward_end']+=1
                            if p2 in oncyc: bad.append(('b-forced-to-cycle',p,p2)); continue
                            if g!=owner[p2] or G[p2]['j'] is None or 2*p2+G[p2]['j']!=u2 or (pick(p2) is not None and 2*p2+pick(p2)==u2):
                                bad.append(('b-forced-end',p,p2,g,owner[p2],u2,G[p2]['j'],pick(p2)))
                        i0,g0,y0=fr[0]
                        if adm(y0) and g0!=owner[p]: bad.append(('b-forced-to-p-not-o',p,g0))
                # direct shares (length 0), p with typed owner
                if t[owner[p]]!='R2':
                    oth=[y for y in range(2*d) if y!=z and cells[y][f]==cells[z][f] and t[y//2]=='R2' and y//2!=p]
                    for y in oth:
                        multi=True; st['direct']+=1; p2=y//2
                        pk=pick(p2) if p2 not in oncyc else None
                        if p2 in oncyc: bad.append(('d-cycle',p,p2)); continue
                        if pk is not None and 2*p2+pk==y:
                            st['direct_picked']+=1
                            pp=pick(p)
                            if G[p]['j'] is None or 2*p+G[p]['j']!=z or pp is None or 2*p+pp==z: bad.append(('d-clash',p,p2))
    return multi
def e2e(cells,d,sol,P):
    # some PIM with off-cycle rank-2 groups as in (R1) and typed groups on admissible cells
    t=sol['type']; G,OWN=info(cells,d,sol)
    def van(x): return not sol['b'][cells[x][1]] or not sol['c'][cells[x][2]]
    def badc(x):
        g=x//2
        if van(x) or t[g]=='R2': return False
        f=1 if t[g]=='c' else 2; other='b' if t[g]=='c' else 'c'
        return any(y!=x and cells[y][f]==cells[x][f] and t[y//2]==other and not van(y) for y in range(2*d))
    req={}
    for p,g in G.items():
        if g['j'] is None: continue
        req[p]=g['j'] if structural_killer(p,g,cells,d,G,OWN) else 1-g['j']
    for ch in P:
        if any(ch[p]!=v for p,v in req.items()): continue
        if any(t[g]!='R2' and (van(2*g+ch[g]) or badc(2*g+ch[g])) for g in range(d)): continue
        return True
    return False
if __name__=='__main__':
    d=int(sys.argv[1]); mode=sys.argv[2]; K=int(sys.argv[3]); random.seed(int(sys.argv[4])); T=float(sys.argv[5])
    t0=time.time(); done=True
    M=list(matchings(2*d)); seen=set()
    st=dict(sup=0,pat=0,multi=0,walks=0,W1=0,W2=0,W3=0,W3m=0,W3m_endpicked=0,W3_killer=0,stretch_forced=0,stretch_toward_end=0,direct=0,direct_picked=0,e2e_fail=0,e2e_fail_multi=0,bad=0)
    pairs=itertools.product(M,M) if mode=='all' else ((random.choice(M),random.choice(M)) for _ in range(int(mode)))
    for mb,mc in pairs:
        if time.time()-t0>T: done=False; break
        if any(a//2==b//2 for a,b in mb+mc): continue
        cells=support(d,mb,mc)
        if tuple(cells) in seen or not linear_ok(cells) or not connected(cells): continue
        seen.add(tuple(cells)); P=pims(cells,d)
        if not P or not tight(cells): continue
        st['sup']+=1; blocks=[]
        for _ in range(K):
            sol=pattern_sat(cells,d,blocks=blocks)
            if not sol: break
            blocks.append(sol); st['pat']+=1
            bad=[]; m=analyse(cells,d,sol,st,bad)
            if m: st['multi']+=1
            if not e2e(cells,d,sol,P):
                st['e2e_fail']+=1; st['e2e_fail_multi']+=bool(m)
                bad.append(('e2e',))
            if bad:
                st['bad']+=1
                if st['bad']<=5: print('BAD',cells,sol,bad,flush=True)
    print(d,mode,K,'complete' if done else 'stopped at time limit %ds'%T,st,flush=True)
