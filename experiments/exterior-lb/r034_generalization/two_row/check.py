from itertools import product

def mul(A,B):
    R=set()
    for a,b in product(A,B):
        if not a&b:R.symmetric_difference_update((a|b,))
    return R

def add_products(F):
    R=set()
    for a,b in F:R^=mul(a,b)
    return R

def rank(vs):
    B={}
    for v in vs:
        while v:
            i=v.bit_length()-1
            if i not in B:B[i]=v;break
            v^=B[i]
    return len(B)

def mask(S):return sum(1<<v for v in S)

for p in (5,7,11):
    x=1<<(3*p)
    v=lambda g,i:1<<(g*p+i)
    target={x|v(0,i)|v(1,i)|v(2,i) for i in range(p)}
    for j in range(p+1):
        F=[]
        for i in range(p):
            u,vv,w=(v(g,i) for g in range(3))
            F.append(({u|vv,x|vv},{u|w}) if i<j else ({x|u},{vv|w}))
        assert add_products(F)==target
        rho=rank(mask({q for q in a if not q&x}) for pair in F for a in pair)
        assert rho==p+j
    print('single row p',p,'all pure projection dimensions',list(range(p,2*p+1)),'verified')

for p in (5,7,11,13):
    v=lambda g,i:1<<(g*p+i%p)
    h=pow(2,-1,p)
    for lam in (2,3):
        F=[({v(1,b)|v(3,lam*b),v(0,0)|v(2,b+h),v(0,1)|v(1,b-h)}, {v(3,lam*b)|v(2,b+h),v(0,0)|v(2,b),v(0,1)|v(1,b)}) for b in range(p)]
        target={v(0,a)|v(1,b)|v(2,a+b)|v(3,a+lam*b) for a,b in product(range(2),range(p))}
        R=add_products(F)
        assert (R==target)==(lam*h%p==1)
        print('literal LB39 p',p,'lambda',lam,'matches',R==target,'symmetric difference',len(R^target))
        if p==5 and lam==2:
            def change(m):
                z=0
                for g,i in product(range(4),range(p)):
                    if m&v(g,i):z|=v([0,1,3,2][g],2*i if g==1 else i)
                return z
            G=[({change(m) for m in a},{change(m) for m in b}) for a,b in F]
            tar={v(0,a)|v(1,b)|v(2,a+b)|v(3,a+3*b) for a,b in product(range(2),range(p))}
            assert add_products(G)==tar
            print('p5 lambda3 verified via swapping z,w and scaling y, products',len(G))
