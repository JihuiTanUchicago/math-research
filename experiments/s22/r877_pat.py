import itertools, sys, random
from pysat.solvers import Glucose4
from pysat.card import CardEnc, EncType
import sympy as sp
def matchings(n):
    # all partial matchings on range(n) as list of pairs
    def rec(rem):
        if not rem: yield []; return
        a=rem[0]; rest=rem[1:]
        for m in rec(rest): yield m
        for i,b in enumerate(rest):
            for m in rec(rest[:i]+rest[i+1:]): yield [(a,b)]+m
    yield from rec(list(range(n)))
def support(d,mb,mc):
    n=2*d; bval=list(range(n)); cval=list(range(n))
    for a,b in mb: bval[b]=bval[a]
    for a,b in mc: cval[b]=cval[a]
    return [(i//2,bval[i],cval[i]) for i in range(n)]
def linear_ok(cells):
    for x,y in itertools.combinations(cells,2):
        if sum(x[f]==y[f] for f in range(3))>=2: return False
    return True
def connected(cells):
    n=len(cells); seen={0}; st=[0]
    while st:
        i=st.pop()
        for j in range(n):
            if j not in seen and any(cells[i][f]==cells[j][f] for f in range(3)): seen.add(j); st.append(j)
    return len(seen)==n
def has_pim(cells,d):
    for ch in itertools.product((0,1),repeat=d):
        S=[cells[2*p+ch[p]] for p in range(d)]
        if any(len(set(s[f] for s in S))<d for f in (1,2)): continue
        box=[set(s[f] for s in S) for f in range(3)]
        if all(c in S or not all(c[f] in box[f] for f in range(3)) for c in cells): return True
    return False
def tight(cells):
    vals=[sorted(set(c[f] for c in cells)) for f in range(3)]
    idx={}; n=0
    for f in range(3):
        for v in vals[f]: idx[(f,v)]=n; n+=1
    M=sp.zeros(len(cells),n)
    for r,c in enumerate(cells):
        for f in range(3): M[r,idx[(f,c[f])]]=1
    N=M.nullspace()
    for f in range(3):
        rows=[tuple(vec[idx[(f,v)]] for vec in N) for v in vals[f]]
        if len(set(rows))<len(rows): return False
    return True
def pattern_sat(cells,d,extra=False,blocks=(),force_killer=False):
    cnt=[0]
    def new(): cnt[0]+=1; return cnt[0]
    bv=sorted(set(c[1] for c in cells)); cv=sorted(set(c[2] for c in cells))
    B={(v,k):new() for v in bv for k in range(d)}
    C={(v,k):new() for v in cv for k in range(d)}
    I={(p,k):new() for p in range(d) for k in range(d)}
    S={(p,k):new() for p in range(d) for k in range(d)}
    R2={p:new() for p in range(d)}; TB={p:new() for p in range(d)}
    P={}
    cl=[]
    for i,c in enumerate(cells):
        for k in range(d):
            for l in range(d):
                v=new(); P[(i,k,l)]=v
                cl+= [[-v,B[(c[1],k)]],[-v,C[(c[2],l)]],[v,-B[(c[1],k)],-C[(c[2],l)]]]
    def card(lits,kind,bound):
        enc=getattr(CardEnc,kind)(lits=lits,bound=bound,top_id=cnt[0],encoding=EncType.seqcounter)
        cnt[0]=max(cnt[0],enc.nv); return enc.clauses
    for p in range(d):
        cl+=card([I[(p,k)] for k in range(d)],'equals',1)
        for k in range(d): cl.append([-I[(p,k)],S[(p,k)]])
        cl+=card([S[(p,k)] for k in range(d)],'atmost',2)
        # R2 <-> |S|==2 : R2 -> atleast 2 ; not R2 -> atmost 1
        for k,l in itertools.combinations(range(d),2):
            cl.append([R2[p],-S[(p,k)],-S[(p,l)]])
        # R2 -> exists two: encode R2 -> OR over pairs via aux
        aux=[]
        for k,l in itertools.combinations(range(d),2):
            a=new(); aux.append(a); cl+=[[-a,S[(p,k)]],[-a,S[(p,l)]]]
        cl.append([-R2[p]]+aux)
        x,y=2*p,2*p+1
        for k in range(d):
            for z in (x,y):
                # rank2: outside S zero
                cl.append([-R2[p],S[(p,k)],-B[(cells[z][1],k)]])
                cl.append([-R2[p],S[(p,k)],-C[(cells[z][2],k)]])
                cl.append([R2[p],-TB[p],S[(p,k)],-B[(cells[z][1],k)]])
                cl.append([R2[p],TB[p],S[(p,k)],-C[(cells[z][2],k)]])
            # (D)
            cl.append([-S[(p,k)],P[(x,k,k)],P[(y,k,k)]])
            if extra:
                cl.append([S[(p,k)],-P[(x,k,k)],P[(y,k,k)]]); cl.append([S[(p,k)],P[(x,k,k)],-P[(y,k,k)]])
            for l in range(d):
                if k!=l:
                    cl+=[[-P[(x,k,l)],P[(y,k,l)]],[P[(x,k,l)],-P[(y,k,l)]]]
    for k in range(d):
        cl+=card([I[(p,k)] for p in range(d)],'atmost',1)
    if force_killer:
        zs=[]
        for p in range(d):
            for r in range(d):
                for o in range(d):
                    if len({p,r,o})<3: continue
                    for k in range(d):
                        for l in range(d):
                            if k==l: continue
                            z=new(); zs.append(z)
                            for lit in (R2[p],R2[r],-R2[o],I[(p,l)],S[(p,k)],I[(o,k)],S[(r,l)],-I[(r,l)]):
                                cl.append([-z,lit])
        cl.append(zs)
    for blk in blocks:
        lits=[]
        for v,ks in blk['b'].items():
            for k in range(d): lits.append(-B[(v,k)] if k in ks else B[(v,k)])
        for v,ks in blk['c'].items():
            for k in range(d): lits.append(-C[(v,k)] if k in ks else C[(v,k)])
        for p in range(d): lits.append(-I[(p,blk['i'][p])])
        cl.append(lits)
    s=Glucose4(bootstrap_with=cl); r=s.solve(); m=s.get_model() if r else None; s.delete()
    if not r: return None
    ms=set(l for l in m if l>0)
    sol={'b':{v:[k for k in range(d) if B[(v,k)] in ms] for v in bv},'c':{v:[k for k in range(d) if C[(v,k)] in ms] for v in cv},
         'i':{p:[k for k in range(d) if I[(p,k)] in ms][0] for p in range(d)},'S':{p:[k for k in range(d) if S[(p,k)] in ms] for p in range(d)},
         'type':{p:('R2' if R2[p] in ms else ('b' if TB[p] in ms else 'c')) for p in range(d)}}
    return sol
if __name__=='__main__':
    d=int(sys.argv[1]); mode=sys.argv[2] if len(sys.argv)>2 else 'all'
    seen=set(); stats=dict(total=0,lin=0,nopim=0,tight=0,sat=0)
    M=list(matchings(2*d))
    pairs=itertools.product(M,M) if mode=='all' else ((random.choice(M),random.choice(M)) for _ in range(int(mode)))
    for mb,mc in pairs:
        stats['total']+=1
        if any(a//2==b//2 for a,b in mb+mc): continue
        cells=support(d,mb,mc)
        if not linear_ok(cells) or not connected(cells): continue
        stats['lin']+=1
        if has_pim(cells,d): continue
        stats['nopim']+=1
        key=tuple(cells)
        if key in seen: continue
        seen.add(key)
        if not tight(cells): continue
        stats['tight']+=1
        sol=pattern_sat(cells,d)
        if sol:
            stats['sat']+=1
            print('COUNTEREXAMPLE pattern',cells,sol); sys.stdout.flush()
    print(d,stats)
