# Round 1162: band test on the ChatGPT hyperplane witness law (rounds 20-24), taken as stated:
# X = p-thinning of H_u with |H_u| = h (about r/2, balanced rows), p uniform on [1/4, 1/2]; Y = X + e (one added column).
# For f in P (binary matroid spanning) and a monotone circuit agreeing with f on the band [w, w+b] of weights,
# g = T_{w+b+1} OR (T_w AND G) has E g(Y) - E g(X) = P(|X| in [w-1, w+b]) (N = law of X has f = 0, P = law of Y has f = 1).
# Compute r * max_w P(|X| in [w-1, w+b]) for several r, b (numerical integration over p).
from math import comb, exp, lgamma, log
def binom_pmf_logs(h,p):
    return [exp(lgamma(h+1)-lgamma(k+1)-lgamma(h-k+1)+k*log(p)+(h-k)*log(1-p)) for k in range(h+1)]
out=[]
for r in (255,1023,4095):
    h=r//2
    mass=[0.0]*(h+1); G=400
    for i in range(G):
        p=0.25+0.25*(i+0.5)/G
        for k,v in enumerate(binom_pmf_logs(h,p)): mass[k]+=v/G
    for b in (0,1,3,7,15):
        best=max(sum(mass[max(0,w-1):min(h,w+b)+1]) for w in range(h+1))
        out.append(f"r={r} b={b}: r * max_w P(|X| in [w-1,w+b]) = {r*best:.2f}")
print("\n".join(out)); open('r1162_out.txt','w').write("\n".join(out)+"\n")
