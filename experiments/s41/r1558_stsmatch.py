# Round 1558: induced matching number of the projective STS cubic (lines {a, b, a+b} of F2^m - 0), randomized greedy lower bounds.
import random
def greedy(m, rng):
    G = 1 << m
    lines = [(a, b, a ^ b) for a in range(1, G) for b in range(a + 1, G) if (a ^ b) > b]
    rng.shuffle(lines)
    U = set(); chosen = []
    for L in lines:
        if any(x in U for x in L): continue
        newU = U | set(L)
        ok = True
        # every pair of points of newU involving a new point must have its third point outside newU unless the pair lies on a chosen line or L
        for x in L:
            for y in newU:
                if y == x: continue
                z = x ^ y
                if z in newU and not ({x, y, z} == set(L)):
                    ok = False; break
            if not ok: break
        if ok: U = newU; chosen.append(L)
    return len(chosen)
if __name__ == "__main__":
    rng = random.Random(1558)
    print("| m | N = 2^m - 1 | lines | best greedy induced matching (100 trials) | m/2 (independent-lines bound) |")
    print("|---|---|---|---|---|")
    for m in (3, 4, 5, 6, 7, 8):
        best = max(greedy(m, rng) for _ in range(100 if m <= 7 else 20))
        G = (1 << m) - 1
        print("| %d | %d | %d | %d | %d |" % (m, G, G * (G - 1) // 6, best, m // 2))
