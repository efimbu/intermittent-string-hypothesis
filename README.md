# Intermittent String Hypothesis

Version 1.1 of a speculative theoretical-physics preprint by **Efim Bushmanov**.

The hypothesis treats microscopic space as a reversible network of links that break and reconnect. Matter is modeled as a stable organized configuration that locally changes the rate of those events. The paper asks whether a stationary deficit of microscopic dynamical activity can exist without continuous energy consumption and under which additional assumptions it could yield inverse-square attraction.

## What the toy model shows

- A reversible two-state link can undergo ten times fewer transitions while retaining the same stationary mean energy and entropy.
- A lower transition rate alone does not generate a static equilibrium force. An additional energetic coupling to a scalar deformation field is needed.
- Under the stated assumptions, the model has a Newtonian limit with G = K₀²c⁴/(4πC).
- A six-neighbor cubic-grid solver approaches an inverse-square force; the largest tested grid gives a fitted exponent of 2.00164.
- A direct proportionality of gravitational interaction to CMB energy density is strongly constrained by lunar laser ranging.
- Orientation-dependent tests using gadolinium and optically pumped nuclear spins in GaAs are proposed.

These are properties of specified toy models, not evidence that microscopic strings or altered gravity exist in nature.

## Files

- [GPS.pdf](GPS.pdf): Russian preprint, version 1.1
- [article.txt](article.txt): editable manuscript
- [check.py](check.py): numerical checks and figure generation
- [grid.csv](grid.csv), [grid.png](grid.png), [output.txt](output.txt): generated results
- [render.py](render.py): PDF generator
- [README-build.md](README-build.md): reproduction notes in Russian

## Reproduce

With Python 3.12:

```bash
python -m pip install numpy scipy matplotlib reportlab pillow pymupdf
python check.py
python render.py
```

## AI-use disclosure

The physical ideas and research direction were supplied and iteratively developed by Efim Bushmanov. ChatGPT was used substantively to formulate mathematical toy models, organize references, write and check Python code, and edit the manuscript. Code and numerical output are provided for independent inspection. No experimental measurements are claimed.

## Status

This is an unreviewed working preprint intended for criticism and falsification. Open problems include deriving the coupling microscopically, explaining universality across composition, obtaining a relativistic completion, and independently predicting the size of an experimental effect.
