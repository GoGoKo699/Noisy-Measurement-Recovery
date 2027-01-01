# Learning route

[Scientific guide](../science/README.md) · [Examples to reproduce](../verification/README.md)

## Reading bridge

Use [John Watrous, The Theory of Quantum Information, 2018 pre-publication edition](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf).

- **2.2.2** — Represent a destructive channel by its Choi matrix and compare positive maps.
- **2.3.1** — Use effects to specify the probabilities and conditional reference states of an instrument whose measured system is discarded.

An apparatus may identify a two-dimensional subspace while forgetting which row of a basis clicked. The support projector describes what cannot happen on that branch. Two phase choices with matching supports yield comparable positive maps, so no finite training can give incomparable accepted outputs for them. Conversely a nonzero entry of a support projector supplies two nonzero minors. The antisymmetric input makes their inaccessible outputs agree, leaving a usable phase on the retained control.

## Background and preliminaries

The first 11 milestones build the language of the experiment. The remaining 19 follow its argument through the operational conclusion. Each step builds on the preceding one unless earlier steps are listed separately.

### M01 · What is being calibrated?

A fixed diagonal input unitary changes relative column phases before a known destructive measurement.

Starting point · [2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [What an ambiguous detector can reveal](../science/model.md)

### M02 · What information leaves the apparatus?

A classical symbol and the conditional state of any untouched memory remain. The probe is consumed.

Builds on M01 · [2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [What an ambiguous detector can reveal](../science/model.md)

### M03 · How does report confusion act?

Combine the ideal effects with nonnegative weights to describe each possible noisy label.

Builds on M02 · [2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [What an ambiguous detector can reveal](../science/model.md)

### M04 · What does a support projector keep?

It records the range of the effect while discarding all strictly positive eigenvalue sizes.

Builds on M03 · [2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [What an ambiguous detector can reveal](../science/model.md)

### M05 · Why can a tiny probability matter?

Giving positive weight to another hidden row can expand the support even if its statistical influence is tiny.

Builds on M03, M04 · [2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [What an ambiguous detector can reveal](../science/model.md)

### M06 · How is a channel order defined?

A completely positive difference remains positive under every surrounding physical circuit.

Builds on M05 · [2.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [What an ambiguous detector can reveal](../science/model.md)

### M07 · How does the Choi representation help?

The classical output makes the Choi matrix block diagonal with one transposed effect per block.

Builds on M06 · [2.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [What an ambiguous detector can reveal](../science/model.md)

### M08 · What does exact heralding require?

Each accepted label effect must equal its target times the same probability, for every possible input.

Builds on M07 · [2.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [What an ambiguous detector can reveal](../science/model.md)

### M09 · Why test the whole effect?

Matching a single calibration distribution would leave the action on other data and reference systems unchecked.

Builds on M08 · [2.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [What an ambiguous detector can reveal](../science/model.md)

### M10 · When are positive matrices comparable?

On a common finite support, spectral bounds give finite mutual domination constants.

Builds on M04, M06, M07 · [2.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [What an ambiguous detector can reveal](../science/model.md)

### M11 · What obstruction can a calibration test reveal?

If two training families remain comparable but their target effects have different supports, exact positive retrieval cannot work.

Builds on M08, M09, M10 · [2.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [What an ambiguous detector can reveal](../science/model.md)

## Narrative and innovation

### M12 · Which graph encodes support sensitivity?

For each report add the edges of its support projector and take their union.

Builds on M11 · [What an ambiguous detector can reveal](../science/model.md)

### M13 · What does disconnection hide?

Separate phase rotations of components commute with every support projector, leaving the ranges unchanged.

Builds on M12 · [What an ambiguous detector can reveal](../science/model.md)

### M14 · Can adaptive calls remove the obstruction?

Replace one training channel at a time. Complete positivity multiplies the comparison constants, keeping them finite.

Builds on M06, M10, M13 · [What an ambiguous detector can reveal](../science/model.md)

### M15 · Why require a full-entry target basis?

Every target row has components in both phase groups, so a relative phase change moves its ray.

Builds on M14 · [What an ambiguous detector can reveal](../science/model.md)

### M16 · How can a fully ambiguous report pass?

In dimension three an omitted Fourier row leaves a two-dimensional projector with nonzero entries between every pair.

Builds on M12, M15 · [What an ambiguous detector can reveal](../science/model.md)

### M17 · Where is a report's coherence hidden?

Factor its effect into a map B and its adjoint. The r-dimensional image is traced out after the report.

Builds on M16 · [Extracting relative phases by antisymmetry](../science/proof.md)

### M18 · Why whiten the rows?

An orthonormal row frame has Gram matrix exactly equal to the support projector.

Builds on M17 · [Extracting relative phases by antisymmetry](../science/proof.md)

### M19 · What does an off-diagonal entry imply?

A rank-one determinant update has a nonzero linear coefficient whenever the selected columns overlap.

Builds on M12, M18 · [Extracting relative phases by antisymmetry](../science/proof.md)

### M20 · How does this yield two minors?

Expand the update by Cauchy–Binet. At least one common set of r−1 columns supports both determinants.

Builds on M19 · [Extracting relative phases by antisymmetry](../science/proof.md)

### M21 · What does the antisymmetric probe accomplish?

Its image lies on a fixed one-dimensional antisymmetric output line, with scalar given by a determinant.

Builds on M17, M20 · [Extracting relative phases by antisymmetry](../science/proof.md)

### M22 · Why is the retained control pure?

The two alternatives have collinear hidden outputs. Discarding them does not remove the relative phase.

Builds on M21 · [Extracting relative phases by antisymmetry](../science/proof.md)

### M23 · How are unequal determinant magnitudes handled?

A known diagonal contraction equalizes both complex amplitudes at the price of success probability.

Builds on M22 · [Extracting relative phases by antisymmetry](../science/proof.md)

### M24 · Which probability belongs to an edge?

Include all specified reports before the filter. The smaller squared determinant is the unconditional yield.

Builds on M21, M23 · [Extracting relative phases by antisymmetry](../science/proof.md)

### M25 · How can local phase ratios form a global program?

Orient a spanning tree and choose one control for each edge independently.

Builds on M24 · [Extracting relative phases by antisymmetry](../science/proof.md)

### M26 · Why select paths?

The child-to-parent phase ratios telescope along a root path. Each vertex gets a distinct basis string.

Builds on M25 · [Extracting relative phases by antisymmetry](../science/proof.md)

### M27 · How does one program act on fresh data?

Select matching coordinates coherently and preserve their labels. The operator on the datum is D divided by the square root of d.

Builds on M08, M26 · [Extracting relative phases by antisymmetry](../science/proof.md)

### M28 · Why repeat training instead of data?

Prepare programs before the datum arrives. A failed calibration attempt cannot consume an irreplaceable input.

Builds on M27 · [Extracting relative phases by antisymmetry](../science/proof.md)

### M29 · How can many programs help?

Subtract the datum category from the occupation and attenuate to the minimum shared mass. The residual state loses all dependence on the datum.

Builds on M23, M27, M28 · [Extracting relative phases by antisymmetry](../science/proof.md)

### M30 · What is classified by the graph?

Combine the obstruction with concentration of multinomial occupations. Connected support guarantees arbitrarily high exact success at fixed dimension, with no uniform cost bound.

Builds on M14, M15, M24, M29 · [Extracting relative phases by antisymmetry](../science/proof.md)

## Which sparse targets can be recovered perfectly?

Draw the support graph and divide its vertices into connected components. A target vector supported on one component differs operationally from a superposition joining two components, even when both vectors are sparse.

[Follow the argument](../science/sparse-targets.md) · [Check the example](../verification/check_sparse_targets.py)
