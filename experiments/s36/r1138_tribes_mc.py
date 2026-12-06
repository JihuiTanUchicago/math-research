"""Round 1138 (item 54): Monte Carlo for the p-biased expected bias of Tribes(b, w) at the balancing p.
Per block with w coordinates: Z = #fixed zeros, J = #free; given no fixed zero the block is true with probability p^J.
P[C|rho = 1] = 1 - prod over blocks without fixed zero of (1 - p^J) (a block with J = 0 and no fixed zero is satisfied).
eta = E max(P, 1 - P) - 1/2, estimated with T samples (std error <= 0.5/sqrt(T))."""
import numpy as np, math, sys
rng = np.random.default_rng(1138)
def eta(b, w, g, T):
    p = (1 - 0.5 ** (1.0 / b)) ** (1.0 / w)
    acc = 0.0; done = 0; B = max(1, 200000 // b)
    while done < T:
        t = min(B, T - done)
        free = rng.binomial(w, g, size=(t, b))
        zeros = rng.binomial(w - free, 1 - p)
        alive = zeros == 0
        term = np.where(alive, 1 - p ** free, 1.0)  # J = 0 and alive -> term 0 (satisfied)
        prod = np.exp(np.sum(np.log(np.maximum(term, 1e-300)), axis=1)) * np.all(term > 0, axis=1)
        P = 1 - prod
        acc += np.sum(np.maximum(P, 1 - P)); done += t
    return p, acc / T - 0.5
out = []
for g in (0.05, 0.01):
    for w in (int(0.5 / g), int(1 / g), int(2 / g), int(4 / g)):
        for b in (8, 32, 128, 512):
            k = b * w
            if k > 60000: continue
            p, e = eta(b, w, g, 20000)
            line = f"gamma={g} w={w} b={b} k={k} p={p:.5f} eta={e:.4f} eta*sqrt(k)={e*math.sqrt(k):.2f} eta*k^0.75={e*k**0.75:.2f}"
            print(line, flush=True)
