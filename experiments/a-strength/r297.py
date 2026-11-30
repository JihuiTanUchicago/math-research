import sys,json,time,os,itertools,collections,random,subprocess
MYARGV=list(sys.argv)
exec(open('r217.py').read().split("def matchings")[0])
exec(open('r246.py').read().split("\nif __name__=='__main__'")[0])
n=20; C5=[(i,(i+1)%5) for i in range(5)]
T0={(1<<e)|(1<<(5+v_))|(1<<(5+w)) for e,(v_,w) in enumerate(C5)}
T20=set(T0)|{t<<10 for t in T0}
u=lambda i:1<<(5+i)
def build(F):
    NB=complete(F,20); inv=invert(NB,20); img=[{1<<q for q in range(20) if inv[w]>>q&1} for w in range(20)]; T=set()
    for mono in T20:
        P={0}
        for w in range(20):
            if mono>>w&1: P=pm(P,img[w])
        T^=P
    return T
def firstorder(T):
    # forms are variables 0..5; C_j = coefficient of var j in K-degree-1 part
    C=[{m^(1<<j) for m in T if m&63==(1<<j)} for j in range(6)]
    free=[1<<i for i in range(6,20)]; quads=[a|b for a,b in itertools.combinations(free,2)]
    monos={}; enc=lambda s: sum(1<<monos.setdefault(q,len(monos)) for q in s)
    basis={}
    for v in [enc(pm(C[4],{q})) for q in quads]+[enc(pm(C[5],{q})) for q in quads]:
        while v:
            h=v.bit_length()-1
            if h in basis: v^=basis[h]
            else: basis[h]=v; break
    v=enc(pm(C[0],C[1])^pm(C[2],C[3]))
    while v:
        h=v.bit_length()-1
        if h in basis: v^=basis[h]
        else: return False,C
    return True,C
def forms(lift=0, wrong=False):
    f=[u(0)^u(1),u(3),(u(0)^u(1))<<10,u(3)<<10,u(1),u(1)<<10]
    if wrong: f=[u(0),u(3),u(0)<<10,u(3)<<10,u(1),u(1)<<10]
    for i in range(4):
        if lift>>(2*i)&1: f[4]^=f[i]
        if lift>>(2*i+1)&1: f[5]^=f[i]
    return f
SL=[0,1,2,3,4,-1,5,-1]
if __name__=='__main__':
    t0=time.time()
    for name,F in (('main',forms()),('wrongU',forms(wrong=True))):
        T=build(F); ok,C=firstorder(T)
        print(name,'K-degree range',sorted(collections.Counter(bin(m&63).count('1') for m in T).items()),'first order holds:',ok,'| forced quadric sizes',[len(c) for c in C],flush=True)
    lifts=[0]+random.Random(1).sample(range(1,256),int(MYARGV[1]) if len(MYARGV)>1 else 3)
    insts=[(20,SL,sorted(build(forms(l)))) for l in lifts]
    res=batchN(insts,'r297',int(MYARGV[2]) if len(MYARGV)>2 else 60,8); print('lifts',lifts,'verdicts',res,'t=%.0f'%(time.time()-t0))
