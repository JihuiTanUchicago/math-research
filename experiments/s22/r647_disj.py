# Exhaustive check of the disjoint-support case of the star lemma over F2: u=e0, u'=e1, w'=e2.
import itertools, sys
exec(open('r647_star.py').read().split('p=int(sys.argv[1])')[0])
p=2; r=int(sys.argv[1]); bad=0; tot=0
e=lambda i:[1 if j==i else 0 for j in range(r)]
for v,vp,w in itertools.product(itertools.product(range(2),repeat=r),repeat=3):
    T=star_minus(r,p,[e(0),list(v),e(1),list(vp),list(w),e(2)])
    tot+=1
    if not Qge_coef(r,T,r-1,p): bad+=1; print("COUNTEREXAMPLE v,v',w =",v,vp,w,flush=True)
print(f"r={r}: failures {bad}/{tot}")
