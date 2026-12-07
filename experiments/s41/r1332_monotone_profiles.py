# Newton error err = a(k) - P_{v0-1}[a](k) as a linear form in the increments d_l = a(l) - a(l-1) >= 0 (monotone m):
#   err = sum_l gamma_l d_l,  gamma_l = 1 for l >= v0,  gamma_l = 1 + sum_{i=l}^{v0-1} beta_i for 1 <= l < v0,
#   beta_i = C(k,i) (-1)^(v0-i) C(k-i-1, v0-i-1).  The LP max of |err| over nondecreasing a with a(k) - a(0) = delta is
#   delta * max_l |gamma_l| (a single step), so monotonicity alone gives |err| <= max|gamma| * delta, delta = planted advantage.
import math
def gam(k,v0):
    beta=[math.comb(k,i)*(-1)**(v0-i)*math.comb(k-i-1,v0-i-1) for i in range(v0)]
    return [1+sum(beta[l:v0]) for l in range(1,v0)]+[1]
def err(a,k,v0):
    return a[k]-sum(a[i]*math.prod((k-j)/(i-j) for j in range(v0) if j!=i) for i in range(v0))
for v0 in [5,7]:
    for k in [12,16,24,32]:
        g=gam(k,v0); print(f"v0={v0} k={k}: gamma_1..gamma_{v0-1}={g[:-1]}, gamma_l=1 for l>={v0}; max|gamma|={max(abs(x) for x in g)}")
# examples: smooth profiles (polynomial of degree < v0) give err = 0; steps at l give gamma_l
k=16; v0=5
for name,a in [("quadratic C(i,2)",[math.comb(i,2) for i in range(k+1)]),("step at 6",[int(i>=6) for i in range(k+1)]),
               ("step at 3",[int(i>=3) for i in range(k+1)]),("logistic (scale 3, centre 8)",[1/(1+math.exp(-(i-8)/3)) for i in range(k+1)]),
               ("Phi(C(i,2)/40)",[0.5*(1+math.erf(math.comb(i,2)/40/math.sqrt(2))) for i in range(k+1)])]:
    print(f"k={k} v0={v0} {name}: delta={a[k]-a[0]:.4g} err={err(a,k,v0):.4g}")
