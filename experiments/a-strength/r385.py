# r385.py (round 371): designed 3+3 orbit products for the shift h = (1,1): A = m1+m2+m3, B = n1+n2+n3, m_i n_i in Q_p.
# Nine monomial products classified by h-orbit class parity: (#diagonals, #junk classes).  usage: p lam [samples]
import sys,random,time
p,lam=int(sys.argv[1]),int(sys.argv[2]); NS=int(sys.argv[3]) if len(sys.argv)>3 else 0
sh=(1,1,2,(1+lam)%p)
act=lambda v,j:(v//p)*p+(v%p+j*sh[v//p])%p
cc={}
def cls(q):
    q=tuple(sorted(q)); c=cc.get(q)
    if c is None:
        T=[tuple(sorted(act(v,j) for v in q)) for j in range(p)]; c=min(T)
        for t in T: cc[t]=c
    return c
Qm=[(a,p+b,2*p+(a+b)%p,3*p+(a+lam*b)%p) for a in range(p) for b in range(p)]
diag={cls(q):(q[0]-(q[1]-p))%p for q in Qm}
splits=[]
for q in Qm:
    a,b,c,d=q
    for u,v in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))): splits+= [(u,v),(v,u)]
first=[]
seen=set()
for q in Qm:
    k=cls(q)
    if k in seen: continue
    seen.add(k); a,b,c,d=q
    for u,v in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))): first.append((u,v))
def evaluate(A,B):
    par={}
    for x in A:
        for y in B:
            if set(x)&set(y): continue
            k=cls(x+y); par[k]=par.get(k,0)^1
    S=[k for k,v in par.items() if v]; nd=sum(1 for k in S if k in diag)
    return nd,len(S)-nd,S
hist={}; best={}; t0=time.time(); rnd=random.Random(1); n=0
def gen():
    if NS:
        for _ in range(NS):
            f=rnd.choice(first); s1=rnd.choice(splits); s2=rnd.choice(splits); yield f,s1,s2
    else:
        for f in first:
            for i,s1 in enumerate(splits):
                for s2 in splits[i+1:]: yield f,s1,s2
for f,s1,s2 in gen():
    A=(f[0],s1[0],s2[0]); B=(f[1],s1[1],s2[1])
    if len(set(A))<3 or len(set(B))<3: continue
    nd,nj,S=evaluate(A,B); n+=1
    hist[(nd,nj)]=hist.get((nd,nj),0)+1
    if nj<=2 and (nd,nj) not in best: best[(nd,nj)]=(A,B)
nm=lambda v:'xyzw'[v//p]+str(v%p); fm=lambda T:' + '.join(nm(a)+nm(b) for a,b in T)
H=dict(sorted(hist.items()))
print('p',p,'lambda',lam,'products',n,'%.0fs'%(time.time()-t0))
print(' max diagonals with 0 junk:',max([d for (d,j) in H if j==0]+[0]),'| with <=1 junk:',max([d for (d,j) in H if j<=1]+[0]),'| with <=2 junk:',max([d for (d,j) in H if j<=2]+[0]),'| overall max diagonals:',max(d for d,j in H))
print(' (diagonals,junk) histogram restricted to junk<=2:',{k:v for k,v in H.items() if k[1]<=2})
for k in sorted(best):
    if k[0]>=3: print('  example',k,'(',fm(best[k][0]),')(',fm(best[k][1]),')')
