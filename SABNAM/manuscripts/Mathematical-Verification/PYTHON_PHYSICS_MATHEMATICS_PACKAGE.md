# Python physics and mathematics verification package

This directory contains the reproducible Python source for the theorem-specific numerical checks.

## Requirements

- Python 3.10 or later (standard library only for the included verification scripts).
- Run commands from the repository root.

## Reproduce the core and physical-model checks

```sh
python3 manuscripts/Mathematical-Verification/test_sabnam_formulas.py
python3 manuscripts/Mathematical-Verification/test_theorem_i_near_tie.py
python3 manuscripts/Mathematical-Verification/test_theorem_ii_su2_lift.py
python3 -m unittest discover -s tests -v
```

The theorem-specific workflow also executes the scripts for Theorems III–X separately. The VII–IX physical-model suites are:

- `test_theorem_vii_segment_physical.py`
- `test_theorem_viii_rolling_thermal_physical.py`
- `test_theorem_ix_density_spin_physical.py`

The source package additionally includes the mathematical convention files, supplementary model notes, theorem proof dossiers, bibliography, and typesetting script.

**Interpretation boundary:** these scripts are deterministic numerical regression/falsification aids for declared formulas and reduced models. They do not prove the theorems, establish novelty, validate constitutive parameters, replace independent proof review, or constitute specimen-specific physical experiments.
