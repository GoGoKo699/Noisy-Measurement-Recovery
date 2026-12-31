# What an ambiguous detector can reveal

## Fixed unknown phases

Let D be a diagonal unitary with arbitrary entries z₁,…,z_d of unit modulus, fixed for the whole experiment. Each independent training use consumes a d-level probe and outputs only a classical report y with effect

```math
D^\dagger E_y D,\qquad \sum_y E_y=I.
```

The finite family of positive effects is known. Ignore zero effects. Any ancillary system remains available, with its conditional state specified by the effect because the probe is discarded. Training may be adaptive with arbitrary quantum memory. After all calls a fresh datum arrives, possibly entangled with a reference. On heralded success reproduce the classical-output measurement of HD in the computational basis, where H is a known unitary with every matrix entry nonzero. Equivalently each successful effect equals

```math
p(D)D^\dagger H^\dagger |j\rangle\langle j|HD.
```

The probability p(D) must be independent of the datum and bounded below by a positive constant for that finite protocol. No post-measurement system is required. In the report-confusion model E_y equals H† times a diagonal matrix of conditional report probabilities times H. We allow more general effects too.

## Necessity

For each y let P_y be the orthogonal projector onto the range of E_y. Join coordinates a and b whenever some P_y has nonzero ab entry. Suppose the graph is disconnected. Take D=I and D′ a diagonal unitary constant on each component but different on two components. Every P_y commutes with D′. The two corresponding training effects for each y therefore have the same support. On that finite support both are positive definite, so each is bounded above by a common finite constant K times the other.

The destructive channels inherit both inequalities in completely positive order. Indeed their Choi matrices are block diagonal in y, with blocks given by the transposed effects. In any adaptive training circuit replace one channel at a time. A completely positive difference remains positive when connected to the rest of the circuit. For N calls each successful effect on the late input must therefore be bounded by K to the Nth power times the other effect, in both directions.

Positive rank-one effects can be comparable only on the same ray. Every row of H has support across the different components. The two target rays for such a row are distinct. Exact positive retrieval is impossible. Even a highly informative full-rank effect has projector I. Merely looking for off-diagonal entries in the effect itself would give the wrong criterion.

## An example with no clean label

Take the three-dimensional Fourier matrix. Conditional on a true row, report either of the two unordered pairs containing it with equal probability. Each support projector is identity minus the projector onto the omitted Fourier row. Every off-diagonal entry is nonzero. Every raw report remains ambiguous, yet the graph is complete.

Next · [Extracting relative phases by antisymmetry](proof.md) · [Sources](../references/README.md)
