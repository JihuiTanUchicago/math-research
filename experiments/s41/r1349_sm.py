# (SM) for ORs of clique indicators on edge-count slices: h_{j'} = 1 - exp(-L P_{j'}), P_{j'} = [j']_e / [M']_e (all e pairs of a term
# present when W_out is a uniform j'-subset of the M' outside pairs). Report |Delta^r h| / |h| and successive ratios |Delta^{r+1} h|/|Delta^r h|
# against e/j' (relative scale N/e) and 1/sqrt(N).
import mpmath as mp, math
mp.mp.dps=60
for n,s in [(10**3,8),(10**4,10),(10**5,12)]:
    M=n*(n-1)//2; e=s*(s-1)//2; j0=M//2
    P=lambda j: mp.ff(j,e)/mp.ff(M,e)
    L=mp.log(2)/P(j0)          # constant acceptance near the slice centre
    h=[-mp.expm1(-L*P(j0+i)) for i in range(8)]
    d=[h]; 
    for r in range(6): d.append([d[-1][i+1]-d[-1][i] for i in range(len(d[-1])-1)])
    rel=[abs(d[r][0])/abs(h[0]) for r in range(1,6)]
    rat=[abs(d[r+1][0])/abs(d[r][0]) for r in range(1,5)]
    print(f"n={n} s={s} e={e}: |Delta^r h|/h r=1..5: "+" ".join(mp.nstr(x,3) for x in rel)+f";  successive ratios: "+" ".join(mp.nstr(x,3) for x in rat)+f";  e/j'={e/j0:.2e}, 1/sqrt(N)={1/math.sqrt(M):.2e}")
