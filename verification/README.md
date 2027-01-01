# Finite checks

At the root, use Python 3.11 or later with assertions enabled. Install NumPy in a virtual environment using the pinned [requirements](requirements.txt). The calculations use complex double precision.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

Expected output

```text
All two-row Fourier reports give edge probability 1/12.
1 programs: 0.333333
4 programs: 0.481481
20 programs: 0.712516
60 programs: 0.823794
```

The test constructs the hidden output amplitudes for all three reports from two noisy detector calls and compares them to a normalized antisymmetric vector including its complex coefficient. It also checks the multinomial success identity in dimension three. Absolute tolerances are 10⁻¹². These fixed tests do not imply the adaptive impossibility result.

[Script](check.py) · [Analytical argument](../science/README.md)

## Which sparse targets can be recovered perfectly?

From the project root run `python3 verification/check_sparse_targets.py` with assertions enabled. Expect `OK` on the final line. The [derivation](../science/sparse-targets.md) explains the finite example and its limits.
