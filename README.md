# Recovering a clean measurement from noisy reports

A destructive detector has unknown but stable input phases. During calibration it may confuse the labels. Can it be removed before the data arrive and still supply a **perfect measurement on heralded success**?

Build a graph on the input coordinates. For each possible calibration report, project onto the support of its known effect before the phase shift. Join two coordinates if any such projector has a nonzero entry between them.

| Graph | Exact retrieval of a target basis with no zero entries |
| --- | --- |
| Disconnected | No finite adaptive training gives positive worst-case success |
| Connected | Finite parallel training suffices and success can approach one |

A qutrit Fourier detector can pass this test even if every report leaves two possible true outcomes. Making every effect full rank destroys exactness, even if the added noise is arbitrarily small.

[What an ambiguous detector can reveal](science/model.md) · [Extracting relative phases by antisymmetry](science/proof.md) · [Scientific guide](science/README.md) · [30 learning milestones](learning/README.md) · [Sources](references/README.md)

Run `python3 verification/check.py` at the repository root. See the [finite checks](verification/README.md) for requirements and expected output.

## Which sparse targets can be recovered perfectly?

An arbitrary finite rank-one target POVM admits exact heralded retrieval precisely when each outcome lies within one support-graph component, and then success can approach one.

[Derivation](science/sparse-targets.md) · [Worked connection](learning/README.md) · [Finite check](verification/check_sparse_targets.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
