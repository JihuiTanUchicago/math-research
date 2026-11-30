import sys,itertools,collections
exec(open('r245.py').read().split("if __name__=='__main__'")[0])
def conv(T0,n,F):
    NB=complete(F,n); inv=invert(NB,n); img=[{1<<j for j in range(n) if inv[v]>>j&1} for v in range(n)]; T=set()
    for mono in T0:
        P={0}
        for v in range(n):
            if mono>>v&1: P=pm(P,img[v])
        T^=P
    return T
def solve_aff(cols,target):
    # is target in span(cols)? return (ok, kernel basis as combos, particular combo)
    basis={}; null=[]
    for k,v in enumerate(cols):
        comb=1<<k
        while v:
            h=v.bit_length()-1
            if h in basis: v^=basis[h][0]; comb^=basis[h][1]
            else: basis[h]=(v,comb); break
        if v==0: null.append(comb)
    v=target; comb=0
    while v:
        h=v.bit_length()-1
        if h in basis: v^=basis[h][0]; comb^=basis[h][1]
        else: return False,null,0
    return True,null,comb
def second(T0,n,F,maxenum=16):
    T=conv(T0,n,F); Km=7; kd=lambda t: bin(t&Km).count('1')
    C=[{t&~Km for t in T if t&Km==1<<j} for j in range(3)]   # a,b,r
    T2={t for t in T if kd(t)==2}
    ys=[1<<i for i in range(3,n)]; q0=[x|y for x,y in itertools.combinations(ys,2)]
    q1=[(1<<j)|y for j in range(3) for y in ys]
    monos={}; enc=lambda s,tag=0: sum(1<<monos.setdefault((tag,q),len(monos)) for q in s)
    ok,null,part=solve_aff([enc(pm(C[2],{q})) for q in q0],enc(pm(C[0],C[1])))
    if not ok: return None
    d=len(null)
    if d>maxenum: return ('big',d)
    # unknowns: Qa1,Qb1,Qr1 (len(q1) each), R1 (len(q1))
    m1=len(q1); surv=0
    Lcols=[]  # contributions to (L) degree 2: f_j * q
    for j in range(3):
        for q in q1: Lcols.append(pm({1<<j},{q}))
    Ltar=T2
    for c in range(1<<d):
        code=part
        for k in range(d):
            if c>>k&1: code^=null[k]
        R0={q0[k] for k in range(len(q0)) if code>>k&1}
        cols=[]
        for j,mult in ((0,C[1]),(1,C[0]),(2,R0)):
            for i,q in enumerate(q1):
                cols.append(enc(Lcols[j*m1+i],1)|enc(pm(mult,{q}),2))
        for q in q1: cols.append(enc(pm(C[2],{q}),2))
        if solve_aff(cols,enc(Ltar,1))[0]: surv+=1
    return (d,surv)
def cases(K):
    S=[x for x in span(list(K)) if x]; seen=set()
    for fa,fb,fr in itertools.permutations(S,3):
        if fa^fb==fr or fa>fb: continue
        key=(frozenset((fa,fb,fa^fb)),fr)
        if key in seen: continue
        seen.add(key); yield [fa,fb,fr]
if __name__=='__main__':
    rd=lambda fn:[tuple(map(int,l.split())) for l in open(fn).read().strip().split('\n')]
    K3=rd('r229_det3_killers.txt'); cnt=collections.Counter()
    for k in K3[:14]:
        for F in cases(k): cnt[second(det(0),9,F)]+=1
    print('control det_3 (R0-space dim, #R0 surviving second order): count',sorted(cnt.items(),key=str))
    n=10; C5=[(i,(i+1)%5) for i in range(5)]
    T0={(1<<e)|(1<<(5+v))|(1<<(5+w)) for e,(v,w) in enumerate(C5)}
    nsys=0
    for k in rd('r242_C5_k3.txt'):
        for F in cases(k):
            r=second(T0,n,F)
            if r is not None:
                print('C5',[bin(x) for x in F],'R0 dim, survivors:',r)
                if r[0]!='big': nsys+=1<<r[0]
    print('linear systems solved',nsys)
