# Mathematical Multiple-Choice Selection Strategy

## Description
When answering advanced mathematical and theoretical physics multiple-choice questions, the agent occasionally selects incorrect options (such as (C) instead of (A), (B), or (E)) due to misidentifying subtle distinctions in definitions, bounds, or indices.

## Root Cause
The agent relies on high-level semantic matching rather than rigorously verifying each condition, domain, or summation index in the options against known theorems.

## Evidence
- Iteration 0: train_003 (predicted C, true B), train_006 (predicted C, true A), train_018 (predicted C, true B), train_012 (predicted D, true A), train_034 (predicted C, true E).

## Fix
Carefully parse every quantifier, boundary condition, and exact formula term before locking in an option.

## Additional Evidence (Iteration 1)
- train_003, train_012, train_027, train_034: Errors stem from confusing exact equivalence/stronger statements with weaker implications or missing fine-grained domain distinctions (e.g., normalization vs raw spaces, 'almost everywhere' vs 'everywhere').

## Additional Evidence (Iteration 2)
- train_023, train_030, train_022, train_026: Failure to select the 'stronger result / one of the remaining options is correct' choice when multiple options appear mathematically plausible but lack full generality or tightness.

## Additional Evidence (Iteration 3)
- train_018, train_017, train_020, train_022: Failure to recognize catch-all 'stronger result can be proven' options when faced with complex multi-clause theoretical statements in functional analysis, SPDEs, and algebraic geometry.

## Additional Evidence (Iteration 4)
- train_012, train_015, train_032: Overlooking subtle hypotheses or bounds that make explicit formulas incomplete, failing to select the 'stronger result can be proven' option.

## Additional Evidence (Iteration 5)
- train_025, train_018, train_032, train_026, train_012: Selecting detailed mathematical formulas or explicit options over catch-all 'stronger result can be proven' or converse completeness conditions.

## Additional Evidence (Iteration 6)
- train_017, train_027, train_022: Choosing detailed explicit theoretical results or formulas over catch-all 'stronger result can be proven' options.

## Additional Evidence (Iteration 7)
- train_015, train_026, train_020: Choosing plausible explicit theoretical formulas or convergence statements over catch-all 'stronger result can be proven' options.
