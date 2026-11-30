import sys,itertools,collections
exec(open('r246.py').read().split("\nif __name__=='__main__'")[0])
def fo_space(C):
    m=len(C); idx=[(i,j) for i in range(m) for j in range(i+1,m)]
    prods=[pm(C[i],C[j]) for i,j in idx]; monos={}
    enc=lambda s: sum(1<<monos.setdefault(q,len(monos)) for q in s)
    ok,null,_=solve_aff([enc(p) for p in prods],0); out=[]
    for c in range(1,1<<len(null)):
        code=0
        for k in range(len(null)):
            if c>>k&1: code^=null[k]
        M=[0]*m
        for k,(i,j) in enumerate(idx):
            if code>>k&1: M[i]|=1<<j; M[j]|=1<<i
        if rank(M)==m: out.append(M)
    return out
def darb(M):
    def b(u,v):
        r=0
        for i in range(4):
            if u>>i&1: r^=M[i]
        return bin(r&v).count('1')&1
    for e1 in range(1,16):
        for e2 in range(1,16):
            if b(e1,e2):
                perp=[v for v in range(1,16) if not b(e1,v) and not b(e2,v)]
                for e3 in perp:
                    for e4 in perp:
                        if b(e3,e4): return [e1,e2,e3,e4]
def second4(T0,n,F):
    """returns (#rank-4 pi at first order, #surviving second order)"""
    C=forced(T0,n,F); pis=fo_space(C); surv=0
    for M in pis:
        E=darb(M); F2=[0]*4
        for i in range(4):
            for j in range(4):
                if E[i]>>j&1: F2[i]^=F[j]
        T=conv(T0,n,F2); Km=15; kd=lambda t: bin(t&Km).count('1')
        Cn=[{t&~Km for t in T if t&Km==1<<j} for j in range(4)]
        assert not (pm(Cn[0],Cn[1])^pm(Cn[2],Cn[3]))
        T2={t for t in T if kd(t)==2}
        ys=[1<<i for i in range(4,n)]; q1=[(1<<j)|y for j in range(4) for y in ys]
        monos={}; enc=lambda s,tag=0: sum(1<<monos.setdefault((tag,q),len(monos)) for q in s)
        cols=[]
        for j,mult in ((0,Cn[1]),(1,Cn[0]),(2,Cn[3]),(3,Cn[2])):
            for q in q1: cols.append(enc(pm({1<<j},{q}),1)|enc(pm(mult,{q}),2))
        if solve_aff(cols,enc(T2,1))[0]: surv+=1
    return len(pis),surv
if __name__=='__main__':
    v=lambda *a: sum(1<<i for i in a)
    # control: x1..x4 = 0..3, y1..y6 = 4..9; Q1=y1y2+x3y1, Q2=y1y3, Q3=y4y5, Q4=y4y6+x1y4, (S)=0 exactly
    Q=[{v(4,5),v(2,4)},{v(4,6)},{v(7,8)},{v(7,9),v(0,7)}]
    assert not (pm(Q[0],Q[1])^pm(Q[2],Q[3]))
    Tc=set()
    for j in range(4): Tc^=pm({1<<j},Q[j])
    print('control (true decomposition with K-parts):',second4(Tc,10,[1,2,4,8]),' other basis:',second4(Tc,10,[3,6,12,8]))
    rd=lambda fn:[tuple(map(int,l.split())) for l in open(fn).read().strip().split('\n')]
    n=10; C5=[(i,(i+1)%5) for i in range(5)]
    T0={(1<<e)|(1<<(5+v_))|(1<<(5+w)) for e,(v_,w) in enumerate(C5)}
    tot=0; nsys=0; cls=collections.Counter(); first=0
    for k in rd('r242_C5_k4.txt'):
        a,s=second4(T0,n,list(k))
        if a: first+=1; nsys+=a
        if s:
            tot+=1; S=span(list(k)); cls[(sum(1 for x in S if x and x<32),sum(1 for x in S if x and x%32==0))]+=1
    print('C5 dim 4: first-order survivors',first,'| linear systems',nsys,'| second-order survivors',tot,sorted(cls.items()))
