import sys,collections,time,itertools,os
src=open('r229.py').read(); head,_=src.split("if __name__=='__main__':"); exec(head)
def gens_block(off,kind):
    G=[]
    c=list(I6); c[off],c[off+1],c[off+2]=I6[off+1],I6[off+2],I6[off]; G.append(c)
    s=list(I6); s[off],s[off+1]=I6[off+1],I6[off]; G.append(s)
    if kind=='GL':
        t=list(I6); t[off]^=1<<(off+1); G.append(t)
    return G
def orbit_reps(k1,k2):
    forms=[code(mat(c)) for c in range(1<<15) if rank(mat(c))==6]
    S=set(forms); G=gens_block(0,k1)+gens_block(3,k2); reps=[]
    while S:
        s=S.pop(); orb={s}; stack=[s]
        while stack:
            x=stack.pop()
            for g in G:
                y=code(congr(mat(x),g))
                if y not in orb: orb.add(y); stack.append(y); S.discard(y)
        reps.append(min(orb))
    return sorted(reps)
def kil(t,off):
    if t=='i': return [1<<(off+i) for i in range(3)]
    if t=='ii': return [(1<<(off+i))|(1<<(off+3+i)) for i in range(3)]
    if t=='iii': return [(1<<(off+i))|(1<<(off+3+i))|(1<<(off+6+i)) for i in range(3)]
    if t=='iv': return [1<<off,1<<(off+3),1<<(off+6)]
n=18; T0=det(0)|det(9)
def inst(F,c):
    M=mat(c); C,form=darboux(M); Cinv=invert(C,6)
    Brows=[sum(1<<i for i in range(6) if Cinv[i]>>k&1) for k in range(6)]
    newforms=[]
    for k in range(6):
        m=0
        for i in range(6):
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
    return (n,[0,1,2,3,4,5],sorted(T))
a,b,w,W,budget,start=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6])
t0=time.time(); reps=orbit_reps('S' if a=='iv' else 'GL','S' if b=='iv' else 'GL'); F=kil(a,0)+kil(b,9)
st=collections.Counter(); i=start; sat=[]
while i<len(reps) and time.time()-t0<budget:
    idxs=[j for j in range(i,min(i+8,len(reps))) if j%W==w]
    if idxs:
        res=batchN([inst(F,reps[j]) for j in idxs],'r230_%s%s_%d'%(a,b,os.getpid()),25,6); st.update(res)
        sat+=[reps[j] for j,r in zip(idxs,res) if r=='s SATISFIABLE']
    i+=8
print('types',a,'x',b,'worker',w,'orbits',len(reps),'next index',min(i,len(reps)),dict(st),'SAT codes',sat,'%.0fs'%(time.time()-t0),flush=True)
