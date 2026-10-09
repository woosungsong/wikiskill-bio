# Skill Impact Tracker

## Iteration 0
- action: create 'advanced_math_distractor_skepticism'
- val score: 0.444
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,20 @@
+### advanced_math_distractor_skepticism/SKILL.md
+---
+name: advanced_math_distractor_skepticism
+description: Heightened skepticism toward sweeping equivalence claims, explicit extremal formulas, or universal claims in advanced graduate-level math, and careful consideration of option E ('a stronger result can be proven') or technical hypotheses.
+---
+
+## When to Apply
+- When answering advanced graduate-level or research-level mathematics questions (topology, geometry, PDE, model theory, ergodic theory) featuring multiple technical options.
+- When options claim sweeping equivalence of all conditions, universal convergence for *every* parameter/irrational, or give explicit formulas.
+- When option (E) is present as "One of the remaining options is correct, but a stronger result can be proven" or similar.
+
+## When NOT to Apply
+- Routine computational problems with straightforward algebraic or numerical derivations.
+- Problems where standard existence/uniqueness theorems directly match an explicit option without caveat.
+
+## Instructions
+1. Check whether technical hypotheses (such as boundary flatness, non-degeneracy, specific parameter ranges) are omitted or strictly required in the question statement.
+2. Do not automatically select sweeping equivalence claims (e.g., all conditions equivalent) or universal claims across all irrational numbers/parameters unless rigorously justified.
+3. Exercise extreme caution when option E ("a stronger result can be proven") is available; verify whether missing regularity conditions or subtle counterexamples make option E or a nuanced conditional statement correct.
+4. Ensure that any boundary or compatibility corrections in differential equations and variational problems are properly accounted for in the chosen inequality or formula.
```

## Iteration 1
- action: create 'extremal_option_skepticism'
- val score: 0.500
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,20 @@
+### extremal_option_skepticism/SKILL.md
+---
+name: extremal_option_skepticism
+description: Heightened skepticism toward sweeping equivalence claims, explicit extremal formulas, or universal claims in advanced graduate-level math, and careful consideration of option E ('a stronger result can be proven') or technical hypotheses.
+---
+
+## When to Apply
+- When answering advanced graduate-level or research-level mathematics questions (topology, geometry, PDE, model theory, ergodic theory) featuring multiple technical options.
+- When options claim sweeping equivalence of all conditions, universal convergence for *every* parameter/irrational, or give explicit formulas.
+- When option (E) is present as 'One of the remaining options is correct, but a stronger result can be proven' or similar.
+
+## When NOT to Apply
+- Routine computational problems with straightforward algebraic or numerical derivations.
+- Problems where standard existence/uniqueness theorems directly match an explicit option without caveat.
+
+## Instructions
+1. Check whether technical hypotheses (such as boundary flatness, non-degeneracy, specific parameter ranges) are omitted or strictly required in the question statement.
+2. Do not automatically select sweeping equivalence claims (e.g., all conditions equivalent) or universal claims across all irrational numbers/parameters unless rigorously justified.
+3. Exercise extreme caution when option E ('a stronger result can be proven') is available; verify whether missing regularity conditions or subtle counterexamples make option E or a nuanced conditional statement correct.
+4. Ensure that any boundary or compatibility corrections in differential equations and variational problems are properly accounted for in the chosen inequality or formula.
```

## Iteration 2
- action: create 'extremal_option_skepticism'
- val score: 0.611
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,20 @@
+### extremal_option_skepticism/SKILL.md
+---
+name: extremal_option_skepticism
+description: Heightened skepticism toward sweeping equivalence claims, explicit extremal formulas, or universal claims in advanced graduate-level math, and careful consideration of option E ('a stronger result can be proven') or technical hypotheses.
+---
+
+## When to Apply
+- When answering advanced graduate-level or research-level mathematics questions (topology, geometry, PDE, model theory, ergodic theory) featuring multiple technical options.
+- When options claim sweeping equivalence of all conditions, universal convergence for *every* parameter/irrational, or give explicit formulas.
+- When option (E) is present as 'One of the remaining options is correct, but a stronger result can be proven' or similar.
+
+## When NOT to Apply
+- Routine computational problems with straightforward algebraic or numerical derivations.
+- Problems where standard existence/uniqueness theorems directly match an explicit option without caveat.
+
+## Instructions
+1. Check whether technical hypotheses (such as boundary flatness, non-degeneracy, specific parameter ranges) are omitted or strictly required in the question statement.
+2. Do not automatically select sweeping equivalence claims (e.g., all conditions equivalent) or universal claims across all numbers/parameters unless rigorously justified.
+3. Exercise extreme caution when option E ('a stronger result can be proven') is available; verify whether missing regularity conditions or subtle counterexamples make option E or a nuanced conditional statement correct.
+4. Ensure that any boundary or compatibility corrections in differential equations and variational problems are properly accounted for in the chosen inequality or formula.

```

## Iteration 3
- action: no_action ''
- val score: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 4
- action: patch 'extremal_option_skepticism'
- val score: 0.611
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -18,3 +18,4 @@
 2. Do not automatically select sweeping equivalence claims (e.g., all conditions equivalent) or universal claims across all numbers/parameters unless rigorously justified.
 3. Exercise extreme caution when option E ('a stronger result can be proven') is available; verify whether missing regularity conditions or subtle counterexamples make option E or a nuanced conditional statement correct.
 4. Ensure that any boundary or compatibility corrections in differential equations and variational problems are properly accounted for in the chosen inequality or formula.
+5. Be especially wary of explicit formulas or detailed parameter-dependent upper/lower bounds in options (B), (C), (D), or (E) when option (A) ('One of the remaining options is correct, but a stronger result can be proven') or option (E) as a subtle non-extremal statement is present; rigorously check whether boundary conditions, exact invariant measures, or stronger asymptotic bounds invalidate explicit formulas.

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
- action: no_action ''
- val score: n/a
- decision: **no_change**
- diff:
```diff

```
