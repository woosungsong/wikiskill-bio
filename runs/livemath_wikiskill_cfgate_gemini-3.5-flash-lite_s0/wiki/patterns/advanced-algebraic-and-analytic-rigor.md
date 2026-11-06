# Advanced Algebraic, Geometric, and Analytic Rigor

## Description
Advanced questions spanning number theory (modular forms, cusp forms), o-minimal theory and valued fields, spectral theory of operators, and stochastic/differential equations require distinguishing subtle logical quantifiers, exact equivalence conditions, and uniform threshold statements.

## Root Cause
Agents frequently fail by accepting plausible-looking intermediate options (e.g., confusing local vs. global existence, missing necessary constant factors, or misidentifying equivalence classes vs. implications) rather than the precise theoretical statement.

## Evidence
- Iteration 0: train_030, train_022, train_015, train_017, train_011 (failures in identifying exact modular form equivalence, half-plane percolation dichotomy, translinear/gne-property equivalences, and sharp Hölder exponents).

## Fix
Carefully parse all conditions, quantifiers, and uniqueness/existence clauses. Do not settle for partial implications or heuristic approximations when a rigorous equivalence or sharp threshold is demanded.

- Iteration 2: train_031, train_011 (failures in identifying Takahashi-type minimal embedding dimensions versus specific geometric claims, and universal equivalences in o-minimal transseriality).

- Iteration 3: train_018, train_025, train_011 (failures in parsing exact logical quantifiers for escaping sequences in hyperbolic spaces, divisibility conditions for field extensions in primitive permutation groups, and equivalence of constructible extensions in o-minimal theories).

- Iteration 4: train_030, train_025, train_034 (failures in identifying exact constant multiple equivalences for modular newform Fourier coefficients, base size and divisor conditions for orthogonal groups over finite fields, and base change toroidality vs birationality in log Calabi-Yau degenerations).

- Iteration 5: train_020 (failures in identifying complete higher-order renormalization counterterms and limiting SPDE drift structures in 2D singular stochastic differential equations).

- Iteration 6: train_001 (failures in distinguishing finite coloring generalisations in algebraic Ramsey theory from strict two-coloring premises, and prime-index equivalences vs global proportionality constants in modular newform coefficients).

- Iteration 7: train_031, train_017 (failures in distinguishing general existence statements with unspecified ambient dimensions from precise low-codimension minimal embedding bounds, and half-plane percolation duality dichotomy conditions).
