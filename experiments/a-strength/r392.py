# r392.py (round 376): r391.py reading any decomposition from a witness json (p, lambda, products) instead of LB34.
# usage: python3 r392.py witness.json iterations seed temp timelimit [out.json]
# r391.py (round 375): reduce the corrections of LB34 (lambda = 2) by re-choosing the x-linear parts inside the kernel
# of the row criterion. Base orbit products (A_i, B_i): A_i = sum_a x_a l_{i,a} + P'_i, B_i = sum_a x_a m_{i,a} + P_i.
# For every row a the vector (l_{i,a}, m_{i,a})_i may be changed by any element of
# K = {(l_i, m_i)_i : sum_i Tr(l_i P_i + m_i P'_i) = 0}; the x-degree-2 residual is sum_{a<a'} x_a x_a' N_{aa'},
# N_{aa'} = sum_i Tr(l_{i,a} m_{i,a'} + l_{i,a'} m_{i,a}); corrections needed = rank of the flattening (rows a<a').
# Local search (optional annealing) over kernel choices minimizes that rank.  usage: python3 r391.py p iterations seed [temp] [timelimit]
import sys,random,time
sys.path.insert(0,'/home/claude/math-research/experiments/exterior-lb/r034_generalization')
import json,re
SRC=sys.argv[1]; d=json.load(open(SRC)); p=d['p']; lam=d['lambda']
IT=int(sys.argv[2]); rnd=random.Random(int(sys.argv[3]))
nW=3*p                                # W variables: index p..4p-1 in the 4p numbering; local index v-p
def gact(m,j):                        # g^j on a bitmask monomial (x fixed, y+1, z+1, w+2)
    out=0
    for b in range(4*p):
        if m>>b&1:
            G=b//p; s=(0,1,1,lam)[G]; out|=1<<(G*p+(b%p+j*s)%p)
    return out
def tomask(st):
    m=0
    for t in re.findall(r'[xyzw]\d+',st): m|=1<<('xyzw'.index(t[0])*p+int(t[1:]))
    return m
F=[([tomask(x) for x in A],[tomask(x) for x in B]) for A,B in d['products']]
xm=(1<<p)-1
def xdeg(m): return bin(m&xm).count('1')
orb=[(A,B) for A,B in F if not ({xdeg(m) for m in A}|{xdeg(m) for m in B})<={0,2} or ({xdeg(m) for m in A}!={2} and {xdeg(m) for m in B}!={2})]
corr=[(A,B) for A,B in F if (A,B) not in orb]
# group into g-orbits and pick bases
key=lambda A,B:(frozenset(A),frozenset(B))
rem={key(A,B) for A,B in orb}; bases=[]
while rem:
    A,B=next(iter(rem)); bases.append((set(A),set(B)))
    for j in range(p): rem.discard((frozenset(gact(m,j) for m in A),frozenset(gact(m,j) for m in B)))
k=len(bases)
def split(S):
    lin={a:0 for a in range(p)}; pure=set()
    for m in S:
        if m&xm:
            a=(m&xm).bit_length()-1; t=(m>>p).bit_length()-1; lin[a]^=1<<t
        else: pure.add(m>>p)
    return lin,pure
L=[];M=[];PP=[];PPp=[]
for A,B in bases:
    la,pa=split(A); mb,pb=split(B); L.append(la); M.append(mb); PPp.append(pa); PP.append(pb)
# cubic orbit classes of t*q (t a W variable, q a pure quadric monomial), local W indexing
def wact(m,j):
    out=0
    for b in range(nW):
        if m>>b&1:
            G=b//p+1; s=(0,1,1,lam)[G]; out|=1<<((G-1)*p+(b%p+j*s)%p)
    return out
ccache={}
def ccls(m):
    c=ccache.get(m)
    if c is None:
        T=[wact(m,j) for j in range(p)]; c=min(T)
        for t in T: ccache[t]=c
    return c
# linear map Phi: (l_i, m_i)_i -> orbit classes; coordinates: 2*k*nW bits
cid={}
def col(idx):
    i,side,t=idx//(2*nW),(idx//nW)%2,idx%nW
    Q=PP[i] if side==0 else PPp[i]
    v=0
    for q in Q:
        if q>>t&1: continue
        c=ccls(q|(1<<t))
        if c not in cid: cid[c]=len(cid)
        v^=1<<cid[c]
    return v
ncoord=2*k*nW; cols=[col(i) for i in range(ncoord)]
# kernel basis of Phi (vectors over coordinates) by elimination
piv=[]   # (vec, comb)
kernel=[]
for i in range(ncoord):
    v=cols[i]; comb=1<<i
    for pv,pc in piv:
        if v^pv<v: v^=pv; comb^=pc
    if v: piv.append((v,comb)); piv.sort(key=lambda t:-t[0])
    else: kernel.append(comb)
D=len(kernel)
def unpack(vec):   # vec over coordinates -> (l_i, m_i) bitmasks in local W
    out=[]
    for i in range(k):
        l=(vec>>(2*i*nW))&((1<<nW)-1); m=(vec>>((2*i+1)*nW))&((1<<nW)-1); out.append((l,m))
    return out
def pack(rowvals):
    v=0
    for i,(l,m) in enumerate(rowvals): v|=l<<(2*i*nW); v|=m<<((2*i+1)*nW)
    return v
