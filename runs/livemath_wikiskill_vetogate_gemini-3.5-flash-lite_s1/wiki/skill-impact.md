# Skill Impact Tracker

## Iteration 0
- action: create 'advanced_math_physics_strategy'
- val score: 0.562
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,17 @@
+### advanced_math_physics_strategy/SKILL.md
+---
+name: advanced_math_physics_strategy
+description: Strategy for handling advanced graduate-level mathematics and physics multiple-choice questions with complex theoretical statements and distractors.
+---
+
+## When to Apply
+- When answering advanced graduate-level mathematics, mathematical physics, or model theory questions (e.g., differential geometry, PDEs, SDEs on Lie algebras, o-minimal theories).
+- When the choices include catch-all options like "One of the remaining options is correct, but a stronger result can be proven", all conditions being equivalent, or subtle quantified Hölder/regularity statements.
+
+## When NOT to Apply
+- Standard undergraduate calculus, basic linear algebra, or elementary arithmetic questions.
+
+## Instructions
+1. Do not rely on superficial terminology matching or plausible-sounding specific formulas in distractors.
+2. Carefully evaluate whether theoretical equivalence holds across all stated conditions or if catch-all / stronger result options (often option A or C) are intended by the expert authors.
+3. Verify boundary conditions, exact regularity exponents, and domain-specific compactness or flatness assumptions rigorously.
```

## Iteration 1
- action: create 'math_physics_catch_all_strategy'
- val score: 0.438
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,17 @@
+### math_physics_catch_all_strategy/SKILL.md
+---
+name: math_physics_catch_all_strategy
+description: Strategy for handling graduate-level mathematics and physics questions where options include catch-all phrases like "One of the remaining options is correct, but a stronger result can be proven".
+---
+
+## When to Apply
+- When answering advanced graduate-level mathematics, geometric measure theory, or mathematical physics multiple-choice questions.
+- When one of the choices is a meta-option such as "One of the remaining options is correct, but a stronger result can be proven" (or similar variations).
+
+## When NOT to Apply
+- Standard computational undergraduate mathematics or elementary calculus/algebra questions.
+
+## Instructions
+1. Be highly vigilant when encountering catch-all or "stronger result can be proven" options in esoteric mathematical physics and measure theory questions.
+2. Do not assume a complex-looking explicit formula or standard convergence result is the intended final answer if a meta-option asserting the existence of a stronger result is present.
+3. Verify whether subtle hypotheses, boundary correction terms, or stronger compactness/regularity claims make the meta-option or alternative formulations rigorously superior.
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
- action: no_action ''
- val score: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 5
- action: create 'advanced_math_physics_metatheorem_strategy'
- val score: 0.562
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,17 @@
+### advanced_math_physics_metatheorem_strategy/SKILL.md
+---
+name: advanced_math_physics_metatheorem_strategy
+description: Strategy for handling advanced graduate-level mathematics and physics multiple-choice questions where 'stronger result / one of the remaining options is correct' meta-options are present.
+---
+
+## When to Apply
+- When answering advanced graduate-level mathematics, geometric measure theory, metric geometry, advanced analysis, or mathematical physics multiple-choice questions.
+- When one of the choices is a meta-option such as 'One of the remaining options is correct, but a stronger result can be proven' (often option A, B, or E).
+
+## When NOT to Apply
+- Standard undergraduate computational or elementary calculus/linear algebra questions.
+
+## Instructions
+1. Do not reflexively select specific explicit formulas or inequality bounds simply because they look detailed or plausible.
+2. Carefully verify whether topological, regularity, or measure-theoretic hypotheses allow for a strictly stronger result or if a meta-option asserting the existence of a stronger result is the intended rigorous answer by the authors.
+3. Check edge cases, boundary regularity terms, and hypotheses on domains and parameters (e.g., critical dimensions, sharp exponents, or non-compactness) before committing to a specific formula.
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
