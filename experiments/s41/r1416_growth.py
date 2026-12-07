# Round 1416: growth ratios E[N_2]/E[N_1], E[N_3]/E[N_2] versus circuit width (size) at fixed depth.
import sys
sys.path.insert(0,'experiments/s41')
from r1415_expansion import run
print("n k P width S P[C(X)=0] E[N1] E[N2] E[N3] N2/N1 N3/N2 term1 term2 term3")
for n,k in [(24,5),(32,5)]:
    for W in (10,20,40,80):
        S,z,N,tm,ms=run(n,k,3,2,30,W,3,120)
        r21=N[2]/max(N[1],1e-9); r32=N[3]/max(N[2],1e-9)
        print(f"{n} {k} 2 {W} {S} {z:.2f} {N[1]:.2f} {N[2]:.2f} {N[3]:.2f} {r21:.2f} {r32:.2f} {tm[1]:.4f} {tm[2]:.4f} {tm[3]:.4f}")
        sys.stdout.flush()
