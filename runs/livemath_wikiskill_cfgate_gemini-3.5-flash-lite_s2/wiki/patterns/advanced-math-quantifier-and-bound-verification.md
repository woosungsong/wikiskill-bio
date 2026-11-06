# Advanced Math Quantifier and Bound Verification

## Description
In advanced mathematical multiple-choice problems involving algebraic geometry, functional analysis, modular forms, and differential topology, incorrect options are often selected due to overlooking subtle differences in quantifiers (e.g., 'for every' vs 'for Lebesgue-almost every'), boundary behavior, or equality conditions (e.g., norms vs exact values).

## Root Cause
The agent performs high-level semantic skimming of complex mathematical statements instead of conducting a rigorous term-by-term verification of conditions, domains, uniqueness, and exact constant factors.

## Evidence
- Iteration 1: train_030 (predicted E, true E), train_012 (predicted D, true A), train_003 (predicted C, true B), train_027 (predicted E, true A), train_034 (predicted D, true E).

## Fix
Systematically decompose every candidate statement into atomic logical claims (quantifiers, domain restrictions, equality vs proportionality, and exceptional sets) and verify each claim against known theorems before selecting an answer.

- Iteration 2: train_023 (predicted A, true E), train_030 (predicted B, true D), train_022 (predicted D, true B), train_026 (predicted A, true E). Complex theoretical questions frequently use 'one of the remaining options is correct, but a stronger result can be proven' (option E/D) when statements sound nearly complete but omit subtle uniformity, sharpness, or exact parameter dependencies.

- Iteration 3: train_018 (predicted C, true B), train_017 (predicted C, true A), train_020 (predicted A, true B), train_022 (predicted A, true B). Notice the recurring pitfall where plausible substantive mathematical statements are chosen over 'One of the remaining options is correct, but a stronger result can be proven' (Option A/B).

- Iteration 4: train_012 (predicted D, true A), train_015 (predicted A, true E), train_032 (predicted C, true B). Continued tendency to miss catch-all 'stronger result can be proven' options (A/B) when presented with highly detailed and plausible mathematical formulas or theorem statements.

- Iteration 5: train_025 (predicted C, true A), train_018 (predicted C, true B), train_032 (predicted C, true B), train_026 (predicted D, true E), train_012 (predicted D, true A). Continued oversight of catch-all 'stronger result can be proven' or converse completeness clauses in advanced algebra and analysis problems.

- Iteration 6: train_017 (predicted C, true A), train_027 (predicted E, true A), train_022 (predicted A, true B). Continued tendency to miss catch-all 'stronger result can be proven' or converse completeness alternatives when presented with complex theoretical or algebraic geometry statements.

- Iteration 7: train_015 (predicted A, true E), train_026 (predicted D, true E), train_020 (predicted A, true B). Continued oversight of catch-all 'stronger result can be proven' or converse completeness alternatives in advanced analysis and algebraic geometry problems.
