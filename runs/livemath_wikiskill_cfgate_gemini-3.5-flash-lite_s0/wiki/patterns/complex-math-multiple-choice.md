# Complex Advanced Mathematics Multiple Choice Strategies

## Description
Advanced mathematics questions in topology, differential geometry, stochastic processes, and algebraic geometry often feature subtle distinctions between options, particularly regarding existence theorems, dimensional constraints, and exact scaling exponents.

## Root Cause
When dealing with advanced mathematical assertions, agents sometimes default to weaker or overly broad statements (such as choosing existence without uniqueness or missing boundary correction terms) or misidentify precise scaling behaviors.

## Evidence
- Iteration 0: train_023, train_024, train_003, train_017, train_027 (failures due to missing precise boundary terms, incorrect topological classifications, or wrong minimizer identification).
- Iteration 0: train_010, train_009, train_007 (passes where exact scaling and topological properties were correctly matched).

## Fix
Carefully verify whether all domain constraints, boundary correction terms, exact scaling powers, and topological classifications are fully respected by the chosen option.

- Iteration 2: train_008, train_016, train_027 (failures due to incorrect tail asymptotic constants, false inclusion of endpoint bounds in Gagliardo-Nirenberg inequalities, and improper combinatorial factors in psi-class extremal values).

- Iteration 3: train_027, train_020 (failures in identifying exact extremal correlator values and missing higher-order nonlinear renormalization drift/damping terms in singular SPDEs).

- Iteration 4: train_014, train_026 (failures in capturing exact domain/compact set dependency structures in weighted Liouville estimates and explicit denominator/index structures in quantum K-ring relations).

- Iteration 5: train_003, train_006, train_002 (failures in distinguishing exact half-space perimeter boundary inequalities, exact Frobenius moment formulas vs upper bounds for matrix Stratonovich SDEs, and optimal Hölder exponent preservation / compatibility conditions for relativistic Vlasov-Poisson systems).

- Iteration 6: train_031 (failures in identifying sharp dimension reduction bounds vs general existence statements for minimal sphere product embeddings).

- Iteration 7: train_016 (failures in identifying correct exponent allocations and sharp global constant availability in weighted Gagliardo-Nirenberg inequalities on radial subspaces).
