# Round 1536: K4-PLANE: projective-plane free graph, one K4-STAR block per line, independent blocks.
# ln |bias|^2 <= (q^2 + q + 1) ln g(floor((q + 1)/4)), g = K4-STAR block bound (r1535_k4star.best with part size w).
import math
from r1535_k4star import bound
def g(w):
    b = 1.0
    for fr in (0.5, 0.7, 0.85):
        for fc in (0.5, 0.7, 0.85):
            for fm in (0.6, 0.8):
                for f1 in (0.3, 0.5, 0.7):
                    for fc1 in (0.5, 0.7, 0.85):
                        for ft in (0.2, 0.35, 0.5):
                            v = bound(w, fr, fc, fm, f1, fc1, ft)[0]
                            if v < b: b = v
    return b
def isprime(x):
    return x > 1 and all(x % d for d in range(2, int(x ** 0.5) + 1))
if __name__ == "__main__":
    # balanced partition threshold: 3 (q^2 + q + 1) exp(-(q + 1)/96) < 1
    q0 = next(q for q in range(2, 10 ** 5) if 3 * (q * q + q + 1) * math.exp(-(q + 1) / 96) < 1)
    print("balanced 3-partition of the points guaranteed (union bound) for q >= %d" % q0)
    print("| q (prime) | n - k >= 2(q^2+q+1) | w = floor((q+1)/4) | g(w) | ln adv bound (K4-PLANE) |")
    print("|---|---|---|---|---|")
    for target in (1600, 2500, 3500, 5000, 8000, 12000):
        q = next(x for x in range(target, 10 ** 6) if isprime(x))
        nk = 2 * (q * q + q + 1); w = (q + 1) // 4
        gw = g(w)
        la = (q * q + q + 1) * math.log(gw) / 2 if gw < 1 else 0.0
        print("| %d | %d | %d | %.4g | %.4g |" % (q, nk, w, gw, la))
