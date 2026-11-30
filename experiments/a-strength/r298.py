# independent implementation of Lemma 3.4 (PROOF_2C5.md), written from the statement only
import sys,json,random,itertools,subprocess,os,time,collections
C5=[(i,(i+1)%5) for i in range(5)]
TC5=[(1<<e)|(1<<(5+v))|(1<<(5+w)) for e,(v,w) in enumerate(C5)]
TT=TC5+[t<<10 for t in TC5]
def newcoords(g):
    """rows = new variables as masks over old ones: g_0..g_7 then 12 old variables completing a basis.
    returns for each old variable its mask over the new variables."""
    rows=list(g)
    def rank(vs):
        b={}
        for v in vs:
            while v:
                h=v.bit_length()-1
                if h in b: v^=b[h]
                else: b[h]=v; break
            else: return None
        return b
    assert rank(rows) is not None
    for i in range(20):
        if len(rows)==20: break
        if rank(rows+[1<<i]) is not None: rows.append(1<<i)
    # invert: solve old_i = sum a_j rows_j
    aug=[(rows[j],1<<j) for j in range(20)]; piv={}
    for r,c in aug:
        while r:
            h=r.bit_length()-1
            if h in piv: r^=piv[h][0]; c^=piv[h][1]
            else: piv[h]=(r,c); break
    out=[]
    for i in range(20):
        r=1<<i; c=0
        while r:
            h=r.bit_length()-1; r^=piv[h][0]; c^=piv[h][1]
        out.append(c)
    return out
def mul(P,Q):
    R=set()
    for a in P:
        for b in Q:
            if a&b==0: R^={a|b}
    return R
def convert(g):
    img=newcoords(g); T=set()
    for mono in TT:
        P={0}
        for i in range(20):
            if mono>>i&1: P=mul(P,{1<<j for j in range(20) if img[i]>>j&1})
        T^=P
    return T
def parts(T):
    assert all(m&255 for m in T)
    C=[{m>>8 for m in T if m&255==1<<k} for k in range(8)]
    tau={}
    for m in T:
        ks=[k for k in range(8) if m>>k&1]
        if len(ks)==2: tau.setdefault((ks[0],ks[1]),set()).add(m>>8)
    return C,tau
def solvable(cols,target):
    basis={}
    for v in cols:
        while v:
            h=v.bit_length()-1
            if h in basis: v^=basis[h]
            else: basis[h]=v; break
    v=target
    while v:
        h=v.bit_length()-1
        if h in basis: v^=basis[h]
        else: return False
    return True
def nullspace(cols):
    # combinations of cols summing to 0
    basis={}; null=[]
    for i,v in enumerate(cols):
        c=1<<i
        while v:
            h=v.bit_length()-1
            if h in basis: v^=basis[h][0]; c^=basis[h][1]
            else: basis[h]=(v,c); break
        else: null.append(c)
    return null
IDX=[(k,l) for k in range(8) for l in range(k+1,8)]
def fo_kernel(C):
    mon={}; enc=lambda s: sum(1<<mon.setdefault(q,len(mon)) for q in s)
    return nullspace([enc(mul(C[k],C[l])) for k,l in IDX])
def Bof(code):
    B=[[0]*8 for _ in range(8)]
    for i,(k,l) in enumerate(IDX):
        if code>>i&1: B[k][l]=B[l][k]=1
    return B
def rank8(B):
    M=[sum(B[i][j]<<j for j in range(8)) for i in range(8)]; r=0
    for c in range(8):
        p=next((i for i in range(r,8) if M[i]>>c&1),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(8):
            if i!=r and M[i]>>c&1: M[i]^=M[r]
        r+=1
    return r
def second_order(C,tau,B):
    D=[set() for _ in range(8)]
    for k in range(8):
        for j in range(8):
            if B[j][k]: D[k]^=C[j]
    mon={}
    def enc(l,s): return sum(1<<mon.setdefault((l,q),len(mon)) for q in s)
    cols=[]
    for a in range(8):
        for b in range(a,8):
            for v in range(12):
                x={1<<v}
                if a==b: cols.append(enc(a,mul(x,D[a])))
                else: cols.append(enc(a,mul(x,D[b]))^enc(b,mul(x,D[a])))
    target=0
    for l in range(8):
        for k in range(l):
            if (k,l) in tau: target^=enc(l,mul(tau[(k,l)],D[k]))
    return solvable(cols,target)
if __name__=='__main__':
    t0=time.time(); rnd=random.Random(298)
    S=json.load(open('r273_side4.json')); L=json.load(open('r275_list.json'))['list']
    def setup(i,j):
        g=list(S[i]['k'])+[z<<10 for z in S[j]['k']]; T=convert(g); return parts(T)
    # (i) survivors must pass
    okc=0; smp=L
    for i,j,c in smp:
        C,tau=setup(i,j); B=Bof(c); ker=fo_kernel(C)
        mon={}; e=lambda s: sum(1<<mon.setdefault(q,len(mon)) for q in s); P=0
        for q,(k,l) in enumerate(IDX):
            if c>>q&1: P^=e(mul(C[k],C[l]))
        okc+= (P==0 and rank8(B)==8 and second_order(C,tau,B))
    print('(i) survivors from r275_list: first order + rank 8 + second order PASS in',okc,"of %d  t=%.0f"%(len(L),time.time()-t0),flush=True)
    # (ii) random rank-8 first-order solutions versus the list (list = all rank-8 members of passing classes)
    passset=collections.defaultdict(set)
    for i,j,c in L: passset[(i,j)].add(c)
    pairs=sorted(passset)
    c00=[i for i,s in enumerate(S) if s['cls']==[0,0]]; dep=[i for i,s in enumerate(S) if s['cls'][0]>0]
    reps=json.load(open('r274_reps.json')) if os.path.exists('r274_reps.json') else None
    pairs+= [tuple(rnd.sample(c00,2)) for _ in range(20)]+[tuple(rnd.sample(dep,2)) for _ in range(150)]
    tot=agree=npass=0; used=0
    for i,j in pairs:
        C,tau=setup(i,j); ker=fo_kernel(C); got=[]
        for _ in range(4000):
            if len(got)>=25: break
            c=0
            for v in ker:
                if rnd.random()<0.5: c^=v
            if c and rank8(Bof(c))==8 and c not in got: got.append(c)
        if not got: continue
        used+=1
        for c in got:
            mine=second_order(C,tau,Bof(c)); ref=(c in passset.get((i,j),()))
            tot+=1; agree+=(mine==ref); npass+=mine
            if mine!=ref: print('DISAGREE',i,j,c,mine,ref,flush=True)
    print('(ii) pairs with rank-8 solutions',used,'of',len(pairs),'| sampled B',tot,'| agree with so8-derived list',agree,'| passes among them',npass,' t=%.0f'%(time.time()-t0))
