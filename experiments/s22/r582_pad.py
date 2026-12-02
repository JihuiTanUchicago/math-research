exec(open('r582_sq.py').read().split('rng=random.Random(5)')[0])
A=[('v0','v1','p01'),('p12','v1','v2'),('v3','p23','v2'),('v3','v4','p34')]
for m in [3,7]:
    T=A+[(('u',j),('u',j),('u',j)) for j in range(m)]
    s,st=sc(sq(T)); print(f"m={m}: sc((A+<m>)^2) = {s} (status {st}); predicted m^2+2m*SR(A)+SR(A^2) = {m*m+2*m*2+6}")
