# (a) Coset sums of A(m, r, s): S_q(r0) = sum_{r = r0 mod q} A(m, r, s), compared with max_r |A(m, r, s)|, and the roots-of-unity formula
#     S_q(r0) = (1/q) sum_{l=0}^{q-1} omega^(-l (r0 - 1)) sum_{j >= s} C(m, j) (omega^l - 1)^(j - 1),  omega = e^(2 pi i / q).
# (b) Lemma LAT check: for Phi = q Psi + c, thresholds [Phi >= theta] equal [Psi >= ceil((theta - c)/q)] (trivial; spot check).
from math import comb
import cmath
def A(m,r,s): return sum(comb(m,j)*(-1)**(j-r)*comb(j-1,r-1) for j in range(max(s,r),m+1))
ok=True
for m in [6,8,10]:
  for s in [4,6]:
    mx=max(abs(A(m,r,s)) for r in range(1,m+1))
    for q in [2,3]:
      row=[]
      for r0 in range(1,q+1):
        direct=sum(A(m,r,s) for r in range(r0,m+1,q))
        w=cmath.exp(2j*cmath.pi/q)
        form=sum(w**(-l*(r0-1))*sum(comb(m,j)*(w**l-1)**(j-1) for j in range(s,m+1)) for l in range(q))/q
        ok&=abs(direct-form)<1e-6
        row.append(direct)
      print(f"m={m} s={s} q={q}: coset sums {row}  max|A|={mx}  ratio max|coset|/max|A|={max(abs(x) for x in row)/mx:.3f}")
print("roots-of-unity formula matches:",ok)
