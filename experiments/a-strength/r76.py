# Round 76: first-order (Lsp-degree 0 syzygy) test for 6-dim Lsp = K* + f on T = T_C5 + (p+u2)(q+u3)(r+x23).
# vars: u0..u4 = 0..4, x01,x12,x23,x34,x40 = 5..9, p,q,r = 10,11,12
import itertools, json, time
N=13
def xor(S,m):
    if m in S: S.discard(m)
    else: S.add(m)
def mul(P,Q):
    out=set()
    for m in P:
        for q in Q:
            if m&q==0: xor(out,m|q)
    return out
def lin(mask): return {1<<i for i in range(N) if (mask>>i)&1}
def subst(P,p,form):   # variable p := form (mask of variables, may include p itself as new coordinate)
    pb=1<<p; out=set()
    for m in P:
        if m&pb:
            for x in mul({m^pb},lin(form)): xor(out,x)
        else: xor(out,m)
    return out
edges=[(0,1),(1,2),(2,3),(3,4),(4,0)]
T1=set((1<<i)|(1<<j)|(1<<(5+k)) for k,(i,j) in enumerate(edges))
T=set(T1)
for m in mul(mul(lin((1<<10)|(1<<2)),lin((1<<11)|(1<<3))),lin((1<<12)|(1<<7))): xor(T,m)
Kstar=[1,4,10,11,12]
others=[0,2,3,5,6,7,8,9]
def rank_alt(pi,d=6):
    rows=[sum(pi[i][j]<<j for j in range(d)) for i in range(d)]
    r=0; piv={}
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
pairs=list(itertools.combinations(range(6),2))
res=[]; t0=time.time()
for c in range(1,256):
    f=sum(1<<others[i] for i in range(8) if (c>>i)&1)
    y=f.bit_length()-1
    Tf=subst(T,y,f)           # old y = new y + rest(f); new y is the coordinate f
    L=Kstar+[y]; Lm=sum(1<<i for i in L)
    assert all(m&Lm for m in Tf)
    C=[set() for _ in L]
    for m in Tf:
        if bin(m&Lm).count('1')==1:
            j=L.index((m&Lm).bit_length()-1); xor(C[j],m&~Lm)
    prods=[mul(C[j],C[k]) for j,k in pairs]
    monos=sorted(set().union(*prods)); idx={m:i for i,m in enumerate(monos)}
    # kernel of the map pi -> sum pi_jk C_j C_k
    cols=[sum(1<<idx[m] for m in P) for P in prods]
    # gaussian elimination tracking combos
    basis=[]; ker=[]
    for n,v in enumerate(cols):
        comb=1<<n
        for bv,bc in basis:
            if v&(bv&-bv): v^=bv; comb^=bc
        if v: basis.append((v,comb))
        else: ker.append(comb)
    nd=0; ex=None
    for s in range(1,1<<len(ker)):
        comb=0
        for i in range(len(ker)):
            if (s>>i)&1: comb^=ker[i]
        pi=[[0]*6 for _ in range(6)]
        for n,(j,k) in enumerate(pairs):
            if (comb>>n)&1: pi[j][k]=pi[k][j]=1
        if rank_alt(pi)==6: nd+=1; ex=ex or comb
    res.append((c,f,len(ker),nd,ex))
tot=sum(r[3] for r in res)
print('f tested',len(res),' kernel dims histogram',{k:sum(1 for r in res if r[2]==k) for k in sorted(set(r[2] for r in res))})
print('f with a nondegenerate first-order solution:',sum(1 for r in res if r[3]),' total (f,pi):',tot,' %.1fs'%(time.time()-t0))
json.dump([r for r in res if r[3]],open('r76_first.json','w'))
for r in [r for r in res if r[3]][:8]: print(r)
