# Round 1559: find a tricoloured sum-free set of size 6 in F2^4 (greedy), verify it exactly, and verify its tensor square (size 36 in F2^8).
import random
from r1559_conv import greedy
def find(r, size, rng):
    G = 1 << r
    for _ in range(20000):
        pairs = [(i, j) for i in range(G) for j in range(G)]; rng.shuffle(pairs)
        I, J = [], []
        for i, j in pairs:
            if i in I or j in J or (i ^ j) in [a ^ b for a, b in zip(I, J)]: continue
            I2, J2 = I + [i], J + [j]; S2 = [a ^ b for a, b in zip(I2, J2)]
            if all(((I2[a] ^ J2[b]) not in S2) for a in range(len(I2)) for b in range(len(J2)) if a != b):
                I, J = I2, J2
        if len(I) >= size: return I, J
    return None
def valid(I, J):
    t = len(I); S = [a ^ b for a, b in zip(I, J)]
    if len(set(I)) < t or len(set(J)) < t or len(set(S)) < t: return False
    for a in range(t):
        for b in range(t):
            for c in range(t):
                if (I[a] ^ J[b] ^ S[c]) == 0 and not (a == b == c): return False
    return True
if __name__ == "__main__":
    rng = random.Random(15591)
    I, J = find(4, 6, rng)
    print("F2^4 set: x =", I, " y =", J, " z = x+y =", [a ^ b for a, b in zip(I, J)], " valid:", valid(I, J))
    I2 = [(a << 4) | b for a in I for b in I]; J2 = [(a << 4) | b for a in J for b in J]
    print("tensor square in F2^8: size", len(I2), " valid:", valid(I2, J2))
