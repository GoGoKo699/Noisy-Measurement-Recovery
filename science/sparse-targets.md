# Which sparse targets can be recovered perfectly?

**An arbitrary finite rank-one target POVM admits exact heralded retrieval precisely when each outcome lies within one support-graph component, and then success can approach one.**

Keep the [destructive training oracle](model.md) with unknown diagonal phase D and known effects Eᵧ. Let Pᵧ be their support projectors. Join coordinates i and j if any Pᵧ has a nonzero ij entry. The target on a fresh datum is now any finite measurement with nonzero effects D* Fₐ D, where Fₐ = fₐ fₐ* and the Fₐ sum to identity. The vectors may have zeros, need not be orthogonal and need not have unit norm.

Every successful effect must equal the target times one common probability bounded below uniformly over D. Either some outcome crosses components and no positive finite-call retrieval is possible, or N parallel training calls suffice for success at least 1−O(N^(−1/2)) as N grows. Constants may depend on the entire calibrated detector and dimension. This is a sufficiency rate, with no matching lower-rate claim.

## The forbidden coherence

Suppose fₐ has support in two components. Compare D = I with a phase flip on just one of those components. Each Pᵧ commutes with this flip, hence the two training effects for report y have identical support, even if the effects differ. The [complete-positive order argument](model.md) gives comparability of each successful late effect between the two hypotheses, with finite constant raised to the number of calls, including adaptive training and arbitrary quantum memory. A rank-one effect comparable in both directions must have the same range under both phases. The chosen target ray changes, a contradiction.

In particular an apparently small cross-component amplitude cannot be rounded away under exact heralding. Mere connectivity of the desired basis alone supplies no information during training.

## One program per component

Suppose each fₐ lies within a component C. The sum of its component's effects equals the coordinate projector Π_C, by compressing completeness to C. A first component measurement on the datum therefore leaves the requested statistics intact, including the remote reference on each eventual classical outcome.

Before any datum arrives, use a spanning tree in each nonsingleton C. The [minor extraction](proof.md) works on the original detector using all ambient coordinates, even when the shared minor columns include other components. Their phases are common factors in the two successful branches. Telescope along that tree and project onto the |C| root-path patterns. Each independent attempt has fixed positive probability p_C of producing a clean equal-amplitude phase program on C, independent of D. The number of detector calls per attempt is fixed. Singletons need no training.

Split N calls into fixed positive fractions across nonsingleton components. Except with exponentially small probability all components supply at least m = ⌊cN⌋ programs each for sufficiently small fixed c > 0, by the binomial lower tail. On shortage fail globally. Otherwise use the [occupation subtraction](proof.md) in each component of size l on its own m programs. The phase gate is exact on success, with probability

> E [m / (l(1+maxᵢ Lᵢ))],

where L is multinomial on m−1 uniform letters. Write A = (m−1)/l. Since 1+max Lᵢ ≥ m/l the failure is at most

> [l−1 + l E(maxᵢ Lᵢ−A)] / m.

The expected excess is at most the square root of the sum of coordinate variances, at most √m. Thin the success events of the different components to their common minimum by independent coins. This restores an input-independent heralding probability. On success measure the known component POVM after the retrieved phase gate. All training calls precede the datum. Components with deterministic success can also be thinned. If every component is a singleton, the target needs no phase information at all.

## A detector with two separate pairs

Take four coordinates, with the detector projectively measuring the plus and minus superpositions within each pair {1,2} and {3,4}. The support graph has two components. A trine measurement on each pair can be recovered, even though the full four-dimensional Fourier basis cannot. Mixing coordinates 1 and 3 in just one target ray already breaks exact recovery. The proof relies on rank-one target effects. A higher-rank effect can keep the same support under a phase change while changing its entries.

## A reproducible check

Apply a block phase flip to all four detector effects and to a target ray crossing the blocks. The detector effects remain identical while the target ray becomes orthogonal. Run `python3 verification/check_sparse_targets.py` from the repository root with Python 3.10 or later. The last line should be `OK`. The finite calculation illustrates the mechanism. The proof above supplies the general guarantee.

[Project overview](../README.md) · [Check the computation](../verification/check_sparse_targets.py)
