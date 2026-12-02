import time
exec(open('r572_subrank.py').read().split('tests = {')[0])
W=[(0,0,1),(1,0,0),(0,1,0)]
for k in range(2,6):
    cells=[(a+2*i,b+2*i,c+2*i) for i in range(k) for (a,b,c) in W]; t=time.time()
    print(f"k={k} copies of W: Q_F2 >= {k+1}? {subrank_ge([2*k]*3,cells,k+1)} [{time.time()-t:.0f}s]",flush=True)
