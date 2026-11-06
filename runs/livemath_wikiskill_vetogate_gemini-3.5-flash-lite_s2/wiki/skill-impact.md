# Skill Impact Tracker

## Iteration 0
- action: None ''
- val score: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 1
- action: no_action ''
- val score: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 2
- action: no_action ''
- val score: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 3
- action: create 'rigorous_math_verification'
- val score: 0.594
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,18 @@
+### rigorous_math_verification/SKILL.md
+---
+name: rigorous_math_verification
+description: Rigorously verify technical definitions, edge cases, index conditions, and asymptotic bounds instead of relying on surface-level plausibility heuristics.
+---
+
+## When to Apply
+- When solving advanced mathematical reasoning problems in topology, geometry, analysis, set theory, or ergodic theory.
+- When multiple plausible options look very similar or when standard formulas have subtle correction terms, indices, or summation limits.
+
+## When NOT to Apply
+- Simple arithmetic or direct computation problems where standard formulas apply without modification.
+
+## Instructions
+1. Do not rely on surface-level keyword matching or general plausibility heuristics.
+2. Check all exact hypotheses, boundary conditions, regularity exponents, and domain constraints given in the question.
+3. Verify whether exceptional measure-zero sets, compatibility conditions, or exact summation indices distinguish the options.
+4. Select the mathematically rigorous and most precise option.
```

## Iteration 4
- action: create 'advanced_math_precision_verification'
- val score: 0.562
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -1,3 +1,20 @@
+### advanced_math_precision_verification/SKILL.md
+---
+name: advanced_math_precision_verification
+description: Rigorously verify technical boundary conditions, exact summation indices, renormalization counterterms, and explicit limiting equations in advanced mathematical and PDE problems instead of relying on plausible approximations.
+---
+
+## When to Apply
+- When solving advanced graduate-level problems in stochastic PDEs, continued fractions, spectral theory, geometric measure theory, or complex analysis.
+- When multiple options differ by subtle constants, inclusion/exclusion of lower-order correction terms, or domain specifications.
+
+## When NOT to Apply
+- Standard calculus or algebraic problems with straightforward derivations.
+
+## Instructions
+1. Check all specific technical hypotheses (such as boundary regularity, flatness assumptions near grazing sets, or parity/index constraints).
+2. Verify whether renormalization counterterms introduce additional drift terms or if exact formulas require specific harmonic indices (e.g., odd integers vs. all integers).
+3. Do not assume simplified equations without accounting for all required counterterms and limiting behaviors. ### rigorous_math_verification/SKILL.md
 ---
 name: rigorous_math_verification

```

## Iteration 5
- action: create 'advanced_math_rigorous_structuring'
- val score: 0.531
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -1,3 +1,20 @@
+### advanced_math_rigorous_structuring/SKILL.md
+---
+name: advanced_math_rigorous_structuring
+description: Systematically evaluate meta-statements (such as 'a stronger result can be proven') and rigorous uniqueness/regularity boundary conditions in advanced mathematical problems.
+---
+
+## When to Apply
+- When solving advanced graduate-level problems in probability, stochastic analysis, number theory, or PDEs where options include meta-statements like 'a stronger result can be proven'.
+- When determining whether an explicit formula, an inequality bound, or a uniqueness theorem with optimal regularity parameters holds.
+
+## When NOT to Apply
+- Standard computational problems with straightforward algebraic solutions.
+
+## Instructions
+1. Check whether bounds can be tightened or if exact representations are known, which frequently validates 'a stronger result can be proven' or rules out loose inequalities.
+2. Verify all exact hypotheses, domain restrictions, and parameter ranges (such as Hölder exponents $\lambda = \mu$ vs $0 < \lambda < \mu$) before selecting an answer.
+3. Do not assume a formula is exact unless all higher-order renormalization or stochastic correction terms are explicitly verified.
 ### rigorous_math_verification/SKILL.md
 ---
 name: rigorous_math_verification

```

## Iteration 6
- action: no_action ''
- val score: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 7
- action: no_action ''
- val score: n/a
- decision: **no_change**
- diff:
```diff

```
