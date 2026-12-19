# Intermittent String Hypothesis

This repository contains version 1.1 of a speculative theoretical-physics preprint by **Efim Bushmanov**.

The working hypothesis treats microscopic space as a reversible network in which links can break and reconnect. Matter is modeled as a stable organized configuration that locally changes the rate of those events. The paper asks a narrower mathematical question than the full hypothesis:

> Can a stationary deficit of microscopic dynamical activity exist without continuous energy consumption, and under what additional assumptions can it generate an inverse-square attraction?

## Main results of the model

- A reversible two-state link can undergo ten times fewer transitions while keeping the same stationary mean energy and entropy.
- A reduction in transition rate alone does **not** produce a static equilibrium force.
- Adding an energetic coupling between matter and a scalar deformation field yields the Newtonian limit **G = K₀²c⁴/(4πC)**.
- A six-neighbor cubic-grid solver converges toward an inverse-square force. At the largest tested grid, the fitted exponent is 2.00164.
- A version in which the measured gravitational interaction is directly proportional to the CMB energy density is strongly constrained by lunar laser ranging.
- The paper proposes orientation-dependent tests using gadolinium and optically pumped nuclear spins in GaAs.

These results establish properties of the stated toy models. They do not constitute evidence that microscopic strings, an activity deficit, or a modified gravitational interaction exist in nature.

## Files

- `GPS.pdf` — preprint in Russian, version 1.1
- `article.txt` — editable manuscript source
- `check.py` — numerical checks and figure generation
- `grid.csv` — grid-convergence output
- `grid.png` — generated figure
- `render.py` — PDF generator
- `GPS-source.zip` — archived source package

## Reproduce the calculations

With Python 3.12:

```bash
python -m pip install numpy scipy matplotlib reportlab pillow pymupdf
python check.py
python render.py
```

The numerical calculations were checked with NumPy 2.3.5, SciPy 1.17.0, and Matplotlib 3.10.8. See `README-build.md` for implementation notes.

## AI-use disclosure

The physical ideas and research direction were supplied and iteratively developed by Efim Bushmanov. ChatGPT was used substantively to formulate the mathematical toy models, search and organize references, write and check Python code, and edit the manuscript. The repository includes the code and numerical outputs so that the calculations can be inspected independently. No experimental measurements are claimed.

## Status

This is an unreviewed working preprint intended for criticism and falsification. Known unresolved issues include deriving the coupling from a microscopic model, explaining universality across composition, obtaining a relativistic completion, and producing an independently predicted experimental magnitude.

## Author

Efim Bushmanov — independent researcher, theoretical and computational physics.
