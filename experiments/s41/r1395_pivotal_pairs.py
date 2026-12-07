# Lemma PAIR: for A = OR of l-clique indicators (any family), E_X[N_2] = (1-p) dP_p[A]/dp (Russo) <= C(l,2) (1-p) P[A]/p.
# (a) unions of R disjoint STARS blocks (exact product formula, P0 from R434's choice), E N_2 vs R: saturation;
# (b) R429 clique families (n = 60): measured E N_2 (round 1394) vs the bound C(3,2)(1-p) P_X[A]/p.
import math
def stars_block(p,beta):
    d=math.floor(math.log(beta)/math.log(1-p**3)-1e-9)
    while (1-p**3)**d<=beta: d-=1
    f=1-p*p*(1-(1-p**3)**d); r=math.floor(math.log(beta)/math.log(f)-1e-9)
    while f**r<=beta: r-=1
    return 1-f**r   # q_R = P[petal OR | K_B]
print("(a) union of R disjoint STARS blocks (l = 4): P[A] = 1 - (1 - p q)^R; E N_2 about (1-p) R q (1-p q)^(R-1) (kernel edges),")
print("    bound C(4,2)(1-p)P[A]/p, saturation value (1-p)/(e p)")
for p in (0.3,0.1):
    q=stars_block(p,1e-3)
    for R in (1,3,10,30,100,1000):
        PA=1-(1-p*q)**R; EN2=(1-p)*R*q*(1-p*q)**(R-1)
        print(f"  p={p} R={R:4d}: P[A]={PA:.3f} E N_2={EN2:.3f} bound={6*(1-p)*PA/p:.2f} saturation={(1-p)/(math.e*p):.3f}")
print("(b) triangle clique families (n = 60, k = 6, p = 0.1944): measured E N_2 vs bound 3(1-p)P[A]/p")
p=60**(-2/5)
for (u,PA,EN2) in ((8,0.292,2.81),(10,0.500,3.80),(12,0.701,3.85),(15,0.901,2.37)):
    print(f"  u={u}: E N_2={EN2:.2f}  bound={3*(1-p)*PA/p:.2f}")
