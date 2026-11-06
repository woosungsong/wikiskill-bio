# Complex Analysis and Advanced Math Overestimation

## Description
When facing advanced mathematical problems (such as singular SPDEs, geometric measure theory, or matrix stochastic differential equations), the agent sometimes selects plausible-looking options (like option C) instead of the mathematically rigorous correct option (like A or E).

## Root Cause
The agent relies on surface-level keyword matching and general plausibility heuristics rather than fully verifying the technical details of renormalization constants, exact series limits, or precise definitions of orbital stability.

## Evidence
- Task train_003: Predicted C, ground truth B (perimeter inequalities).
- Task train_006: Predicted C, ground truth A (Stratonovich SDE moments).
- Task train_020: Predicted A, ground truth B (singular SPDE limit).
- Task train_012: Predicted D, ground truth A (continued fraction limit).
- Task train_034: Predicted C, ground truth E (log Calabi-Yau pairs).

## Concrete Fix
Perform rigorous step-by-step verification of all terms (such as extra damping/drift terms in SPDEs or exact index conditions) before committing to an answer.

- Task train_027: Predicted E, ground_truth A (intersection numbers on moduli spaces of curves).

- Task train_018: Predicted C, ground truth B (geometric infiniteness via escaping sequences).
- Task train_022: Predicted A, ground truth B (uniform blow-up threshold and maximal existence time constraints).
- Task train_023: Predicted A, ground truth E (periodic solutions of nonlinear Dirac equations).

- Task train_002: Predicted A, ground truth D (relativistic Vlasov-Poisson system Hölder regularity and flatness assumptions).
- Task train_013: Predicted D, ground truth C (dissociated sets asymptotic upper bound).
- Task train_015: Predicted A, ground truth E (local Hölder continuity of IDS for quasi-periodic Schrödinger operators).

- Task train_022: Predicted D, ground truth B (uniform blow-up threshold and maximal existence time constraints).
- Task train_034: Predicted C, ground truth E (log Calabi-Yau pairs toric degeneration).

- Task train_033: Predicted E, ground_truth D (Bridgeland stability conditions on Kuznetsov components and weak stability of categorical resolutions).
- Task train_022: Predicted D, ground_truth B (uniform blow-up threshold and maximal existence time constraints).
- Task train_030: Predicted B, ground_truth D (modular form Fourier coefficient positivity).
