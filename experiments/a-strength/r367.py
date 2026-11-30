# r367.py (round 357): direct check of the closed-form five-row gadget for general lambda (no solver).
# c = lam-1, beta = -(lam+1)/lam, c1 = (lam^2-1)/lam, c2 = (lam-1)^2/lam (mod p), g free:
# A1 = x0 z0 + x_c y_beta + y0 z_g           B1 = x_g w_g + y0 w0
# A2 = x_c y0 + x_{lam+1} z_{c1} + z_c w0     B2 = x_lam y_{-1} + x_{lam+1} z_{c2} + y_beta w0 + z_c w_c
# Claim: orbit sum over g^j (y+1, z+1, w+lam) of A1 B1 + A2 B2 = sum_{a in R} x_a T_a + (x-degree 2), R = {0, g, lam-1, lam, lam+1}.
def check(p,lam,g):
    inv=pow(lam,-1,p); c=(lam-1)%p; beta=(-(lam+1)*inv)%p; c1=((lam*lam-1)*inv)%p; c2=((lam-1)**2*inv)%p
    V=lambda G,i: 'xyzw'.index(G)*p+i%p
    m=lambda a,b: frozenset((V(a[0],a[1]),V(b[0],b[1])))
    A1={m('x0'[0]+'',(0,0)) if False else m(('x',0),('z',0)), m(('x',c),('y',beta)), m(('y',0),('z',g))}
    B1={m(('x',g),('w',g)), m(('y',0),('w',0))}
    A2={m(('x',c),('y',0)), m(('x',lam+1),('z',c1)), m(('z',c),('w',0))}
    B2={m(('x',lam),('y',-1)), m(('x',lam+1),('z',c2)), m(('y',beta),('w',0)), m(('z',c),('w',c))}
    sh=(0,1,1,lam)
    def mul(F,G):
        out=set()
        for a in F:
            for b in G:
                if not (a&b): out^={a|b}
        return out
    tot=set()
    for F,G in ((A1,B1),(A2,B2)):
        prod=mul(F,G)
        for j in range(p): tot^={frozenset((v//p)*p+(v%p+j*sh[v//p])%p for v in mo) for mo in prod}
    xd=lambda mo: sum(1 for v in mo if v<p)
    R=sorted({0,g%p,(lam-1)%p,lam%p,(lam+1)%p})
    target={frozenset((V('x',a),V('y',b),V('z',a+b),V('w',a+lam*b))) for a in R for b in range(p)}
    return (not any(xd(mo)==0 for mo in tot)) and {mo for mo in tot if xd(mo)==1}==target and all(xd(mo)<=2 for mo in tot) and len(R)==5
def primes(a,b): return [n for n in range(a,b) if all(n%d for d in range(2,int(n**.5)+1))]
bad=[]; n=0
for lam in range(2,12):
    for p in primes(5,60):
        if lam%p in (0,1) or (lam+1)%p==0: continue
        for g in range(1,p):
            if len({0,g,(lam-1)%p,lam%p,(lam+1)%p})<5: continue
            n+=1
            if not check(p,lam,g): bad.append((lam,p,g))
print('closed-form gadget: cases checked',n,'failures',len(bad),bad[:10])
print('lambda 3, g = 1 (rows 0..4): primes 5..200 all ok:',all(check(p,3,1) for p in primes(5,200)))
print('lambda 2, g = 4 (rows 0..4): primes 7..200 all ok:',all(check(p,2,4) for p in primes(7,200)))
