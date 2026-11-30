import itertools, json
exec(open('r103.py').read().split("rng=random.Random(103)")[0])      # sig for 7 vars
exec(open('r98.py').read().split("\nif __name__=='__main__':")[0])   # sigma_sat, hgamma, pmul
NONP={(0,0,63,64),(0,7,56,64),(1,0,126,0),(1,28,98,0)}
def restrict(Q,l):
    p=l.bit_length()-1; r=l^(1<<p); out=set()
    for m in Q:
        if not (m>>p)&1: out^={m}
        else:
            base=m^(1<<p)
            for b in range(8):
                if (r>>b)&1 and not (base>>b)&1: out^={base|(1<<b)}
    return {(m&((1<<p)-1))|((m>>(p+1))<<p) for m in out}
def nonprod_restrictions(Q):
    c=0
    for l in range(1,256):
        q7=restrict(Q,l); w=frozenset(127^m for m in q7)
        if w and sig(w) in NONP: c+=1
    return c
for name,Q in (('gamma_2 of rank 8',{15,51,195,60,204,240}),('search example',{30,57,102,135,153,209,232}),('two disjoint monomials',{15,240})):
    c=nonprod_restrictions(Q); h=hgamma(Q)
    st,dec,dt,last=sigma_sat(Q,8,1,90,'m8')
    print('%-24s non-product restrictions %3d of 255; divided-power height %d; t=1: %s (%.0fs)'%(name,c,h,st,dt),flush=True)
