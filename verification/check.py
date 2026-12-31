"""Test edge extraction with a physical report-confusion model."""
from itertools import combinations, product
from math import factorial, prod
import numpy as np

F = np.exp(2j*np.pi*np.outer(range(3), range(3))/3)/np.sqrt(3)
basis = np.eye(9).reshape(3, 3, 9)
indices = list(combinations(range(3), 2))
A = np.column_stack([(basis[i, j]-basis[j, i])/np.sqrt(2) for i, j in indices])
z = np.exp(1j*np.array([.12, -.4, 1.6]))
for rows in indices:
    B = F[list(rows)]/np.sqrt(2)
    v = np.kron(B*z, B*z)@A
    for t, (i, j) in enumerate(indices):
        c = np.linalg.det(B[:, [i, j]])*z[i]*z[j]
        assert abs(abs(c)**2-1/12) < 1e-12
        target = c*np.array([0, 1, -1, 0])/np.sqrt(2)
        assert np.linalg.norm(v[:, t]-target) < 1e-12
assert np.linalg.matrix_rank(np.kron(F, F)@A) == 3
print("All two-row Fourier reports give edge probability 1/12.")


def probability(k):
    n = sum(k)
    return factorial(n)/prod(factorial(t) for t in k)/3**n


for m in [1, 4, 20, 60]:
    score = expected = 0
    for a in range(m):
        for b in range(m-a):
            l = (a, b, m-1-a-b)
            score += min(probability([v+(i == j) for i, v in enumerate(l)])
                         for j in range(3))
            expected += probability(l)*m/(3*(1+max(l)))
    assert abs(score-expected) < 1e-12
    print(f"{m} programs: {score:.6f}")
