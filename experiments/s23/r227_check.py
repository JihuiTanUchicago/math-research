import itertools, random, sys
# ring: F2[e]/(e^N) elements as int bitmasks (polynomial over F2 truncated), N=1 gives F2
# also F4 = F2[w]/(w^2+w+1) and F3 control
class Ring:
    pass
def f2e(N):
    R=Ring(); mask=(1<<N)-1
    R.add=lambda a,b:a^b
    def mul(a,b):
        r=0
        while b:
            if b&1: r^=a
            a=(a<<1)&mask; b>>=1
        return r
    R.mul=mul; R.zero=0; R.one=1; R.rand=lambda:random.randrange(1<<N); R.name=f"F2[e]/e^{N}"
    return R
def f4():
    R=Ring()
    T=[[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]
    R.add=lambda a,b:a^b; R.mul=lambda a,b:T[a][b]; R.zero=0; R.one=1; R.rand=lambda:random.randrange(4); R.name="F4"
    return R
def fp(p):
    R=Ring(); R.add=lambda a,b:(a+b)%p; R.mul=lambda a,b:(a*b)%p; R.zero=0;R.one=1;R.rand=lambda:random.randrange(p); R.name=f"F{p}"
    return R
def det(R,M):
    # Leibniz with signs (sign irrelevant in char 2 but needed for F3 control)
    q=len(M); s=R.zero
    for p in itertools.permutations(range(q)):
        inv=sum(1 for i in range(q) for j in range(i+1,q) if p[i]>p[j])
        t=R.one
        for i in range(q): t=R.mul(t,M[i][p[i]])
        if inv%2 and not isinstance(R.zero,int) : pass
        if inv%2:
            # negate: for char 2 rings negation is identity; for Fp use p-1
            t = (-t)%R.p if hasattr(R,'p') else t
        s=R.add(s,t)
    return s
def Pd(R,S,q,d):
    s=R.zero
    perms=list(itertools.permutations(range(q)))
    for sig in itertools.product(perms,repeat=d-1):
        t=R.one
        for i in range(q):
            t=R.mul(t,S[(i,)+tuple(sg[i] for sg in sig)])
            if t==R.zero: break
        s=R.add(s,t)
    return s
def apply(R,T,dims,mats,q,d):
    # result[a1..ad] = sum T[b] prod mats[k][a_k][b_k]
    out={}
    for a in itertools.product(range(q),repeat=d):
        s=R.zero
        for b,v in T.items():
            t=v
            for k in range(d): t=R.mul(t,mats[k][a[k]][b[k]])
            s=R.add(s,t)
        out[a]=s
    return out
def trial(R,q,d,dims):
    T={b:R.rand() for b in itertools.product(*[range(n) for n in dims])}
    mats=[[[R.rand() for _ in range(dims[k])] for _ in range(q)] for k in range(d)]
    lhs=Pd(R,apply(R,T,dims,mats,q,d),q,d)
    rhs=R.zero
    for Js in itertools.product(*[list(itertools.combinations(range(n),q)) for n in dims]):
        c=R.one
        for k in range(d):
            c=R.mul(c,det(R,[[mats[k][r][j] for j in Js[k]] for r in range(q)]))
        if c==R.zero: continue
        sub={a:T[tuple(Js[k][a[k]] for k in range(d))] for a in itertools.product(range(q),repeat=d)}
        rhs=R.add(rhs,R.mul(c,Pd(R,sub,q,d)))
    return lhs==rhs
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
F3=fp(3); F3.p=3
for R in [f2e(1),f4(),f2e(4),F3]:
    for (q,d,dims,n) in [(2,4,(3,3,2,3),60),(3,4,(3,4,3,3),15),(2,5,(3,2,3,2,3),30),(3,3,(4,4,3),40)]:
        bad=sum(1 for _ in range(n) if not trial(R,q,d,dims))
        print(R.name,"q",q,"d",d,"dims",dims,"mismatches",bad,"/",n,flush=True)
