import itertools,collections,sys,time
src=open('r229.py').read(); head,_=src.split("if __name__=='__main__':"); exec(head)
D=4; idx4=[(i,j) for i in range(D) for j in range(i+1,D)]
def mat4(c):
    M=[0]*D
    for k,(i,j) in enumerate(idx4):
        if c>>k&1: M[i]|=1<<j; M[j]|=1<<i
    return M
def darboux4(M):
    form=lambda a,b: bin(sum((1<<i) for i in range(D) if (a>>i&1) and bin(M[i]&b).count('1')&1)).count('1')&1
    pool=list(range(1,1<<D)); basis=[]
    for _ in range(D//2):
        p=pool[0]; q=next(x for x in pool if form(p,x)==1); basis+=[p,q]; pool=[x for x in pool if form(x,p)==0 and form(x,q)==0]
    return basis
n=12; T0=det(0)|{(1<<9)|(1<<10)|(1<<11)}
K1s=[tuple(map(int,l.split())) for l in open('r229_det3_killers.txt').read().strip().split('\n')]
K2s=[sum(1<<(9+i) for i in range(3) if c>>i&1) for c in range(1,8)]
forms4=[c for c in range(64) if rank(mat4(c))==4]; print('symplectic forms on F2^4:',len(forms4))
insts=[]; meta=[]
for k1 in K1s:
    for f in K2s:
        F=list(k1)+[f]
        for c in forms4:
            C=darboux4(mat4(c)); Cinv=invert(C,D)
            Brows=[sum(1<<i for i in range(D) if Cinv[i]>>k&1) for k in range(D)]
            newforms=[]
            for k in range(D):
                m=0
                for i in range(D):
                    if Brows[k]>>i&1: m^=F[i]
                newforms.append(m)
            NB=complete(newforms,n); inv=invert(NB,n)
            img=[{1<<j for j in range(n) if inv[v]>>j&1} for v in range(n)]
            T=set()
            for mono in T0:
                P={0}
                for v in range(n):
                    if mono>>v&1: P=pm(P,img[v])
                T^=P
            insts.append((n,[0,1,2,3,-2,-2],sorted(T))); meta.append((k1,f,c,newforms))
t0=time.time(); res=[]
for i in range(0,len(insts),200): res+=batchN(insts[i:i+200],'r232',20,6)
print('det_3 + xuv, 2 pairs, all split killers (14 x 7) x 28 arrangements:',len(insts),dict(collections.Counter(res)),'%.0fs'%(time.time()-t0))
import json
sat=[meta[i] for i,r in enumerate(res) if r=='s SATISFIABLE']; json.dump(sat[:20],open('r232_sat.json','w')); print('first SAT:',sat[:2])
