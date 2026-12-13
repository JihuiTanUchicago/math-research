# Second AI audit, run 212: proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md Sections 28.3, 29.1 (statements that are lemmas or
# that earlier audit runs corrected), written from the write-up text.  Python 3 standard library only.
# Normal form: B symmetric bilinear on F2^d, B(e_i,e_i) = e_i; M_x y = B(x,y).
#  (1) degree lemma: every indicator [M_x z = w] has ANF degree <= rank M_x (all x, all w in im M_x);
#  (2) span{h(M_x z) : x in R_2, h arbitrary} has dimension EXACTLY 1 + L + Q (write-up: lower bound; run 146: equality);
#  (3) capacity lemma: W_V = {x : row space of M_x inside V} is a subspace of dimension <= dim V;
#  (4) image-intersection lemma: im M_x cap im M_y = 0 implies B(x,y) = 0;
#  (5) the forms C_L (girth L, so 'shortest cycles have length 3 or 4' fails from d = 5), C_3 + C_3 (corank 2,
#      repaired by two kernel indicators, against 29.1), C_3 + C_3 + C_3 (corank 3: three modified witnesses needed).
import random, itertools, sys
random.seed(28212)
def rank(vs):
    piv={}; k=0
    for v in vs:
        while v:
            h=v.bit_length()
            if h not in piv: piv[h]=v; k+=1; break
            v^=piv[h]
    return k
def make(d,bee):
    n=1<<d
    col=[[0]*d for _ in range(n)]
    for x in range(n):
        for j in range(d):
            s=0
            for i in range(d):
                if x>>i&1: s^=bee[i][j]
            col[x][j]=s
    B=[[0]*n for _ in range(n)]
    for x in range(n):
        for y in range(n):
            s=0
            for j in range(d):
                if y>>j&1: s^=col[x][j]
            B[x][y]=s
    return B,col
def randform(d,p):
    bee=[[0]*d for _ in range(d)]
    for i in range(d):
        bee[i][i]=1<<i
        for j in range(i+1,d):
            w=0
            for k in range(d):
                if random.random()<p: w|=1<<k
            bee[i][j]=bee[j][i]=w
    return bee
def anfdeg(tt,d):       # tt: list of 0/1 of length 2^d
    a=list(tt)
    for i in range(d):
        for x in range(1<<d):
            if x>>i&1: a[x]^=a[x^(1<<i)]
    return max([bin(x).count('1') for x in range(1<<d) if a[x]],default=-1)
def rowsp(col,x,d):     # rows of M_x: row k has bit j = k-th coordinate of B(x,e_j)
    return [sum(((col[x][j]>>k)&1)<<j for j in range(d)) for k in range(d)]
pairs=None
def wedge(u,v,d):
    w=0
    for idx,(i,j) in enumerate(itertools.combinations(range(d),2)):
        if ((u>>i&1)&(v>>j&1))^((u>>j&1)&(v>>i&1)): w|=1<<idx
    return w
cnt=dict(forms=0,deg=0,degbad=0,spanbad=0,capbad=0,cap=0,imgbad=0,img=0,strict=0)
for d,p,F in ((3,0.5,300),(4,0.5,400),(4,0.2,300),(5,0.5,150),(5,0.15,250),(6,0.1,60),(6,0.4,30)):
    n=1<<d
    for _ in range(F):
        B,col=make(d,randform(d,p)); cnt['forms']+=1
        rk=[rank(col[x]) for x in range(n)]
        ims=[set(B[x]) for x in range(n)]
        # (1)
        for x in range(n):
            for w in ims[x]:
                cnt['deg']+=1
                if anfdeg([1 if B[x][z]==w else 0 for z in range(n)],d)>rk[x]: cnt['degbad']+=1
        # (2)
        R2=[x for x in range(n) if rk[x]<=2]
        fun=[sum((1 if B[x][z]==w else 0)<<z for z in range(n)) for x in R2 for w in ims[x]]
        L=rank([r for x in R2 for r in rowsp(col,x,d)])
        wed=[]
        for x in R2:
            if rk[x]==2:
                rs=[r for r in rowsp(col,x,d) if r]; u=rs[0]; v=[r for r in rs if r!=u][0]
                wed.append(wedge(u,v,d))
        Q=rank(wed)
        if rank(fun)!=1+L+Q: cnt['spanbad']+=1
        if 1+L+Q>len(R2): cnt['strict']+=1
        # (3)
        for dv in (1,2,3):
            if dv>=d: continue
            for _ in range(4):
                bas=[random.randrange(1,n) for _ in range(dv)]
                V=set([0])
                for b in bas: V|={v^b for v in V}
                W=[x for x in range(n) if all(r in V for r in rowsp(col,x,d))]
                cnt['cap']+=1; Ws=set(W)
                if any((a^b) not in Ws for a in W for b in W) or len(W)>len(V): cnt['capbad']+=1
        # (4)
        for x in range(1,n):
            for y in range(x+1,n):
                if ims[x]&ims[y]=={0}:
                    cnt['img']+=1
                    if B[x][y]!=0: cnt['imgbad']+=1
