import itertools,collections,random
def pm(P,Q):
    R=set()
    for a in P:
        for b in Q:
            if not a&b: R^={a|b}
    return R
def dT(T,i): return {m&~(1<<i) for m in T if m>>i&1}
def kernelB(T,n):
    D=[dT(T,i) for i in range(n)]
    idx=[(i,j) for i in range(n) for j in range(i+1,n)]
    prods=[pm(D[i],D[j]) for i,j in idx]
    monos=sorted(set().union(*prods)) if prods else []
    mi={m:k for k,m in enumerate(monos)}
    # columns = pairs; find nullspace of matrix (rows monomials) over F2: vectors c with sum c_p prods[p] = 0
    cols=[sum(1<<mi[m] for m in p) for p in prods]
    # gaussian elimination on columns with tracking
    basis={}; null=[]
    for k,v in enumerate(cols):
        comb=1<<k
        while v:
            h=v.bit_length()-1
            if h in basis: v^=basis[h][0]; comb^=basis[h][1]
            else: basis[h]=(v,comb); break
        if v==0: null.append(comb)
    return idx,null
def rankB(code,idx,n):
    M=[0]*n
    for k,(i,j) in enumerate(idx):
        if code>>k&1: M[i]|=1<<j; M[j]|=1<<i
    piv={};r=0
    for v in M:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
def maxrank(T,n,name,tries=20000):
    idx,null=kernelB(T,n); rng=random.Random(1); best=0
    if len(null)<=16:
        for c in range(1<<len(null)):
            code=0
            for k in range(len(null)):
                if c>>k&1: code^=null[k]
            best=max(best,rankB(code,idx,n))
        how='exhaustive'
    else:
        for _ in range(tries):
            code=0
            for k in range(len(null)):
                if rng.random()<0.5: code^=null[k]
            best=max(best,rankB(code,idx,n))
        how='sampled'
    print(name,': n =',n,'| dim of {alternating B : sum B_ij dT_i dT_j = 0} =',len(null),'| max rank of such B:',best,'(%s)'%how)
C5=[(i,(i+1)%5) for i in range(5)]
maxrank({(1<<e)|(1<<(5+v))|(1<<(5+w)) for e,(v,w) in enumerate(C5)},10,'C5')
maxrank({7},3,'monomial xuv')
maxrank({(1<<0)|(1<<4)|(1<<5),(1<<1)|(1<<3)|(1<<5),(1<<2)|(1<<3)|(1<<4)},6,'triangle K3')
maxrank({(1<<s[0])|(1<<(3+s[1]))|(1<<(6+s[2])) for s in itertools.permutations(range(3))},9,'det_3')
C7=[(i,(i+1)%7) for i in range(7)]
maxrank({(1<<e)|(1<<(7+v))|(1<<(7+w)) for e,(v,w) in enumerate(C7)},14,'C7')
