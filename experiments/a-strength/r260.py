import sys,itertools,collections,random
exec(open('r246.py').read().split("\nif __name__=='__main__'")[0])
n=10; C5=[(i,(i+1)%5) for i in range(5)]
T0={(1<<e)|(1<<(5+v_))|(1<<(5+w)) for e,(v_,w) in enumerate(C5)}
random.seed(260)
# ---------- part 1: machine check of the round-255 decoupling identity ----------
# variables: k1,k2,k3 (bits 0-2) = f_a,f_b,f_r side 1; y: bits 3-9; k4,k5,k6 (bits 10-12) side 2; z: bits 13-19
K1v=[1,2,4]; Y=[1<<i for i in range(3,10)]; K2v=[1<<10,1<<11,1<<12]; Z=[1<<i for i in range(13,20)]
Cc=forced(T0,n,[1<<5,1<<6,1<<8])             # cover <u0,u1,u3>: quadrics in bits 3..9
# choose a,b,r so that c_r = C[0]+C[1] (round 255: U = <c1+c2, e1+e2>), c_a = C[0], c_b = C[2]
ca,cb,cr=Cc[0],Cc[2],Cc[0]^Cc[1]
sh=lambda s: {t<<10 for t in s}
ea,eb,er=sh(ca),sh(cb),sh(cr)
def rq(A,B,p=0.3): return {a|b for a in A for b in B if a!=b and random.random()<p}
def rq2(A,p=0.3): return {a|b for a,b in itertools.combinations(A,2) if random.random()<p}
def comp(P,cond): return {t for t in P if cond(t)}
Kall=K1v+K2v; free=Y+Z; Km=sum(Kall); K1m=7; Ym=sum(Y); Zm=sum(Z); K2m=sum(K2v)
def sc(c,S): return set(S) if c else set()
bad=0; trials=200
for _ in range(trials):
    p=[random.getrandbits(1) for _ in range(4)]; q=[random.getrandbits(1) for _ in range(4)]; mu=random.getrandbits(1)
    F=[{1},{2},{1<<10},{1<<11},
       {4}^sc(p[0],{1})^sc(p[1],{2})^sc(p[2],{1<<10})^sc(p[3],{1<<11}),
       {1<<12}^sc(q[0],{1})^sc(q[1],{2})^sc(q[2],{1<<10})^sc(q[3],{1<<11})]
    Cp=[ca^sc(p[0],cr)^sc(q[0],er), cb^sc(p[1],cr)^sc(q[1],er), ea^sc(p[2],cr)^sc(q[2],er), eb^sc(p[3],cr)^sc(q[3],er), set(cr), set(er)]
    Q1=[rq(Kall,free) for _ in range(6)]
    G=sc(q[1],ca)^sc(q[0],cb)^sc(mu,cr)
    R10=rq2(free); R20=comp(rq2(free),lambda t: (t&Ym)!=t)^G      # (2,0)-part of R_20 forced to G
    R11=rq(Kall,free); R21=rq(Kall,free)
    Q=[Cp[j]^Q1[j] for j in range(6)]; R1=R10^R11; R2=R20^R21
    L=set()
    for j in range(6): L^=pm(F[j],Q[j])
    S=pm(Q[0],Q[1])^pm(Q[2],Q[3])^pm(R1,Q[4])^pm(R2,Q[5])
    kd=lambda t: bin(t&Km).count('1')
    side1=lambda t: (t&(K2m|Zm))==0
    L2=comp(L,lambda t: kd(t)==2 and side1(t)); S1=comp(S,lambda t: kd(t)==1 and side1(t))
    y1=lambda P: comp(P,lambda t: side1(t))          # (K1 y)-part of a K-linear quadric
    W=y1(Q1[5]); Qa=y1(Q1[0])^sc(q[0],W); Qb=y1(Q1[1])^sc(q[1],W); Qr=y1(Q1[4])
    gr={4}^sc(p[0],{1})^sc(p[1],{2}); c1=ca^sc(p[0],cr); c2=cb^sc(p[1],cr)
    Lf=pm({1},Qa)^pm({2},Qb)^pm(gr,Qr)
    X=y1(R11)^sc(p[2],y1(Q1[3]))^sc(p[3],y1(Q1[2]))^sc(mu^(q[1]&p[0])^(q[0]&p[1]),W)
    Sf=pm(c1,Qb)^pm(Qa,c2)^pm(comp(R10,lambda t:(t&Ym)==t),Qr)^pm(cr,X)
    if L2!=Lf or S1!=Sf: bad+=1
