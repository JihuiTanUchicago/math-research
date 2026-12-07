# Global count of local events: C = #{j <= M : S_j contains K_r}, |S_j| = t, m = [C >= median]. Gaussian model a(i) = Phi((mu(i) - mu(0))/sigma),
#   mu(i) = M E_rr[pi(rr)],  pi(jj) = 1 - exp(-sum_j C(jj, j) C(t - jj, r - j) p^(C(r,2) - C(j,2)))  (Poisson within a set),
# two variance models: (IND) sigma^2 = M pi (1 - pi) (independent events: NOT attainable, a stress test);
# (PROJ) sigma^2 = M pi (1 - pi) + p (1 - p) (d mu/dp)^2 / N  (adds the first Hoeffding projection, a rigorous lower bound
#   Var(C) >= p(1-p)(d E C / dp)^2 / N for any C: Cauchy-Schwarz on the linear part sum_e (dE C/dx_e)(x_e - p)).
# I = phi(0) (d mu/dp)/sigma (Russo for the threshold at the median). Ratio N|err|/(1+I), v0 = 5, 7.
import mpmath as mp, math
mp.mp.dps=50
def hyp(n,t,i,r): return mp.binomial(t,r)*mp.binomial(n-t,i-r)/mp.binomial(n,i)
def newton(a,k,v0):
    return a[k]-sum(a[i]*mp.fprod([mp.mpf(k-j)/(i-j) for j in range(v0) if j!=i]) for i in range(v0))
for n in [200,1000,5000]:
    N=n*(n-1)//2; k=int(round(2*math.log(n)))
    for t in [int(round(2*math.log(n))), int(round(4*math.log(n)))]:
        p0=mp.mpf(1)/2
        r=min(range(3,t+1), key=lambda r: abs(mp.log(mp.binomial(t,r)*p0**mp.binomial(r,2)/mp.log(2))))
        for M in [n, n*n]:
            def pi(jj,p): return -mp.expm1(-sum(mp.binomial(jj,j)*mp.binomial(t-jj,r-j)*p**(mp.binomial(r,2)-mp.binomial(j,2)) for j in range(0,min(jj,r)+1)))
            def mu(i,p): return M*sum(hyp(n,t,i,rr)*pi(rr,p) for rr in range(0,min(i,t)+1))
            h=mp.mpf(10)**-12; dmu=(mu(0,p0+h)-mu(0,p0-h))/(2*h); P=pi(0,p0)
            for model in ["IND","PROJ"]:
                var=M*P*(1-P)+(0 if model=="IND" else p0*(1-p0)*dmu**2/N); sig=mp.sqrt(var)
                a=[mp.ncdf((mu(i,p0)-mu(0,p0))/sig) for i in range(k+1)]
                I=mp.npdf(0)*dmu/sig
                rat=[mp.nstr(abs(newton(a,k,v0))*N/(1+I),3) for v0 in [5,7]]
                print(f"n={n} t={t} r={r} M={M} {model}: pi={mp.nstr(P,3)} a(k)-a(0)={mp.nstr(a[k]-a[0],3)} I={mp.nstr(I,3)} N|err|/(1+I) v0=5,7: {rat[0]}, {rat[1]}",flush=True)
