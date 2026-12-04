# Test of a consequence of the restated rule of Lemma B-cons: on tight connected supports WITH a perfect induced
# matching, for a reduced pattern (Z)(D)(O)(S) found by SAT, there is a perfect induced matching in which every rank-2
# group off the owner cycles that has no children takes its non-j-cell (the killer exception needs children).
import sys, itertools, random
sys.path.insert(0,'experiments/s22/review866')
from pat import matchings, support, linear_ok, connected, tight, pattern_sat
def pims(cells,d):
    out=[]
    for ch in itertools.product((0,1),repeat=d):
        S=[cells[2*p+ch[p]] for p in range(d)]
        if any(len(set(s[f] for s in S))<d for f in (1,2)): continue
        box=[set(s[f] for s in S) for f in range(3)]
        if all(c in S or not all(c[f] in box[f] for f in range(3)) for c in cells): out.append(ch)
    return out
def analyse(cells,d,sol):
    R2=[p for p in range(d) if sol['type'][p]=='R2']
    ip=sol['i']; idx_owner={ip[g]:g for g in range(d)}
    j={p:[k for k in sol['S'][p] if k!=ip[p]][0] for p in R2}
    owner={p:idx_owner[j[p]] for p in R2}
    # owner cycles among rank-2 groups
    oncyc=set()
    for p in R2:
        q=p; seen=[]
        while q in R2 and q not in seen: seen.append(q); q=owner[q]
        if q in seen: oncyc|=set(seen[seen.index(q):])
    children={p:[r for r in R2 if owner[r]==p] for p in R2}
    req={}
    for p in R2:
        if p in oncyc or children[p]: continue
        jc=[t for t in (0,1) if set(sol['b'][cells[2*p+t][1]])=={j[p]} or set(sol['c'][cells[2*p+t][2]])=={j[p]}]
        if len(jc)==1: req[p]=1-jc[0]
    return req
if __name__=='__main__':
    d=int(sys.argv[1]); mode=sys.argv[2]
    M=list(matchings(2*d)); seen=set(); st=dict(sup=0,pat=0,withreq=0,fail=0)
    pairs=itertools.product(M,M) if mode=='all' else ((random.choice(M),random.choice(M)) for _ in range(int(mode)))
    for mb,mc in pairs:
        if any(a//2==b//2 for a,b in mb+mc): continue
        cells=support(d,mb,mc)
        if tuple(cells) in seen or not linear_ok(cells) or not connected(cells): continue
        seen.add(tuple(cells))
        P=pims(cells,d)
        if not P or not tight(cells): continue
        st['sup']+=1
        sol=pattern_sat(cells,d)
        if not sol: continue
        st['pat']+=1
        req=analyse(cells,d,sol)
        if req: st['withreq']+=1
        if not any(all(ch[p]==t for p,t in req.items()) for ch in P):
            st['fail']+=1; print('FAIL',cells,sol,req,flush=True)
    print(d,st)
