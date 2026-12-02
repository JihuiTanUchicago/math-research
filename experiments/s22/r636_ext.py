# Bias over F_{2^j} of random tensors defined over F_2.
# Formula: E_T[bias_j] = Q^{-2n} sum_{x,y in F_Q^n} 2^{-n t(x,y)}, t = dim_F2 span{x_a y_b} (0 if x or y = 0).
# Check the formula by brute force (n = 2, j = 2), then evaluate the ratio E[bias_j] / Q^{-n}.
import itertools
POLY={2:0b111,3:0b1011,5:0b100101}
def mul(a,b,j):
    r=0
    while b:
        if b&1: r^=a
        b>>=1; a<<=1
        if a>>j &1: a^=POLY[j]
    return r
def rank2(vecs):
    basis=[]
    for v in vecs:
        for b in basis: v=min(v,v^b)
        if v: basis.append(v)
    return len(basis)
def formula(n,j):
    Q=2**j; tot=0.0
    for x in itertools.product(range(Q),repeat=n):
        for y in itertools.product(range(Q),repeat=n):
            t=rank2([mul(a,b,j) for a in x for b in y])
            tot+=2.0**(-n*t)
    return tot/Q**(2*n)
def brute(n,j):
    Q=2**j; acc=0.0; cnt=0
    for T in itertools.product(range(2),repeat=n**3):
        z=0
        for x in itertools.product(range(Q),repeat=n):
            for y in itertools.product(range(Q),repeat=n):
                ok=True
                for c in range(n):
                    s=0
                    for a in range(n):
                        for b in range(n):
                            if T[(a*n+b)*n+c]: s^=mul(x[a],y[b],j)
                    if s: ok=False; break
                z+=ok
        acc+=z/Q**(2*n); cnt+=1
    return acc/cnt
print("n=2 j=2: formula %.6f brute %.6f"%(formula(2,2),brute(2,2)))
for n,j in [(2,3),(3,2),(3,3),(4,2),(2,5)]:
    f=formula(n,j); print(f"n={n} j={j}: E[bias_j] = {f:.3e}, Q^-n = {2.0**(-j*n):.3e}, ratio {f/2.0**(-j*n):.3f}")
