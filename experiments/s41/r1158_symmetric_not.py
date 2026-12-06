# Round 1158: Theorem SNC, breakpoint count. NOT gate i reads q_i(|x|, z_1..z_{i-1}), q_i monotone in
# (weight, z) (it is the restriction of a monotone-in-(x, z) subcircuit to symmetric inputs); z_i = NOT q_i.
# Claim: the z-vector, as a function of the weight, changes at most 2^t - 1 times. Random monotone q_i.
import random, itertools
random.seed(1158)
def rand_monotone_table(nw, k):
    # random monotone function of (w in 0..nw, z in {0,1}^k): threshold w >= thr[z] with thr nonincreasing in z
    thr={}
    for z in sorted(itertools.product([0,1],repeat=k), key=sum):
        lower=[thr[tuple(z[:j]+(0,)+z[j+1:])] for j in range(k) if z[j]==1]
        hi=min(lower) if lower else nw+1
        thr[z]=random.randint(0,hi)
    return lambda w,z: int(w>=thr[tuple(z)])
worst={}
for n in (20,60,200):
    for t in range(1,7):
        mx=0
        for trial in range(300):
            qs=[rand_monotone_table(n,i) for i in range(t)]
            prev=None; changes=0
            for w in range(n+1):
                z=[]
                for i in range(t): z.append(1-qs[i](w,z))
                if prev is not None and z!=prev: changes+=1
                prev=z
            mx=max(mx,changes)
        worst[(n,t)]=mx
out="\n".join(f"n={n} t={t}: max breakpoints over 300 random symmetric-NOT skeletons = {v} (bound 2^t - 1 = {2**t-1})" for (n,t),v in worst.items())
print(out); open('r1158_out.txt','w').write(out+"\n")
