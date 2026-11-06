# Skill Impact Tracker

## Iteration 0
- action: create 'math_advanced_options_analysis'
- val score: 0.562
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,16 @@
+### math_advanced_options_analysis/SKILL.md
+---
+name: math_advanced_options_analysis
+description: Rigorous verification of scaling, indices, endpoint conditions, and exact asymptotic/equivalence statements in advanced math questions.
+---
+
+## When to Apply
+- When solving advanced mathematics questions (differential geometry, SDEs, functional analysis, model theory, measure theory) featuring subtle differences between options regarding indices, exponents, inequalities vs. equalities, or "stronger result" options.
+
+## When NOT to Apply
+- Standard computational arithmetic or straightforward algebraic substitution problems.
+
+## Instructions
+1. Check for distractor options that mimic correct theorems with slight misstatements (e.g., wrong denominator terms, incorrect exponent pairings, or unwarranted endpoint inclusions).
+2. Verify whether asymptotic claims are exact or bounded, and whether "one of the remaining options is correct, but a stronger result can be proven" is the intended answer.
+3. Explicitly check boundary and endpoint conditions before selecting an option.
```

## Iteration 1
- action: patch 'math_advanced_options_analysis'
- val score: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 2
- action: patch 'math_advanced_options_analysis'
- val score: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 3
- action: create 'rigorous_math_option_analysis'
- val score: 0.469
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,16 @@
+### rigorous_math_option_analysis/SKILL.md
+---
+name: rigorous_math_option_analysis
+description: Rigorous verification of scaling, indices, endpoint conditions, and exact asymptotic/equivalence statements in advanced math questions.
+---
+
+## When to Apply
+- When solving advanced mathematics questions (differential geometry, SDEs, functional analysis, model theory, measure theory, PDE systems) featuring subtle differences between options regarding indices, exponents, inequalities vs. equalities, exact asymptotic equivalence vs. bounds, or boundary/flatness conditions.
+
+## When NOT to Apply
+- Standard computational arithmetic or straightforward algebraic substitution problems.
+
+## Instructions
+1. Check for distractor options that mimic correct theorems with slight misstatements (e.g., wrong denominator terms, incorrect exponent pairings, or unwarranted endpoint inclusions).
+2. Verify whether asymptotic claims are exact or bounded, and whether "one of the remaining options is correct, but a stronger result can be proven" is the intended answer.
+3. Explicitly check boundary, regularity, and endpoint conditions before selecting an option.
```

## Iteration 4
- action: patch 'math_advanced_options_analysis'
- val score: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 5
- action: no_action ''
- val score: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 6
- action: no_action ''
- val score: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 7
- action: patch 'math_advanced_options_analysis'
- val score: n/a
- decision: **no_change**
- diff:
```diff

```
