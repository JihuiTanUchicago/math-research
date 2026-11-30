from itertools import product
def mul(A,B):
 R=set()
 for a in A:
  for b in B:
   if not a&b:R^={a|b}
 return R
def cert(p,rows=(0,1)):
 r,s=rows[0],(rows[1]-rows[0])%p
 assert s
 h=pow(2,-1,p)
 def v(g,i):return 1<<(g*p+i%p)
 def V(g,i):return v(g,s*i+(r if g!=1 else 0))
 return [({V(1,b)|V(3,2*b),V(0,0)|V(2,b+h),V(0,1)|V(1,b-h)},
           {V(3,2*b)|V(2,b+h),V(0,0)|V(2,b),V(0,1)|V(1,b)}) for b in range(p)]
if __name__=='__main__':
 for p in (3,5,7,11,13,17,31):
  for rows in ((0,1),(1,p-1)):
   F=cert(p,rows);R=set()
   for a,b in F:R^=mul(a,b)
   Q={sum(1<<(g*p+i%p) for g,i in enumerate((a,b,a+b,a+2*b))) for a,b in product(rows,range(p))}
   assert R==Q
   print('p',p,'rows',rows,'products',len(F),'verified monomials',len(R))
