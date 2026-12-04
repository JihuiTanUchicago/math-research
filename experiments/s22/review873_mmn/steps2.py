import random
p=10007
def det(M):
    M=[r[:] for r in M]; n=len(M); d=1
    for c in range(n):
        piv=next((r for r in range(c,n) if M[r][c]%p),None)
        if piv is None: return 0
        if piv!=c: M[c],M[piv]=M[piv],M[c]; d=-d
        d=d*M[c][c]%p; inv=pow(M[c][c],-1,p)
        for r in range(c+1,n):
            f=M[r][c]*inv%p
            if f: M[r]=[(a-f*b)%p for a,b in zip(M[r],M[c])]
    return d%p
def mm(A,B): return [[sum(A[i][k]*B[k][j] for k in range(len(B)))%p for j in range(len(B[0]))] for i in range(len(A))]
def interp(xs,ys):
    # returns coeff list low->high
    n=len(xs); res=[0]*n
    for i in range(n):
        num=[1]; den=1
        for j in range(n):
            if j==i: continue
            num=[( (num[k-1] if k>0 else 0) - xs[j]*(num[k] if k<len(num) else 0))%p for k in range(len(num)+1)]
            den=den*(xs[i]-xs[j])%p
        c=ys[i]*pow(den,-1,p)%p
        res=[(a+c*b)%p for a,b in zip(res,num)]
    return res
def prem(f,g):
    f=f[:]; 
    while g and g[-1]==0: g=g[:-1]
    ig=pow(g[-1],-1,p)
    while len(f)>=len(g):
        c=f[-1]*ig%p; s=len(f)-len(g)
        for k in range(len(g)): f[s+k]=(f[s+k]-c*g[k])%p
        f.pop()
    return [x for x in f]
def test(n,r,trials):
    bad=0
    for _ in range(trials):
        X=[[random.randrange(p) for _ in range(r)] for _ in range(n*n)]
        Z=[[random.randrange(p) for _ in range(r)] for _ in range(n*n)]
        P0=[[random.randrange(p) for _ in range(n)] for _ in range(n)]; P1=[[random.randrange(p) for _ in range(n)] for _ in range(n)]
        XT=[list(c) for c in zip(*X)]
        xs=list(range(1,r+2)); fy=[]; gy=[]
        for x in xs:
            Phi=[[(P0[i][j]+x*P1[i][j])%p for j in range(n)] for i in range(n)]
            D=[[0]*(n*n) for _ in range(n*n)]
            for G in range(n):
                for i in range(n):
                    for j in range(n): D[G*n+i][G*n+j]=Phi[i][j]
            fy.append(det(mm(mm(XT,D),Z))); gy.append(det(Phi))
        f=interp(xs,fy); g=interp(xs[:n+1],gy[:n+1])
        if any(prem(f,g)): bad+=1
    return bad
random.seed(2)
print("Step1 n=4 r=13 p=10007 non-divisible:",test(4,13,5),"of 5")
print("control n=4 r=12 non-divisible:",test(4,12,3),"of 3")