print('random forms',cnt['forms'],': (1) degree lemma checks',cnt['deg'],'violations',cnt['degbad'],
      '; (2) dim span != 1+L+Q in',cnt['spanbad'],'forms (1+L+Q > N_2 in',cnt['strict'],'forms)',
      '; (3) capacity checks',cnt['cap'],'violations',cnt['capbad'],'; (4) image-intersection pairs',cnt['img'],'violations',cnt['imgbad'])
sys.stdout.flush()
# (5) cyclic blocks
def CL(L):
    bee=[[0]*L for _ in range(L)]
    for i in range(L):
        bee[i][i]=1<<i; j=(i+1)%L; bee[i][j]=bee[j][i]=1<<i
    return bee
def dsum(bs):
    d=sum(len(b) for b in bs); bee=[[0]*d for _ in range(d)]; o=0
    for b in bs:
        for i in range(len(b)):
            for j in range(len(b)): bee[o+i][o+j]=b[i][j]<<o
        o+=len(b)
    return bee
def analyse(name,bee,full):
    d=len(bee); n=1<<d; B,col=make(d,bee)
    assert all(B[x][x]==x for x in range(n))
    R2=[x for x in range(n) if rank(col[x])<=2]; m=len(R2)
    rows=[sum((1 if B[x][y]==x else 0)<<j for j,y in enumerate(R2)) for x in R2]
    arc=[[j for j,y in enumerate(R2) if y!=x and x and B[x][y]==x] for x in R2]
    g=0
    for s in range(m):          # BFS girth
        dist={s:0}; q=[s]
        while q:
            a=q.pop(0)
            for b in arc[a]:
                if b==s: g=min(g,dist[a]+1) if g else dist[a]+1
                elif b not in dist: dist[b]=dist[a]+1; q.append(b)
    cor=m-rank(rows); out=[name,'d',d,'|R_2|',m,'girth',g,'corank N',cor]
    if full:
        cand=[]
        for i,x in enumerate(R2):
            if x and rank(col[x])==2: cand.append((i,sum((1 if B[x][y]==0 else 0)<<j for j,y in enumerate(R2))))
        ok=0
        for sub in itertools.combinations(cand,cor):
            nr=list(rows)
            for i,r in sub: nr[i]=r
            if rank(nr)==m: ok+=1
        out+=['choices of',cor,'kernel indicators at rank-2 fibres that make N invertible:',ok]
    print(*out)
for L in (3,4,5,6,7,8): analyse('C_%d'%L,CL(L),True)
analyse('C_3 + C_3',dsum([CL(3),CL(3)]),True)
analyse('C_3 + C_4',dsum([CL(3),CL(4)]),True)
analyse('C_3 + C_3 + C_3',dsum([CL(3)]*3),True)
# (6) Section 29.2 (F384, F385) on one triangle (3 edge variables), exact rationals, all 256 Boolean functions:
#     W_j = sum of the Fourier coefficients of F = (-1)^f at level j; A_1 = sum of |hat F(e)|.
from fractions import Fraction
m=3; best={}
for tt in range(1<<(1<<m)):
    f=[(tt>>z)&1 for z in range(1<<m)]
    deg=anfdeg(f,m)
    hat={}
    for S in range(1<<m):
        hat[S]=Fraction(sum((-1)**(f[z]^(bin(z&S).count('1')&1)) for z in range(1<<m)),1<<m)
    W1=sum(hat[S] for S in hat if bin(S).count('1')==1); W2=sum(hat[S] for S in hat if bin(S).count('1')==2)
    A1=sum(abs(hat[S]) for S in hat if bin(S).count('1')==1)
    rdeg=max(bin(S).count('1') for S in hat if hat[S]!=0)
    for D in (1,2,3):
        if 0<=deg<=D or deg==-1:
            b=best.setdefault(D,dict(w2=0,w2a0=0,rdeg=0,w1=0,ratio=0))
            b['w2']=max(b['w2'],abs(W2)); b['w1']=max(b['w1'],abs(W1)); b['rdeg']=max(b['rdeg'],rdeg)
            if A1==0: b['w2a0']=max(b['w2a0'],abs(W2))
            else: b['ratio']=max(b['ratio'],abs(W2)/A1)
for D in (1,2,3):
    b=best[D]; print('(6) triangle, F2-degree <=',D,': max real degree',b['rdeg'],'; max |W_1|',b['w1'],'; max |W_2|',b['w2'],'; max |W_2| with A_1 = 0:',b['w2a0'],'; max |W_2|/A_1:',b['ratio'])
