import itertools,subprocess,collections,sys,time
exec(open('r217.py').read().split("C5=[(i")[0])
exec(open('r176.py').read().split("def candidates")[0].split("exec(open('r163.py')")[0]) if False else None
def pm(P,Q):
    R=set()
    for a in P:
        for b in Q:
            if not a&b: R^={a|b}
    return R
def span(B):
    S={0}
    for b in B: S|={s^b for s in S}
    return S
def complete(b,nvar):
    out=list(b)
    for i in range(nvar):
        if len(span(out+[1<<i]))>len(span(out)): out.append(1<<i)
    return out
def invert(B,nvar):
    rows=[(B[j],1<<j) for j in range(nvar)]; piv={}
    for v,c in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h][0]; c^=piv[h][1]
            else: piv[h]=[v,c]; break
    for h in sorted(piv):
        for g in piv:
            if g!=h and piv[g][0]>>h&1: piv[g][0]^=piv[h][0]; piv[g][1]^=piv[h][1]
    return [piv[i][1] for i in range(nvar)]
def det(off): return {(1<<(off+s[0]))|(1<<(off+3+s[1]))|(1<<(off+6+s[2])) for s in itertools.permutations(range(3))}
# symplectic forms on F2^6: alternating matrices as list of 6 row masks
idx=[(i,j) for i in range(6) for j in range(i+1,6)]
def mat(code):
    M=[0]*6
    for k,(i,j) in enumerate(idx):
        if code>>k&1: M[i]|=1<<j; M[j]|=1<<i
    return M
def code(M): return sum(1<<k for k,(i,j) in enumerate(idx) if M[i]>>j&1)
def rank(M):
    piv={}; r=0
    for v in M:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
def congr(M,g):   # g: list of 6 row masks ; returns g M g^T
    gM=[0]*6
    for i in range(6):
        v=0
        for k in range(6):
            if g[i]>>k&1: v^=M[k]
        gM[i]=v
    out=[0]*6
    for i in range(6):
        for j in range(6):
            if bin(gM[i]&g[j]).count('1')&1: out[i]|=1<<j
    return out
I6=[1<<i for i in range(6)]
def gens():
    G=[]
    for off in (0,3):
        t=list(I6); t[off]^=1<<(off+1); G.append(t)                       # transvection
        c=list(I6); c[off],c[off+1],c[off+2]=I6[off+1],I6[off+2],I6[off]; G.append(c)   # 3-cycle
        s=list(I6); s[off],s[off+1]=I6[off+1],I6[off]; G.append(s)          # transposition
    return G
def darboux(M):
    # returns C (list of 6 column vectors as masks) with C^T M C = J (pairs (0,1),(2,3),(4,5))
    form=lambda a,b: bin(sum((1<<i) for i in range(6) if (a>>i&1) and bin(M[i]&b).count('1')&1)).count('1')&1
    basis=[]; cand=[v for v in range(1,64)]
    space=list(range(1,64))
    def orth(vs,pool): return [x for x in pool if all(form(x,v)==0 for v in vs)]
    pool=space
    for _ in range(3):
        p=pool[0]; q=next(x for x in pool if form(p,x)==1)
        basis+=[p,q]; pool=orth([p,q],pool)
    return basis,form
if __name__=='__main__':
    t0=time.time()
    forms=[code(mat(c)) for c in range(1<<15) if rank(mat(c))==6]; print('symplectic forms',len(forms))
    S=set(forms); G=gens(); orbits=[]
    while S:
        s=S.pop(); orb={s}; stack=[s]
        while stack:
            x=stack.pop()
            for g in G:
                y=code(congr(mat(x),g))
                if y not in orb: orb.add(y); stack.append(y); S.discard(y)
        orbits.append(min(orb)); 
    print('orbits under GL3 x GL3:',len(orbits),'%.0fs'%(time.time()-t0),flush=True)
    n=18; T0=det(0)|det(9); F=[1<<0,1<<1,1<<2,1<<9,1<<10,1<<11]   # slice killers <v>, <v'>
    insts=[]
    for c in orbits:
        M=mat(c); C,form=darboux(M)
        # B = C^{-1}: rows of B are the forms in coordinates of F. Solve: find B rows b_k with sum_j B[k][j] C[j] = e_k  (C[j] column vectors)
        Cinv=invert(C,6)      # Cinv[i] = mask over k such that e_i = sum_k C[k]  => e_i expressed in basis C
        Brows=[sum(1<<i for i in range(6) if Cinv[i]>>k&1) for k in range(6)]   # row k: coefficient of e_i in ... 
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
        assert all(t&63 for t in T)
        insts.append((n,[0,1,2,3,4,5],sorted(T)))
    res=[]
    for i in range(0,len(insts),4): res+=batchN(insts[i:i+4],'r229',25,6)
    print('det_3 + det_3\', slice x slice killer, 3 pairs, all arrangements up to GL3 x GL3:',dict(collections.Counter(res)),'%.0fs'%(time.time()-t0))
