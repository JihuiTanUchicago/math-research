# Round 1245: C1243' on structured monotone families (exact phi as functions of q, derivatives by mpmath at 60 digits).
# Ratio R = |phi''| q(1-q) / (phi' sqrt(M (1 + log^+(1/phi')))), max over a q grid.
import mpmath as mp, math
mp.mp.dps=60
def R_of(phi,M,qs):
    best=(0,None)
    for q in qs:
        q=mp.mpf(q)
        d1=mp.diff(phi,q,1); d2=mp.diff(phi,q,2)
        if d1<=mp.mpf('1e-300'): continue
        L=1+max(mp.mpf(0),mp.log(M/d1**2))
        r=abs(d2)*q*(1-q)/(d1*mp.sqrt(M*L))
        if r>best[0]: best=(r,q)
    return best
def tail(M,th,q):   # Pr[Bin(M,q) >= th]
    if th<=0: return mp.mpf(1)
    if th>M: return mp.mpf(0)
    return mp.betainc(th,M-th+1,0,q,regularized=True)
qs=[i/100 for i in range(1,100)]
out=[]
def rec(name,phi,M):
    r,q=R_of(phi,M,qs)
    if q is None: return
    line=f"{name} (M={M}): max R = {float(r):.4f} at q = {float(q):.2f}"; out.append(line); print(line,flush=True)
for (w,t) in [(2,8),(3,10),(4,12),(5,20),(6,40),(8,100)]:
    M=w*t
    rec(f"tribes w={w} t={t}",lambda q,w=w,t=t: 1-(1-q**w)**t,M)
    rec(f"dual tribes w={w} t={t}",lambda q,w=w,t=t: (1-(1-q)**w)**t,M)
for M in (20,100,400):
    for th in (1,2,M//4,M//2,3*M//4,M-1,M):
        rec(f"threshold th={th}",lambda q,M=M,th=th: tail(M,th,q),M)
        rec(f"x1 AND threshold th={th}",lambda q,M=M,th=th: q*tail(M-1,th,q),M)
        rec(f"x1 OR threshold th={th}",lambda q,M=M,th=th: q+(1-q)*tail(M-1,th,q),M)
for M in (30,200):
    for W in (2,5,M//4):
        for th in (M//4,M//2,3*M//4):
            rec(f"weighted W={W} th={th}",lambda q,M=M,W=W,th=th: q*tail(M-1,th-W,q)+(1-q)*tail(M-1,th,q),M)
for d in (1,2,3,4,5):
    M=3**d
    def maj(q,d=d):
        x=q
        for _ in range(d): x=3*x*x-2*x**3
        return x
    rec(f"recursive 3-majority depth {d}",maj,M)
for (a,b) in [(5,5),(10,10),(20,10)]:
    M=a*b
    rec(f"AND of {a} majorities of {b}",lambda q,a=a,b=b: tail(b,(b+1)//2,q)**a,M)
    rec(f"OR of {a} majorities of {b}",lambda q,a=a,b=b: 1-(1-tail(b,(b+1)//2,q))**a,M)
open('experiments/s41/r1245_Lpp_out.txt','w').write("\n".join(out)+"\n")
print("MAX OVERALL:",max(out,key=lambda s: float(s.split('max R = ')[1].split()[0])))