print('part 1: round-255 side-1 identity, random trials',trials,'| failures',bad)
# (2,2)-constraint: solutions G of c_r (x) B + G (x) e_r = known, for all 256 (p,q)
ymon=[a|b for a,b in itertools.combinations(Y,2)]; zmon=[a|b for a,b in itertools.combinations(Z,2)]
bad2=0
for bits in range(256):
    p=[bits>>i&1 for i in range(4)]; q=[bits>>(4+i)&1 for i in range(4)]
    Cp=[ca^sc(p[0],cr)^sc(q[0],er), cb^sc(p[1],cr)^sc(q[1],er), ea^sc(p[2],cr)^sc(q[2],er), eb^sc(p[3],cr)^sc(q[3],er)]
    known=comp(pm(Cp[0],Cp[1])^pm(Cp[2],Cp[3]),lambda t: bin(t&Ym).count('1')==2 and bin(t&Zm).count('1')==2)
    monos={}; enc=lambda s: sum(1<<monos.setdefault(t,len(monos)) for t in s)
    cols=[enc(pm(cr,{m})) for m in zmon]+[enc(pm({m},er)) for m in ymon]
    ok,null,part=solve_aff(cols,enc(known))
    if not ok: bad2+=1; continue
    def Gof(code): return frozenset(ymon[k] for k in range(21) if code>>(21+k)&1)
    sols={Gof(part)}
    for c in range(1,1<<len(null)):
        code=part
        for k in range(len(null)):
            if c>>k&1: code^=null[k]
        sols.add(Gof(code))
    exp={frozenset(sc(q[1],ca)^sc(q[0],cb)^sc(m_,cr)) for m_ in (0,1)}
    if sols!=exp: bad2+=1
print('part 1b: (2,2) equation forces G in q2 c_a + q1 c_b + <c_r>: shear patterns checked 256 | failures',bad2)
# ---------- part 2: round-246 system with (L)_2 RELAXED modulo (f_a, f_b) * (K1 y) ----------
def second_relaxed(T0,n,F):
    T=conv(T0,n,F); Km_=7; kd=lambda t: bin(t&Km_).count('1')
    C=[{t&~Km_ for t in T if t&Km_==1<<j} for j in range(3)]
    T2={t for t in T if kd(t)==2}
    ys=[1<<i for i in range(3,n)]; q0=[x|y for x,y in itertools.combinations(ys,2)]
    q1=[(1<<j)|y for j in range(3) for y in ys]
    monos={}; enc=lambda s,tag=0: sum(1<<monos.setdefault((tag,t),len(monos)) for t in s)
    ok,null,part=solve_aff([enc(pm(C[2],{t})) for t in q0],enc(pm(C[0],C[1])))
    if not ok: return None
    d=len(null); surv=0
    for c in range(1<<d):
        code=part
        for k in range(d):
            if c>>k&1: code^=null[k]
        R0={q0[k] for k in range(len(q0)) if code>>k&1}; cols=[]
        for j,mult in ((0,C[1]),(1,C[0]),(2,R0)):
            for t in q1: cols.append(enc(pm({1<<j},{t}),1)|enc(pm(mult,{t}),2))
        for t in q1: cols.append(enc(pm(C[2],{t}),2))
        for j in (0,1):
            for t in q1: cols.append(enc(pm({1<<j},{t}),1))      # relaxation
        if solve_aff(cols,enc(T2,1))[0]: surv+=1
    return d,surv
rd=lambda fn:[tuple(map(int,l.split())) for l in open(fn).read().strip().split('\n')]
tot=0; surv=0; ncase=0
for k in rd('r242_C5_k3.txt'):
    for F in cases(k):
        r=second_relaxed(T0,n,F)
        if r is not None: ncase+=1; tot+=1<<r[0]; surv+=r[1]
print('part 2: relaxed round-246 test: first-order cases',ncase,'| systems',tot,'| solvable',surv)
