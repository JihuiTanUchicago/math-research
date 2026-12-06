# Round 1172: Lemma KC. Expected number of K_(r+2) created by adding a pair, by pair type, in the giant-part witness
# (q = k - 2 small parts, giant fraction alpha). Common-neighbourhood clique counts up to the common factor
# (m p^2)^r p^C(r,2): G: C(q,r) x^r; giant-small: C(q-1,r) x^r; small-small: C(q-2,r) x^r + alpha C(q-2,r-1) x^(r-1),
# x = (1 - alpha)/q.  Host weights: giant-small pairs alpha(1-alpha) m^2, small-small (1-alpha)^2 (1 - 1/q) m^2 / 2.
# Ratio C_r = G-count / (host-weighted average count): the host-domination constant of Lemma COMP for the test
# "number of K_(r+2) >= c" (first order: influence proportional to the expected number created).
from math import comb
out=[]
for q in (4,10,30):
    for alpha in (0.5,0.6,0.8,0.95):
        x=(1-alpha)/q
        wgs=alpha*(1-alpha); wss=(1-alpha)**2*(1-1/q)/2; Z=wgs+wss; wgs/=Z; wss/=Z
        row=[]
        for r in range(1,q):
            G=comb(q,r)*x**r
            gs=comb(q-1,r)*x**r
            ss=comb(q-2,r)*x**r+alpha*comb(q-2,r-1)*x**(r-1)
            row.append(G/(wgs*gs+wss*ss))
        out.append(f"q={q} alpha={alpha}: C_r for r=1..{q-1}: "+" ".join(f"{c:.2f}" for c in row)+f"  (max {max(row):.2f} at r={1+row.index(max(row))})")
print("\n".join(out)); open('r1172_out.txt','w').write("\n".join(out)+"\n")
