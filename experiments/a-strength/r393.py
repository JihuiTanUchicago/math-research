# r393.py (round 377): EXACT minimal correction rank by SAT over kernel choices (CryptoMiniSat).
# usage: python3 r393.py witness.json r timelimit [out.json]
# (setup copied from r392.py)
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
R=int(sys.argv[2]); TLIM=float(sys.argv[3]); rnd=random.Random(1)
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

import pycryptosat
S=pycryptosat.Solver(threads=1,time_limit=TLIM); nv=[0]
def new(): nv[0]+=1; return nv[0]
def AND(x,y):
    z=new(); S.add_clause([-z,x]); S.add_clause([-z,y]); S.add_clause([z,-x,-y]); return z
TRUE=new(); S.add_clause([TRUE])
# kernel coordinates per row
cvar=[[new() for _ in range(D)] for a in range(p)]
import os
allowed=set(range(p))
if os.environ.get('R393_ROWS') is not None:
    allowed={int(x) for x in os.environ['R393_ROWS'].split(',') if x!=''}
    for a in range(p):
        if a not in allowed:
            for v in cvar[a]: S.add_clause([-v])
# coordinate variables of l_{i,a}, m_{i,a}: lit or constant; build as XOR definitions
coordvar={}
for a in range(p):
    for c in range(ncoord):
        terms=[cvar[a][t] for t in range(D) if kernel[t]>>c&1] if (os.environ.get('R393_ROWS') is None or a in allowed) else []
        const=(base_vec[a]>>c)&1
        if not terms: coordvar[(a,c)]=TRUE if const else None; continue
        v=new(); S.add_xor_clause(terms+[v],bool(const)); coordvar[(a,c)]=v
if os.environ.get('R393_MAXDELTA'):
    from pysat.card import CardEnc,EncType
    lits=[]
    for a in sorted(allowed):
        for c in range(ncoord):
            v=coordvar[(a,c)]
            if v is None or v==TRUE: continue
            lits.append(-v if (base_vec[a]>>c)&1 else v)
    cnf=CardEnc.atmost(lits=lits,bound=int(os.environ['R393_MAXDELTA']),top_id=nv[0],encoding=EncType.seqcounter)
    for cl in cnf.clauses: S.add_clause(cl)
    nv[0]=max(nv[0],cnf.nv)
def lvar(a,i,s): return coordvar[(a,2*i*nW+s)]
def mvar(a,i,t): return coordvar[(a,(2*i+1)*nW+t)]
# quadric classes of W pairs (s,t)
qcls={}; pairs_of={}
for s in range(nW):
    for t in range(nW):
        if s==t: continue
        c=ccls((1<<s)|(1<<t)) if False else min(wact((1<<s)|(1<<t),j) for j in range(p))
        pairs_of.setdefault(c,[]).append((s,t))
classes=list(pairs_of)
xi=[{} for _ in range(R)]; E=[[new() for _ in classes] for _ in range(R)]
neq=0
for a in range(p):
    for b in range(a+1,p):
        for k_ in range(R): xi[k_][(a,b)]=new()
        for ci,cl in enumerate(classes):
            terms=[]
            for i in range(k):
                for (s,t) in pairs_of[cl]:
                    for (u,v) in ((lvar(a,i,s),mvar(b,i,t)),(lvar(b,i,s),mvar(a,i,t))):
                        if u is None or v is None: continue
                        if u==TRUE and v==TRUE: terms.append(TRUE)
                        elif u==TRUE: terms.append(v)
                        elif v==TRUE: terms.append(u)
                        else: terms.append(AND(u,v))
            for k_ in range(R): terms.append(AND(xi[k_][(a,b)],E[k_][ci]))
            # remove duplicate TRUE pairs
            cnt=terms.count(TRUE); terms=[x for x in terms if x!=TRUE]
            if terms: S.add_xor_clause(terms,bool(cnt%2)); neq+=1
            elif cnt%2: S.add_clause([])
t0=time.time(); sat,sol=S.solve()
print('file',SRC,'p',p,'lambda',lam,'orbit bases',k,'kernel dim',D,'rank <=',R,'vars',nv[0],'equations',neq,'->',{True:'SAT',False:'UNSAT',None:'UNKNOWN'}[sat],'%.0fs'%(time.time()-t0),'| total would be',k*p+R,flush=True)
if sat and len(sys.argv)>4:
    bestvec=[base_vec[a]^sum(kernel[t] for t in range(D) if sol[cvar[a][t]]) for a in range(p)]
    if os.environ.get('R393_SHOWDELTA'):
        nmW=lambda b:'yzw'[b//p]+str(b%p)
        for a in sorted(allowed):
            for i in range(k):
                for side,nmS in ((0,'l'),(1,'m')):
                    for t in range(nW):
                        c=(2*i+side)*nW+t
                        if ((bestvec[a]^base_vec[a])>>c)&1:
                            print('  delta row',a,'base',i,nmS,nmW(t),'| pure parts of base',i,': P=',sorted(''.join(nmW(b) for b in range(nW) if q>>b&1) for q in PP[i]),"P'=",sorted(''.join(nmW(b) for b in range(nW) if q>>b&1) for q in PPp[i]))

# ---- witness: full decomposition from bestvec (orbit products + rank-factorized corrections) ----
if sat and len(sys.argv)>4:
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
    fn=sys.argv[4]; json.dump({'p':p,'lambda':lam,'products':out},open(fn,'w'))
    print('witness written',fn,'products',len(allp))
