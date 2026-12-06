"""Round 1138b: Tribes(b, w) p-biased expected bias at constant gamma (the final stage of O'Donnell-type amplification)."""
import numpy as np, math, importlib.util
spec = importlib.util.spec_from_file_location("mc", "experiments/s36/r1138_tribes_mc.py")
import sys
rng = np.random.default_rng(11382)
def eta(b, w, g, T):
    p = (1 - 0.5 ** (1.0 / b)) ** (1.0 / w)
    acc = 0.0; done = 0; B = max(1, 400000 // b)
    while done < T:
        t = min(B, T - done)
        free = rng.binomial(w, g, size=(t, b)); zeros = rng.binomial(w - free, 1 - p)
        term = np.where(zeros == 0, 1 - p ** free, 1.0)
        prod = np.exp(np.sum(np.log(np.maximum(term, 1e-300)), axis=1)) * np.all(term > 0, axis=1)
        P = 1 - prod; acc += np.sum(np.maximum(P, 1 - P)); done += t
    return p, acc / T - 0.5
for g in (0.3, 0.6):
    for w in (2, 4, 8, 16):
        for b in (16, 128, 1024, 8192):
            k = b * w
            if k > 70000: continue
            p, e = eta(b, w, g, 40000)
            print(f"gamma={g} w={w} b={b} k={k} p={p:.4f} eta={e:.4f} log(eta)/log(k)={math.log(max(e,1e-9))/math.log(k):.3f}", flush=True)
