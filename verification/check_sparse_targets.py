"""Which sparse targets can be recovered perfectly?"""
from fractions import Fraction as F

def ray(i, j, sign=1):
    v = [int(k == i)+sign*int(k == j) for k in range(4)]
    return tuple(tuple(F(x*y, 2) for y in v) for x in v)

phase = (1, 1, -1, -1)
def flip(A):
    return tuple(tuple(z*phase[i]*phase[j] for j, z in enumerate(row))
                 for i, row in enumerate(A))

effects = [ray(i, i+1, s) for i in (0, 2) for s in (1, -1)]
assert all(A == flip(A) for A in effects)
A = ray(0, 2)
B = flip(A)
inner = sum(A[i][j]*B[j][i] for i in range(4) for j in range(4))
assert inner == 0
print("Cross-component projector overlap", inner)
print("OK")
