# Test A: step 5 of R008 (Lemmas X1-X3) on planted instances. V = X + O, X = bits 0..6, O = bits 7..9.
import random,itertools
def mul(P,Q):
    R=set()
    for a in P:
        for b in Q:
            if a&b==0: R^={a|b}
    return R
DX=7; DO=3; n=DX+DO; XM=(1<<DX)-1
rnd=random.Random(318); q2=[(1<<i)|(1<<j) for i in range(n) for j in range(i+1,n)]
lin=lambda v:{1<<i for i in range(n) if v>>i&1}
stats={'X2 holds':0,'(4,0) holds':0,'unique':0,'unique and true':0,'unique but WRONG':0,'not unique':0}; trials=200
for _ in range(trials):
    m=4
    G=[set(rnd.sample(q2,rnd.randint(4,12))) for _ in range(m)]
    M=[[0]*m for _ in range(m)]
    while not any(any(r) for r in M):
        for i in range(m):
            for j in range(i+1,m): M[i][j]=M[j][i]=rnd.randint(0,1)
    uv=[]
    for j in range(m):
        while True:
            u=rnd.randrange(1,1<<DX); v=rnd.randrange(1,1<<DX)
            if u!=v: break
        uv.append((u,v))
    L=[(rnd.randrange(1<<DO)<<DX, rnd.randrange(1<<DO)<<DX) for _ in range(m)]   # L(u), L(v) in O
    e=[mul(lin(u),lin(v)) for u,v in uv]
    E=[mul(lin(u^Lu),lin(v^Lv)) for (u,v),(Lu,Lv) in zip(uv,L)]
    F=[G[j]^E[j] for j in range(m)]
    Q=set()
    for i in range(m):
        for j in range(i+1,m):
            if M[i][j]: Q^=mul(F[i],F[j])
    FX=[{t for t in G[j] if t&~XM==0}^e[j] for j in range(m)]
    # (4,0)
    Q40=set()
    for i in range(m):
        for j in range(i+1,m):
            if M[i][j]: Q40^=mul(FX[i],FX[j])
    stats['(4,0) holds']+= Q40=={t for t in Q if t&~XM==0}
    def JX(l):    # l: list of (l(u), l(v)) bits
        out=set()
        for i in range(m):
            for j in range(m):
                if M[i][j]:
                    a=set()
                    if l[j][0]: a^=lin(uv[j][1])
                    if l[j][1]: a^=lin(uv[j][0])
                    out^=mul(FX[i],a)
        return out
    okall=True; uniq=True; true=True
    for k in range(DO):
        ok_bit=1<<(DX+k)
        Qk={t^ok_bit for t in Q if t&~XM==ok_bit}
        g=[{t^ok_bit for t in G[j] if t&~XM==ok_bit} for j in range(m)]
        b=set(Qk)
        for i in range(m):
            for j in range(m):
                if M[i][j]: b^=mul(FX[i],g[j])
        ltrue=[(L[j][0]>>(DX+k)&1, L[j][1]>>(DX+k)&1) for j in range(m)]
        okall&= JX(ltrue)==b
        sols=[]
        for code in range(1<<(2*m)):
            l=[(code>>(2*j)&1, code>>(2*j+1)&1) for j in range(m)]
            if JX(l)==b: sols.append(l)
        if len(sols)!=1: uniq=False
        elif sols[0]!=ltrue: true=False
    stats['X2 holds']+=okall
    if uniq:
        stats['unique']+=1
        if true: stats['unique and true']+=1
        else: stats['unique but WRONG']+=1
    else: stats['not unique']+=1
print('Test A,',trials,'planted instances:',stats)
