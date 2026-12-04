# Referee test: full rule (R1)-(R3) of Appendix B, end to end, plus "either cell" freedom and killer facts.
# usage: python3 e2e_full.py d mode K seed T
import sys, itertools, random, time
sys.path.insert(0,'/tmp/revfinal')
from r877_pat import matchings, support, linear_ok, connected, tight, pattern_sat
def pims(cells,d):
    out=[]
    for ch in itertools.product((0,1),repeat=d):
        S=[cells[2*p+ch[p]] for p in range(d)]
        if any(len(set(s[f] for s in S))<d for f in (1,2)): continue
        box=[set(s[f] for s in S) for f in range(3)]
        if all(c in S or not all(c[f] in box[f] for f in range(3)) for c in cells): out.append(ch)
    return out
from r877_rule import info, structural_killer
def check(cells,d,sol,P,st):
    t=sol['type']; ip=sol['i']; own={ip[g]:g for g in range(d)}
    R2=[p for p in range(d) if t[p]=='R2']
    j={p:[k for k in sol['S'][p] if k!=ip[p]][0] for p in R2}; owner={p:own[j[p]] for p in R2}
    oncyc=set(); cyc_of={}
    for p in R2:
        q=p; seen=[]
        while q in R2 and q not in seen: seen.append(q); q=owner[q]
        if q in seen:
            c=seen[seen.index(q):]; oncyc|=set(c)
            for g in c: cyc_of[g]=len(c)
            st['cyc']+=1
    def van(x): return not sol['b'][cells[x][1]] or not sol['c'][cells[x][2]]
    def badc(x):
        g=x//2
        if van(x) or t[g]=='R2': return False
        f=1 if t[g]=='c' else 2; other='b' if t[g]=='c' else 'c'
        return any(y!=x and cells[y][f]==cells[x][f] and t[y//2]==other and not van(y) for y in range(2*d))
    adm=lambda x: not van(x) and not badc(x)
    def cellwith(p,k):
        return [s for s in (0,1) if set(sol['b'][cells[2*p+s][1]])=={k} or set(sol['c'][cells[2*p+s][2]])=={k}]
    G,OWN=info(cells,d,sol)
    req={}; freeg=[]
    for p in R2:
        if p in oncyc:
            if cyc_of[p]>=3:
                ic=cellwith(p,ip[p])
                if len(ic)==1: req[p]=1-ic[0]
                else: freeg.append(p)
            continue
        g=G[p]
        if g['j'] is None: freeg.append(p); continue
        k=structural_killer(p,g,cells,d,G,OWN)
        req[p]=g['j'] if k else 1-g['j']
        if k:
            st['killers']+=1
            o=OWN[p]
            if not (adm(2*o) and adm(2*o+1)): st['bad']+=1; print('KILLER-O-NOT-FREE',cells,sol,flush=True)
            wb=cells[2*p+g['j']]  # picked j-cell bar w
            sb=set(sol['b'][wb[1]]); sc=set(sol['c'][wb[2]])
            if sorted([len(sb),len(sc)])!=[1,2] or not ({j[p]} in (sb,sc)): st['bad']+=1; print('KILLER-SUPP',cells,sol,flush=True)
    st['freeg']+=len(freeg)
    def ok(ch,extra={}):
        if any(ch[p]!=v for p,v in req.items()): return False
        if any(ch[p]!=v for p,v in extra.items()): return False
        if any(t[g]!='R2' and not adm(2*g+ch[g]) for g in range(d)): return False
        return True
    if not any(ok(ch) for ch in P):
        st['fail']+=1; print('FAIL',cells,sol,flush=True); return
    for p in freeg:
        if p in oncyc and cyc_of[p]==2: continue
        for c in (0,1):
            if not any(ok(ch,{p:c}) for ch in P):
                st['fail_either']+=1; print('FAIL-EITHER',p,c,cells,sol,flush=True)
if __name__=='__main__':
    d=int(sys.argv[1]); mode=sys.argv[2]; K=int(sys.argv[3]); random.seed(int(sys.argv[4])); T=float(sys.argv[5])
    t0=time.time(); done=True
    M=list(matchings(2*d)); seen=set()
    st=dict(sup=0,pat=0,withR2=0,cyc=0,killers=0,freeg=0,fail=0,fail_either=0,bad=0)
    pairs=itertools.product(M,M) if mode=='all' else ((random.choice(M),random.choice(M)) for _ in range(int(mode)))
    for mb,mc in pairs:
        if time.time()-t0>T: done=False; break
        if any(a//2==b//2 for a,b in mb+mc): continue
        cells=support(d,mb,mc)
        if tuple(cells) in seen or not linear_ok(cells) or not connected(cells): continue
        seen.add(tuple(cells))
        if not tight(cells): continue
        P=pims(cells,d)
        st['sup']+=1; blocks=[]
        for _ in range(K):
            sol=pattern_sat(cells,d,blocks=blocks)
            if not sol: break
            blocks.append(sol); st['pat']+=1
            if any(sol['type'][p]=='R2' for p in range(d)): st['withR2']+=1
            check(cells,d,sol,P,st)
    print(d,mode,K,'complete' if done else 'stopped at time limit %ds'%T,st,flush=True)
