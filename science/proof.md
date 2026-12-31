# Extracting relative phases by antisymmetry

## A pair of exchanged minors

For an edge a,b choose a witnessing report y and let r be its rank. Factor its effect as E_y=B†B with B of full row rank r. Because the projector has a nonzero off-diagonal entry, r is less than d. Multiply B on the left by the inverse positive square root of BB† to obtain U. Then UU†=I and P_y=U†U.

There is an (r−1)-set S disjoint from a,b such that the two square column minors of B on S together with a or b are both nonzero. To see this, write u_j for the jth column of U. The determinant

```math
\det(I+t u_a u_b^\dagger)=1+t\,u_b^\dagger u_a
```

has a nonzero linear coefficient. Expand it by Cauchy–Binet on the product of the two rectangular matrices obtained by appending t u_a to U and appending u_b to the second copy of U before taking its adjoint. Each term in that coefficient multiplies two minors sharing the same other r−1 columns. A nonzero term provides S. Left multiplication by an invertible matrix preserves nonvanishing, proving the assertion for B.

## One edge becomes a clean qubit

For an ordered r-tuple J of distinct coordinates write A_J for its normalized antisymmetric state. Prepare a retained control in equal superposition of two branches with probes A_(S,a) and A_(S,b), using the same ordering of S. Apply the detector to all r probes and condition on report y throughout.

A purification of this report sends each probe through BD to a hidden r-dimensional output. On an antisymmetric input the hidden vector is the **same** normalized r-level antisymmetric state times

```math
\det(B_J)\prod_{j\in J} z_j.
```

This follows by expanding the alternating sum. Tracing the hidden factor leaves a pure control. On each branch apply the known diagonal filter with coefficient c/det(B_J), where c is the smaller absolute determinant. It is a contraction. Including the reports, success has probability c² independent of D. The normalized control is, up to a common phase,

```math
\frac{z_a|0\rangle+z_b|1\rangle}{\sqrt{2}}.
```

For the ambiguous Fourier example r=2. Either pair of columns gives squared minor 1/12 after including the two factors of report probability 1/2. Thus the all-y event alone supplies a clean edge with probability 1/12.

## From a tree to a phase program

Choose a spanning tree oriented away from its root. Produce one control per edge in parallel. Keep only joint successes. For vertex j let its bit pattern select the child on each edge of the root-to-j path and the parent elsewhere. These d patterns are distinct, including the empty path. Project onto their span, succeeding with probability d/2^(d−1). Relabel them by their vertices. Relative to the empty path, the product of selected phase ratios telescopes to z_j divided by the root phase. We have obtained

```math
|\psi_D\rangle=d^{-1/2}\sum_j z_j|j\rangle.
```

One attempt uses the sum of edge ranks in calls, at most (d−1)². Its success probability is d/2^(d−1) times the product of edge probabilities. This may be extremely small. To use one program on a late datum, accept equal coordinates of program and datum coherently, mapping each matched pair to that coordinate. The successful operator is D/√d. Applying H and measuring completes the task.

## Raising success without repeating the datum

Repeat training independently **before** receiving data. For any fixed m, enough attempts supply m programs with probability as close to one as desired. Upon shortage declare failure. The symmetric occupation basis of m successful programs has amplitudes equal to monomials in the phases times square roots of multinomial probabilities p(k) with m trials and uniform categories.

On a datum coordinate j and occupation k, subtract one from category j when possible, leaving l=k−e_j. Accept with amplitude

```math
\sqrt{\frac{\min_i p(l+e_i)}{p(k)}}.
```

Reject if subtraction is impossible. Retaining j makes the accepted map a weighted injection, hence a contraction. The common residual vector has monomial phase indexed by l and amplitude equal to the square root of the least shifted probability, independent of j. The data carry D exactly, even with a reference. Total conditional success is

```math
\sum_l \min_i p(l+e_i)=\mathbb E\frac{m}{d(1+\max_i L_i)},
```

where L is multinomial with m−1 trials. This follows from the factorial ratio for adding a specified category. For fixed d the integrand is bounded by one and approaches one in probability by the law of large numbers. Hence the mean tends to one. This is a finite-call existence proof for each tolerance. It gives no dimension-uniform efficiency guarantee and makes no claim of deterministic finite retrieval.

[What an ambiguous detector can reveal](model.md) · [Reproduction](../verification/README.md) · [Sources](../references/README.md)
