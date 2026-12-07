# Above the clique number: Newton ratio N|err|/(1+I) for K_s-count thresholds (Gaussian local law, as in r1331) at planted size
# k = ceil(c log2 n), c = 2.0, 2.2, 2.5 (above omega(n, 1/2) ~ 2 log2 n - 2 log2 log2 n), versus the detection function CLIQUE_s,
# s = omega + 1, whose profile is a(i) = q + (1 - q)[i >= s] up to lower-order terms (q = Pr[G(n,1/2) contains K_s] small),
# giving Newton error of order (1 - q) for k >= s.
import mpmath as mp, math, sys
sys.argv=['x']; exec(open('experiments/s41/r1331_ks_profile.py').read().split('for s in [4,5,6]:')[0])
for n in [10**3,10**4,10**5]:
    N=n*(n-1)//2; L=math.log2(n); omega=2*L-2*math.log2(L)+2*math.log2(math.e/2)+1
    for c in [2.0,2.2,2.5]:
        k=int(math.ceil(c*L))
        for s in [3,4]:
            a,sig=profile(n,s,k)
            I=N*(comb(n-2,s-2)*mp.mpf(2)**(-(comb(s,2)-1)))/sig*mp.npdf(0)
            e5=newton_err(a,k,5); e7=newton_err(a,k,7)
            print(f"n={n} k={k} (c={c}, omega~{omega:.1f}) K_{s}-count: N|err|/(1+I) v0=5,7: {mp.nstr(abs(e5)*N/(1+I),3)}, {mp.nstr(abs(e7)*N/(1+I),3)}")
        s=3
        while comb(n,s)*mp.mpf(2)**(-comb(s,2))>mp.mpf(1)/20: s+=1
        # CLIQUE_s step profile, q ~ expected number of K_s in G(n,1/2) (first moment, small for s > omega)
        q=min(mp.mpf(1),comb(n,s)*mp.mpf(2)**(-comb(s,2)))
        a=[q if i<s else mp.mpf(1) for i in range(k+1)]
        print(f"   CLIQUE_{s} (size ~ n^{s}, superpolynomial as s ~ 2 log2 n): q={mp.nstr(q,3)}, Newton error v0=5: {mp.nstr(abs(newton_err(a,k,5)),3)} (allowance ~ polylog/N = {mp.nstr(mp.mpf(1)/N,2)} x polylog)")
