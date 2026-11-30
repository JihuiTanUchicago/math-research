from itertools import product,combinations

def search(p,lam):
    V=lambda g,i:g*p+i%p
    T=lambda a,b:[V(0,b),V(1,a+b),V(2,a+lam*b)]
    inv=pow(lam,-1,p)
    pairs={q:i for i,q in enumerate(combinations(range(3*p),2))}
    bit=lambda a,b:1<<pairs[tuple(sorted((a,b)))] if a!=b else 0
    opts=[]
    for i in range(p):
        row=[];t=T(0,i)
        for g,s in enumerate((0,-1,-inv)):
            j=(i+s)%p;u=t[g];t1=T(1,j);assert t1[g]==u
            q=[t[k] for k in range(3) if k!=g];r=[t1[k] for k in range(3) if k!=g]
            for sw in (0,1):
                a,b=q;d,c=r[sw],r[1-sw]
                row.append((j,bit(a,d)^bit(b,c),(u,a,b,c,d)))
        opts.append(row)
    def enumerate_(lo,hi):
        def rec(i,used,res,sol):
            if i==hi:yield used,res,sol;return
            for j,v,q in opts[i]:
                if used>>j&1:continue
                yield from rec(i+1,used|(1<<j),res^v,sol+[q])
        yield from rec(lo,0,0,[])
    m=p//2;left={(b,r):s for b,r,s in enumerate_(0,m)};n=0;sol=None
    for b,r,s in enumerate_(m,p):
        n+=1;k=((1<<p)-1)^b,r
        if k in left:sol=left[k]+s;break
    print('local pairs',p,lam,'left states',len(left),'right states tested',n,'found',sol is not None,flush=True)
    if sol:
        x,y=3*p,3*p+1;pair=lambda a,b:(1<<a)|(1<<b)
        F=[({pair(u,a),pair(x,d),pair(y,c)},{pair(u,d),pair(x,b),pair(y,a)}) for u,a,b,c,d in sol]
        R=set()
        for A,B in F:
            for a,b in product(A,B):
                if not a&b:R^={a|b}
        target={sum(1<<i for i in T(a,b))|(1<<(3*p+a)) for a,b in product(range(2),range(p))}
        assert R==target
        print('verified',p,lam,sol,flush=True)
    return sol
if __name__=='__main__':
    for p in (5,7,11,13):
        for lam in (2,3):search(p,lam)
