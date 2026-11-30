# r372.py: independent verifier for witness_lam3_p*.json: expands sum_i A_i B_i in the exterior algebra over F_2
# (variables x_a, y_b, z_c, w_d; quadrics as lists of two-variable monomials) and compares with
# Q_p = sum_{a,b} x_a y_b z_{a+b} w_{a+lambda b}.
import json,sys,re
for fn in sys.argv[1:]:
    d=json.load(open(fn)); p=d['p']; lam=d['lambda']
    def mono(s): return frozenset(re.findall(r'[xyzw]\d+',s))
    T=set()
    for A,B in d['products']:
        for a in A:
            ma=mono(a); assert len(ma)==2
            for b in B:
                mb=mono(b); assert len(mb)==2
                if not (ma&mb): T^={ma|mb}
    Q={frozenset(('x%d'%a,'y%d'%b,'z%d'%((a+b)%p),'w%d'%((a+lam*b)%p))) for a in range(p) for b in range(p)}
    print(fn,'p',p,'lambda',lam,'products',len(d['products']),'equals Q_p:',T==Q,'| (p^2+1)/2 =',(p*p+1)//2)
