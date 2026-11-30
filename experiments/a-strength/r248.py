import sys,itertools,collections
exec(open('r247.py').read().split("\nif __name__=='__main__'")[0])
def setup(T0,n,F):
    """yield (F2, Cn, T2, T3, q1, null, part) for each rank-4 pi surviving second order"""
    C=forced(T0,n,F)
    for M in fo_space(C):
        E=darb(M); F2=[0]*4
        for i in range(4):
            for j in range(4):
                if E[i]>>j&1: F2[i]^=F[j]
        T=conv(T0,n,F2); Km=15; kd=lambda t: bin(t&Km).count('1')
        Cn=[{t&~Km for t in T if t&Km==1<<j} for j in range(4)]
        T2={t for t in T if kd(t)==2}; T3={t for t in T if kd(t)==3}
        ys=[1<<i for i in range(4,n)]; q1=[(1<<j)|y for j in range(4) for y in ys]
        monos={}; enc=lambda s,tag=0: sum(1<<monos.setdefault((tag,q),len(monos)) for q in s)
        cols=[]
        for j,mult in ((0,Cn[1]),(1,Cn[0]),(2,Cn[3]),(3,Cn[2])):
            for q in q1: cols.append(enc(pm({1<<j},{q}),1)|enc(pm(mult,{q}),2))
        ok,null,part=solve_aff(cols,enc(T2,1))
        if ok: yield F2,Cn,T2,T3,q1,null,part
if __name__=='__main__':
    rd=lambda fn:[tuple(map(int,l.split())) for l in open(fn).read().strip().split('\n')]
    n=10; C5=[(i,(i+1)%5) for i in range(5)]
    T0={(1<<e)|(1<<(5+v_))|(1<<(5+w)) for e,(v_,w) in enumerate(C5)}
    nm=lambda x:'+'.join(('x%d'%i if i<5 else 'u%d'%(i-5)) for i in range(10) if x>>i&1)
    dims=collections.Counter(); out=[]
    for k in rd('r242_C5_k4.txt'):
        for F2,Cn,T2,T3,q1,null,part in setup(T0,n,list(k)):
            dims[len(null)]+=1; out.append((k,len(null)))
    print('second-order solution space dims (count of (killer,pi)):',sorted(dims.items()))
    ks=sorted(set(k for k,_ in out)); print(len(ks),'killers; sample:')
    for k in ks[:12]: print('  ',[nm(x) for x in k])
