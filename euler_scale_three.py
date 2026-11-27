# Reduced Euler characteristic of N(Q_n,3) vs the scale-three wedge formula.
from math import comb
import sys
for n in range(3, 7):
    gens = []
    for v in range(1 << n):
        for i in range(n):
            w = v ^ (1 << i)
            if v < w:
                s = {v, w} | {v ^ (1 << j) for j in range(n)} | {w ^ (1 << j) for j in range(n)}
                gens.append(sum(1 << x for x in s))
    faces = set()
    for g in gens:
        f = g
        while f:
            faces.add(f)
            f = (f - 1) & g
    chi_red = -1 + sum((-1) ** (bin(f).count("1") - 1) for f in faces)
    b3 = 1 - sum((-1) ** j * 2 ** (n - j) * comb(n, j) for j in range(4))
    b4 = 3 * 2 ** (n - 3) * comb(n, 3)
    print(n, len(faces), "chi~", chi_red, "formula -b3+b4", -b3 + b4, (b3, b4))
    sys.stdout.flush()