base_vec=[pack([(L[i][a],M[i][a]) for i in range(k)]) for a in range(p)]
def Ntr(l,m):      # Tr(l m) for linear forms l, m over local W: set of quadric orbit-monomials (all translates)
    out=set()
    for s in range(nW):
        if not l>>s&1: continue
        for t in range(nW):
            if not m>>t&1 or s==t: continue
            q=(1<<s)|(1<<t)
            for j in range(p): out^={wact(q,j)}
    return out
def rank_of(vecs):
    rows=[unpack(v) for v in vecs]
    mats=[]
    for a in range(p):
        for b in range(a+1,p):
            N=set()
            for i in range(k):
                N^=Ntr(rows[a][i][0],rows[b][i][1]); N^=Ntr(rows[b][i][0],rows[a][i][1])
            mats.append(N)
    qid={}; basis=[]
    for N in mats:
        v=0
        for q in N:
            if q not in qid: qid[q]=len(qid)
            v^=1<<qid[q]
        for b in basis: v=min(v,v^b)
        if v: basis.append(v); basis.sort(reverse=True)
    return len(basis)
cur=list(base_vec); r0=rank_of(cur); best=r0; curr=r0; bestvec=list(cur); t0=time.time(); TEMP=float(sys.argv[4]) if len(sys.argv)>4 else 0.0; TL=float(sys.argv[5]) if len(sys.argv)>5 else 1e9
print('p',p,'orbit bases',k,'LB34 corrections',len(corr),'kernel dim',D,'initial residual rank',r0,flush=True)
for it in range(IT):
    rowsch=rnd.sample(range(p),rnd.choice((1,1,1,2,3))); olds={a:cur[a] for a in rowsch}
    for a in rowsch:
        cur[a]^=kernel[rnd.randrange(D)]
        if rnd.random()<0.5: cur[a]^=kernel[rnd.randrange(D)]
    r=rank_of(cur)
    if r<=curr or rnd.random()<TEMP:
        curr=r
        if r<best: print('  iteration',it,'rank',r,'%.0fs'%(time.time()-t0),flush=True); best=r; bestvec=list(cur)
    else:
        for a in rowsch: cur[a]=olds[a]
    if time.time()-t0>TL: print('time limit at iteration',it); break
print('p',p,'final best rank',best,'-> total products',k*p+best,'(LB34',len(F),')')
# ---- witness: full decomposition from bestvec (orbit products + rank-factorized corrections) ----
if len(sys.argv)>6:
    import json
    rows=[unpack(v) for v in bestvec]
    def g4(m,j):
        out=0
        for b in range(4*p):
            if m>>b&1:
                G=b//p; s=(0,1,1,lam)[G]; out|=1<<(G*p+(b%p+j*s)%p)
        return out
    prods=[]
    for i in range(k):
        A={(1<<a)|(1<<(p+t)) for a in range(p) for t in range(nW) if rows[a][i][0]>>t&1}
        B={(1<<a)|(1<<(p+t)) for a in range(p) for t in range(nW) if rows[a][i][1]>>t&1}
        A^={q<<p for q in PPp[i]}; B^={q<<p for q in PP[i]}
        for j in range(p): prods.append(({g4(m,j) for m in A},{g4(m,j) for m in B}))
    tot=set()
    for A,B in prods:
        for a in A:
            for b in B:
                if not a&b: tot^={a|b}
    Q=set()
    for a in range(p):
        for b in range(p): Q.add((1<<a)|(1<<(p+b))|(1<<(2*p+(a+b)%p))|(1<<(3*p+(a+lam*b)%p)))
    R=tot^Q
    assert all(bin(q&xm).count('1')==2 for q in R), 'residual not of x-degree 2'
    rowsR={}
    for q in R: rowsR.setdefault(q&xm,set()).symmetric_difference_update({q>>p})
    pid={}; inv=[]
    for xs in rowsR:
        for c in rowsR[xs]:
            if c not in pid: pid[c]=len(pid); inv.append(c)
    basis=[]   # (vec, set of basis-row labels)
    rowcomb={}
    for xs in rowsR:
        v=sum(1<<pid[c] for c in rowsR[xs]); comb=set()
        for bi,(bv,_) in enumerate(basis):
            if v>>(bv.bit_length()-1)&1: v^=bv; comb^={bi}
        if v:
            # keep basis in echelon form: reduce existing basis vectors by the new pivot
            hb=v.bit_length()-1
            for bj in range(len(basis)):
                if basis[bj][0]>>hb&1: basis[bj]=(basis[bj][0]^v,basis[bj][1])
            basis.append((v,None)); comb^={len(basis)-1}
        rowcomb[xs]=comb
    # recompute combinations against the final basis by solving each row afresh
    piv=[(bv.bit_length()-1,bi) for bi,(bv,_) in enumerate(basis)]
    corr=[]
    xi=[set() for _ in basis]
    for xs in rowsR:
        v=sum(1<<pid[c] for c in rowsR[xs])
        for hb,bi in sorted(piv,reverse=True):
            if v>>hb&1: v^=basis[bi][0]; xi[bi]^={xs}
        assert v==0
    for bi,(bv,_) in enumerate(basis):
        E={inv[t]<<p for t in range(len(inv)) if bv>>t&1}
        corr.append((xi[bi],E))
    allp=prods+corr
    nm=lambda b:'xyzw'[b//p]+str(b%p)
    out=[[sorted(''.join(nm(b) for b in range(4*p) if m>>b&1) for m in A),sorted(''.join(nm(b) for b in range(4*p) if m>>b&1) for m in B)] for A,B in allp]
    fn=sys.argv[6]; json.dump({'p':p,'lambda':lam,'products':out},open(fn,'w'))
    print('witness written',fn,'products',len(allp))
