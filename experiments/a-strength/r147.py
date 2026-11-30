import itertools,time
t0=time.time()
def pm(P,Q):
    R=set()
    for a in P:
        for b in Q:
            if not a&b: R^={a|b}
    return R
nm={1:'x1',2:'x2',4:'x3',8:'u1',16:'u2',32:'u3'}
fmt=lambda S:' + '.join(''.join(nm[1<<i] for i in range(6) if m>>i&1) for m in sorted(S)) or '0'
T={1|8|16,2|16|32,4|8|32}
lin=lambda c:{1<<i for i in range(6) if c>>i&1}
bit=lambda S:sum(1<<m for m in S)
quads=[(1<<i)|(1<<j) for i,j in itertools.combinations(range(6),2)]
# killers by product criterion
subs=set()
for a in range(1,64):
    for b in range(a+1,64): subs.add(frozenset({a,b,a^b}))
kill=[s for s in subs if not pm(pm(T,lin(min(s))),lin(sorted(s)[1]))]
print('2-dim subspaces',len(subs),'killers',len(kill))
def particular(l,m):
    # unknown bits 0..14 = B, 15..29 = A ; equation per cubic monomial
    cols=[bit(pm(l,{q})) for q in quads]+[bit(pm(m,{q})) for q in quads]; tgt=bit(T)
    # gaussian elimination on columns: find subset XOR = tgt
    basis=[]  # (vec, combo)
    for i,c in enumerate(cols):
        v,cm=c,1<<i
        for bv,bc in basis:
            if v^bv<v: v^=bv; cm^=bc
        if v: basis.append((v,cm)); basis.sort(reverse=True)
    v,cm=tgt,0
    for bv,bc in basis:
        if v^bv<v: v^=bv; cm^=bc
    assert v==0
    return {quads[i] for i in range(15) if cm>>(15+i)&1},{quads[i] for i in range(15) if cm>>i&1}
total=0; first=None
for s in kill:
    e=sorted(s); cnt=0
    for (lc,mc) in ((e[0],e[1]),(e[0],e[2]),(e[1],e[2])):
        l,m=lin(lc),lin(mc); A0,B0=particular(l,m); assert pm(l,B0)^pm(m,A0)==T
        lx=[pm(l,{1<<i}) for i in range(6)]
        for cq in range(64):
            q=lin(cq); Aq=A0^pm(l,q); Bq=B0^pm(m,q)
            for cr in range(64):
                A=Aq^pm(m,lin(cr))
                base=bit(pm(A,Bq)); gens=[bit(pm(A,g)) for g in lx]
                for cp in range(64):
                    v=base
                    for i in range(6):
                        if cp>>i&1: v^=gens[i]
                    if v==0:
                        cnt+=1
                        if first is None: first=(l,m,A,Bq^pm(l,lin(cp)))
    total+=cnt
    if cnt: print(' killer',[fmt(lin(x)) for x in e[:2]],'solutions (with multiplicity over parameters):',cnt,flush=True)
print('total solutions over all 35 killers:',total,'%.0fs'%(time.time()-t0))
if first:
    l,m,A,B=first; a=64
    print('l =',fmt(l),'| m =',fmt(m)); print('A =',fmt(A)); print('B =',fmt(B))
    print('check a*T == (a l + A)(a m + B):',pm({a},T)==pm(pm({a},l)^A,pm({a},m)^B),'| A*B == 0:',not pm(A,B))
