# r444b.py (round 442): stratified by (|sigma|,|L|,eps): frequency of a second yzw unit, and how many units are rows.
import sys,random
NS=int(sys.argv[3]); random.seed(int(sys.argv[4])); MODE=sys.argv[5]; sys.argv=sys.argv[:4]+['0']
exec(open('r444.py').read().split("H=Counter(); EX=[]")[0])
rowset=set(canon((0,p+a,2*p+a)) for a in range(p))
H=Counter()
cats=[(1,1),(1,2),(2,1),(2,2),(3,3)] if MODE=='a' else [(1,1)]
for (ns,nl) in cats:
  for eps in (0,1):
    for it in range(NS):
        S,X,Yg=random.sample(range(3),3)
        s,x,y=S*p+random.randrange(p),X*p+random.randrange(p),Yg*p+random.randrange(p)
        sig=random.sample([S*p+i for i in range(p) if S*p+i!=s],ns)
        L=random.sample([G*p+i for G in (X,Yg) for i in range(p) if G*p+i not in (x,y)],nl)
        Pp=[srt(s,x),srt(s,y)]; P=set()
        for sp in sig: P^={srt(sp,x),srt(sp,y)}
        for l in L: P^={srt(s,l)}
        if eps: P^={srt(x,y)}
        U,d=units([Pp,list(P)])
        H[(ns,nl,eps,len(U),sum(c in rowset for c in U))]+=1
print('p',p,'lambda',lam,'(|sig|,|L|,eps,#units,#unit rows) ->')
for k,v in sorted(H.items()): print(' ',k,v)
