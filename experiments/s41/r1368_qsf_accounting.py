# Thread A (C1317): explicit error accounting of the robust-sunflower approximation method at threshold density, one-sided law
# X = G(n,p), Y = X + K_k, p = n^(-2/(k-1)). Approximators: ORs of <= L clique indicators [K_A], |A| <= l (edge sets of size w = C(l,2)).
# Robust sunflower lemma (Alweiss-Lovett-Wu-Zhang 2020): a w-set system of size >= (log w)^w (log log w log(1/beta)/alpha)^(c w)
# contains an (alpha, beta)-robust sunflower; c is the unspecified constant of O(w); alpha = p (edge measure).
# Errors (Lemma QSF-ACC): adv(m) <= adv(A~) + S * [ 2 L beta  (plucking, false positives under X: kernel present, no petal)
#                                                 + L^2 q_Y(l) (AND gates, false negatives under Y: discarded unions of size l+1..2l) ]
#                   adv(A~) <= L max_{x <= l} (P_Y[K_x on a fixed x-set] - p^C(x,2))   (union bound; HARRIS improves independent terms).
import mpmath as mp, math
mp.mp.dps=40
def logL(l,log1b,p,c):
    w=math.comb(l,2); lw=max(math.log(w),1.0); llw=max(math.log(lw),1.0)
    return w*math.log(lw)+c*w*math.log(max(llw*log1b/p,math.e))
def PY(x,n,k,p):   # P[K_x on fixed x-set] under Y
    s=mp.mpf(0)
    for j in range(0,min(x,k)+1):
        h=mp.binomial(k,j)*mp.binomial(n-k,x-j)/mp.binomial(n,x)
        s+=h*mp.mpf(p)**(math.comb(x,2)-math.comb(j,2))
    return s
def best(n,k,c,C,S_log):
    p=mp.power(n,-mp.mpf(2)/(k-1)); target=mp.log(n)**(-C); out=None
    for l in range(2,min(k,60)+1):
        log1b=70.0
        for _ in range(40):   # fixed point beta = target / (4 S L): log(1/beta) = S_log + log L + log 4 - log target
            lL=logL(l,log1b,float(p),c); log1b=float(S_log+lL+math.log(4)-mp.log(target))
        lL=mp.mpf(logL(l,log1b,float(p),c))
        qY=max(PY(x,n,k,p) for x in range(l+1,min(2*l,k+l)+1))
        e_and=mp.exp(S_log+2*lL)*qY
        e_adv=mp.exp(lL)*max(PY(x,n,k,p)-mp.mpf(p)**math.comb(x,2) for x in range(2,l+1))
        e_pl=target/2
        tot=e_pl+e_and+e_adv
        if out is None or tot<out[0]: out=(tot,l,lL,e_and,e_adv)
    return p,out
import sys
if len(sys.argv)==1:
  print("k-regime, n, k, p, c: best l, log L, eps_AND, eps_adv, total eps vs target (log n)^-C, C=1/2 ; S = n^(log n)")
  for n in [mp.mpf(2)**64, mp.mpf(2)**256, mp.mpf(2)**1024]:
      ln=float(mp.log(n)); S_log=ln*ln
      for name,k in [("log n",int(ln)),("(log n)^2",int(ln*ln)),("n^(1/4)",int(min(mp.power(n,0.25),10**6)))]:
          for c in [1,2]:
              p,(tot,l,lL,ea,ev)=best(n,k,c,0.5,S_log)
              print(f"{name:9s} n=2^{int(ln/math.log(2))} k={k} p={mp.nstr(p,4)} c={c}: l={l} logL={mp.nstr(lL,4)} eAND={mp.nstr(ea,3)} eadv={mp.nstr(ev,3)} total={mp.nstr(tot,3)} target={mp.nstr(mp.log(n)**-0.5,3)}")

# Corollary: the largest gate count S for which the AND-gate union bound stays below the target:
#   ln S_max(l) = -ln q_Y(l) - 2 ln L(l) - ln(1/target)  (beta's effect on L kept via the fixed point with S = S_max).
def smax(n,k,c,C=0.5):
    p=mp.power(n,-mp.mpf(2)/(k-1)); target=mp.log(n)**(-C); best=(-mp.inf,None)
    for l in range(2,min(k,40)+1):
        qY=max(PY(x,n,k,p) for x in range(l+1,min(2*l,k+l)+1)); lS=mp.mpf(0); lL=0.0
        for _ in range(60):   # beta = target/(4 S L), S = S_max clamped at >= 1 (monotone fixed point)
            log1b=float(max(lS,0)+lL+mp.log(4)-mp.log(target)); lL=logL(l,log1b,float(p),c)
            lS=-mp.log(qY)-2*lL+mp.log(target)
        if lS>best[0]: best=(lS,l)
    return best
if len(sys.argv)>1:
    print("\nS_max (log of the largest gate count with union-bound AND error <= target), ln n units")
    for n in [mp.mpf(2)**64, mp.mpf(2)**256, mp.mpf(2)**1024]:
        ln=float(mp.log(n))
        for name,k in [("lnn/lnlnn",max(3,int(ln/math.log(ln)))),("ln n",int(ln)),("(ln n)^2",int(ln*ln))]:
            for c in [1,2]:
                lS,l=smax(n,k,c)
                print(f"{name:10s} n=2^{int(ln/math.log(2))} k={k} c={c}: ln S_max = {mp.nstr(lS,4)} = {mp.nstr(lS/ln,3)} ln n (l={l}); needed for S=n^(ln n): {ln:.0f} ln n")
