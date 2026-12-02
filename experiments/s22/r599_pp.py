import time
exec(open('r598_cex.py').read().split('H=[(0,0,0)')[0])
P=[(0,0,0),(0,1,1),(1,0,1),(1,1,0)]
H=P+[(a+2,b+2,c+2) for a,b,c in P]
cells=[e+(j,) for j,e in enumerate(H)]; t=time.time()
print("P(+)P over F3: nu=2, Q>=3 ?", Qge([4,4,4,8],cells,3,3)[0], f"[{time.time()-t:.0f}s]")
