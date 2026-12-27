# Edgewise Stokes drag at fixed plate area

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) — equal proposers, 50% each.

[Note](proof.pdf) · [Source](proof.md) · [Rational checks](rational.py) · [Independent quadrature](quadrature.py)

![Equal area outlines and magnified difference of the two support functions](outlines.png)

The fluid occupies unbounded 3D space. The plate is a planar compact convex set of area π moving at speed one along the first coordinate, at unit viscosity. The component of drag along the imposed motion is the objective. The question asks for the sharp minimum and an attaining shape, not just the best ellipse.

The trial plate in §9 has **an upper bound** on its drag smaller than the minimum of the actual ellipse drags. The upper certificate is not the exact value for this plate. The existence proof, the projection argument including its equality case, and the lower comparison use analysis and require expert review.

## Reproduction

Run with Python 3, assertions enabled, in this directory:

    python3 -B rational.py

No packages are needed. The script uses fractions and integer binomial coefficients for all assertions. It brackets the global ellipse parameter, verifies that every ellipse has drag above 10.39665, checks positive curvature and area for the trial plate, and bounds its drag from above by 10.39573. It also checks the final rational comparison for the lower bound. Four altered inputs must be rejected: an incorrect root bracket, insufficient truncation, wrong harmonic sign, and a curvature failure. See §§7–12 for the reduction from the continuous problem.

For a numerical cross-check and the illustration, with mpmath 1.3.0, NumPy 2.5.5 and Matplotlib 3.11.0 in the test environment:

    python3 -B quadrature.py
    python3 -B figure.py

Both 32 and 64 decimal digits give approximately 10.396661957758 and 10.395721226870 for the optimal elliptical drag and the new shape's projection bound, respectively. The code uses the integral in §14 and directly integrates the boundary area and reciprocal support. It is diagnostic only. Typeset using Pandoc and TeX Live:

    pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext

## Context

See [Schnitzer and Yariv's abstract](https://doi.org/10.1017/jfm.2018.187) on slip and the flattened disk, [Moreau, Ishimoto and Privat](https://arxiv.org/abs/2207.06023v1) on fixed-volume resistance, [Bresch](https://dml.cz/handle/10338.dmlcz/118965) on drag estimates and [Cinti, Ognibene and Ruffini](https://arxiv.org/abs/2107.08257v2) on fractional capacities. The scalar rearrangement theorem does not optimize the vector drag. Searches of these topics, recent citations and Physics Commons on 27 December 2026 found no sharp answer for edgewise towing under a planar area constraint. This differs from [#9433](https://github.com/OpenRSI-Foundation/physics-commons/issues/9433) in a channel and [#9296](https://github.com/OpenRSI-Foundation/physics-commons/issues/9296) on pressure share.

[44 selected dated development records](development.jsonl) include [17 research and verification excerpts](trace.jsonl), early unsuccessful tests, the three programs in development, public progress and the manuscript sections. Concatenating the raw section drafts reproduced all 21,465 characters of proof.md. This is not a complete transcript.

OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, derivations, writing, code and checks. Text, illustration and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Cited work remains with the respective authors.
