# Skill Impact Tracker

## Iteration 0
- action: create 'advanced_math_statement_analysis'
- val score: 0.500
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,18 @@
+### advanced_math_statement_analysis/SKILL.md
+---
+name: advanced_math_statement_analysis
+description: Strategies for evaluating complex mathematical reasoning questions, particularly when dealing with asymptotic limits, convergence sums, and meta-options like 'One of the remaining options is correct, but a stronger result can be proven'.
+---
+
+## When to Apply
+- When answering advanced graduate-level mathematics multiple-choice questions involving measure theory, differential geometry, stochastic calculus, or algebraic geometry.
+- When multiple choices present explicit formulas for limits, sums, or inequalities.
+
+## When NOT to Apply
+- Simple arithmetic or elementary algebra problems.
+- Questions with straightforward computational answers where no theoretical meta-options are present.
+
+## Instructions
+1. Carefully examine all options, noting whether an option claims exact equality, bounds, or states that a stronger result holds.
+2. In advanced benchmark datasets, verify whether hypotheses (such as smoothness, ergodicity, integrability, or uniformity over all parameters) are fully satisfied or if a more general/stronger formulation exists.
+3. Be particularly alert to options of the form 'One of the remaining options is correct, but a stronger result can be proven' when the stated formulas lack necessary uniformity or fail in boundary cases.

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
- action: no_action ''
- val score: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 4
- action: create 'advanced_math_meta_option_analysis'
- val score: 0.667
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,18 @@
+### advanced_math_meta_option_analysis/SKILL.md
+---
+name: advanced_math_meta_option_analysis
+description: Strategies for evaluating advanced mathematics multiple-choice questions involving existence, uniqueness, and meta-options such as 'One of the remaining options is correct, but a stronger result can be proven' or subtle boundary/flatness hypotheses.
+---
+
+## When to Apply
+- When answering advanced graduate-level mathematics questions in analysis, PDE, probability, or model theory where options distinguish between exact equality, strict inequalities, or the presence of meta-options ('One of the remaining options is correct, but a stronger result can be proven').
+- When hypotheses involve technical conditions like smoothness, decay, compact support, or flatness near singular sets (e.g., grazing sets).
+
+## When NOT to Apply
+- Elementary computation or straightforward algebraic simplification problems.
+- Questions without theoretical meta-options or subtle boundary/regularity distinctions.
+
+## Instructions
+1. Check if any option claims a strictly stronger result or states that a meta-option ('One of the remaining options is correct, but a stronger result can be proven') is valid.
+2. Carefully verify whether the stated hypotheses (such as boundary flatness, exact Hölder exponents, or exact moments) are strictly necessary or if removal/weakening of hypotheses is permitted by the more comprehensive option.
+3. Evaluate whether exact formulas or bounds hold globally without loss of parameters or if auxiliary conditions force a specific threshold.

```

## Iteration 5
- action: patch 'advanced_math_meta_option_analysis'
- val score: 0.500
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -16,3 +16,4 @@
 1. Check if any option claims a strictly stronger result or states that a meta-option ('One of the remaining options is correct, but a stronger result can be proven') is valid.
 2. Carefully verify whether the stated hypotheses (such as boundary flatness, exact Hölder exponents, or exact moments) are strictly necessary or if removal/weakening of hypotheses is permitted by the more comprehensive option.
 3. Evaluate whether exact formulas or bounds hold globally without loss of parameters or if auxiliary conditions force a specific threshold.
+4. Be particularly vigilant when options present meta-options ("One of the remaining options is correct, but a stronger result can be proven"); verify whether the specific generalization claimed in other options (such as extending from 2-colorings to any finite coloring, or removing unnecessary uniformity/regularity constraints) is mathematically valid and rigorously established.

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
