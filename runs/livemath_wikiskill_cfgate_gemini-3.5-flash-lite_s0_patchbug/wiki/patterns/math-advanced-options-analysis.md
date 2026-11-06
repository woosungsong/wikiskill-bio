# Advanced Mathematics Option Selection

## Description
Advanced mathematical reasoning tasks often include distractor options that mimic correct theorems with slight misstatements (e.g., wrong denominator terms $1-Q_p$ vs $1-Q_{p-1}$, incorrect exponent pairings, or unwarranted endpoint inclusions).

## Root Cause
When analyzing complex differential geometry, quantum K-theory, or SDE moment formulas, agents sometimes rely on superficial matching of formulas rather than rigorous algebraic verification of scaling or index bounds.

## Evidence
- Iteration 0: train_016 (failed due to missing endpoint restriction), train_026 (failed due to incorrect index in denominator).

## Fix
Perform rigorous dimensional analysis, scaling checks, and verify index/endpoint conditions explicitly before finalizing the answer.

## Evidence
- Iteration 1: train_015 (failed due to selecting incorrect Hölder exponent constant/bounds), train_027 (failed due to incorrect combinatorial intersection number formula), train_031 (failed due to picking the weakest universal existence statement instead of specific known embedding dimensions).

## Evidence
- Iteration 2: train_006 (failed due to selecting incorrect moment formula constant/casimir eigenvalue parameters), train_016 (failed due to missing endpoint condition consideration), train_027 (failed due to selecting incorrect combinatorial prefactor in intersection numbers), train_031 (failed due to selecting weakest existential embedding statement instead of specific optimal dimension).

## Evidence
- Iteration 3: train_032 (failed due to selecting incorrect flat/apartment extension statement in Euclidean buildings), train_017 (failed due to incorrect classification alternative in half-plane percolation), train_024 (failed due to incorrect L-space conjecture equivalence relations), train_026 (failed due to incorrect index/summation formula in $QK_T(\mathrm{Fl}_C(n))$), train_008 (failed due to incorrect ruin probability tail asymptotic prefactor/power).

## Evidence
- Iteration 4: train_032 (failed due to selecting incorrect existence/apartment statement in Euclidean buildings), train_015 (failed due to selecting incorrect Hölder exponent constant/bounds expression), train_030 (failed due to selecting existential equivalence instead of exact newform constant relation), train_026 (failed due to incorrect $QK_T(\mathrm{Fl}_C(n))$ quantum intersection/summation formula).

## Evidence
- Iteration 5: train_006 (failed due to selecting incorrect constant/exponent bounds alternative instead of exact formula), train_030 (failed due to selecting existential equivalence instead of exact newform scalar multiple relation), train_003 (failed due to incorrect perimeter inequality direction/boundary term attribution).

## Evidence
- Iteration 6: train_032 (failed due to selecting existential apartment existence instead of the exact global containment theorem in Euclidean buildings), train_003 (failed due to selecting incorrect relative perimeter inequality boundary term attribution), train_031 (failed due to selecting weak general existence statement instead of specific optimal minimal embedding dimensions).

## Evidence
- Iteration 7: train_006 (failed due to selecting general constant upper/lower bound alternative instead of exact moment formula), train_014 (failed due to selecting incorrect compact domain vs full domain infimum relation in Hölder/Liouville bounds), train_030 (failed due to selecting general constant scaling instead of exact nonzero constant ratio).
