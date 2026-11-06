# Skill Impact Tracker

## Iteration 0
- action: create 'advanced_math_multiple_choice_verification'
- val score: 0.562
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,18 @@
+### advanced_math_multiple_choice_verification/SKILL.md
+---
+name: advanced_math_multiple_choice_verification
+description: Rigorously verify advanced mathematical statements in topology, differential geometry, stochastic processes, and model theory, avoiding premature selection of 'one of the remaining options is correct' or weaker/stronger distractors.
+---
+
+## When to Apply
+- When solving advanced multiple-choice mathematical reasoning questions (e.g., differential equations, stochastic SDE moments, o-minimal model theory, geometric measure theory).
+- When options include subtle distinctions between exact equalities versus bounds, universal versus existential quantifiers, or boundary/compatibility correction terms.
+
+## When NOT to Apply
+- Simple arithmetic or elementary algebraic calculations.
+
+## Instructions
+1. **Analyze Quantifiers and Equality/Inequality Nuances**: Check whether exact formulas (e.g., exact moment formulas, exact threshold constants) are proven or if inequalities/bounds are stated. Do not assume bounds if exact formulas are known.
+2. **Verify Compatibility and Boundary Conditions**: In PDEs or geometric measure theory, check whether flatness/compatibility assumptions near boundaries or grazing sets are required for sharp regularity or if they can be relaxed.
+3. **Beware of Distractor Traps**: Evaluate whether "one of the remaining options is correct" (often a meta-distractor) is a genuine indicator or if a specific explicit option (like an exact equality or full equivalence) is mathematically proven.
+4. **Cross-Check Definitions**: Ensure terms such as generalized series, Casimir eigenvalues, or transseriality axioms match the strongest valid theorems.
```

## Iteration 1
- action: patch 'advanced_math_multiple_choice_verification'
- val score: 0.469
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -15,4 +15,5 @@
 1. **Analyze Quantifiers and Equality/Inequality Nuances**: Check whether exact formulas (e.g., exact moment formulas, exact threshold constants) are proven or if inequalities/bounds are stated. Do not assume bounds if exact formulas are known.
 2. **Verify Compatibility and Boundary Conditions**: In PDEs or geometric measure theory, check whether flatness/compatibility assumptions near boundaries or grazing sets are required for sharp regularity or if they can be relaxed.
 3. **Beware of Distractor Traps**: Evaluate whether "one of the remaining options is correct" (often a meta-distractor) is a genuine indicator or if a specific explicit option (like an exact equality or full equivalence) is mathematically proven.
-4. **Cross-Check Definitions**: Ensure terms such as generalized series, Casimir eigenvalues, or transseriality axioms match the strongest valid theorems.+4. **Cross-Check Definitions**: Ensure terms such as generalized series, Casimir eigenvalues, or transseriality axioms match the strongest valid theorems.
+5. **Check for Comprehensive Equivalences and Meta-Distractors**: When questions list multiple conditions (e.g., model-theoretic conditions or topological properties) or offer 'One of the remaining options is correct, but a stronger result can be proven' versus explicit formulas/inequalities, verify whether all stated conditions are mutually equivalent (such that all statements hold simultaneously) or if a meta-statement correctly captures a stronger overarching theorem.

```

## Iteration 2
- action: patch 'advanced_math_multiple_choice_verification'
- val score: 0.594
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -15,4 +15,5 @@
 1. **Analyze Quantifiers and Equality/Inequality Nuances**: Check whether exact formulas (e.g., exact moment formulas, exact threshold constants) are proven or if inequalities/bounds are stated. Do not assume bounds if exact formulas are known.
 2. **Verify Compatibility and Boundary Conditions**: In PDEs or geometric measure theory, check whether flatness/compatibility assumptions near boundaries or grazing sets are required for sharp regularity or if they can be relaxed.
 3. **Beware of Distractor Traps**: Evaluate whether "one of the remaining options is correct" (often a meta-distractor) is a genuine indicator or if a specific explicit option (like an exact equality or full equivalence) is mathematically proven.
-4. **Cross-Check Definitions**: Ensure terms such as generalized series, Casimir eigenvalues, or transseriality axioms match the strongest valid theorems.+4. **Cross-Check Definitions**: Ensure terms such as generalized series, Casimir eigenvalues, or transseriality axioms match the strongest valid theorems.
+5. **Verify Exact Formulas and Scaling Exponents**: When questions distinguish between bounds ($O(\cdot)$) and exact asymptotic equivalents or exact moment formulas, rigorously check whether the exact coefficient or exponent is proven via explicit differential equations, characteristic methods, or Casimir/representation calculations. Do not default to inequalities when exact equalities are derivable.

```

## Iteration 3
- action: patch 'advanced_math_multiple_choice_verification'
- val score: 0.562
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -17,3 +17,4 @@
 3. **Beware of Distractor Traps**: Evaluate whether "one of the remaining options is correct" (often a meta-distractor) is a genuine indicator or if a specific explicit option (like an exact equality or full equivalence) is mathematically proven.
 4. **Cross-Check Definitions**: Ensure terms such as generalized series, Casimir eigenvalues, or transseriality axioms match the strongest valid theorems.
 5. **Verify Exact Formulas and Scaling Exponents**: When questions distinguish between bounds ($O(\cdot)$) and exact asymptotic equivalents or exact moment formulas, rigorously check whether the exact coefficient or exponent is proven via explicit differential equations, characteristic methods, or Casimir/representation calculations. Do not default to inequalities when exact equalities are derivable.
+6. **Evaluate Meta-Distractor Validity**: When an option states 'One of the remaining options is correct, but a stronger result can be proven', rigorously check whether the specific explicit formula, exact asymptotic bound, or full equivalence (such as complete o-minimal constructibility equivalences or exact moment formulas) is already fully stated and proven in one of the other options. Do not default to the meta-distractor when the explicit theorem or equality is definitively established.

```

## Iteration 4
- action: no_action ''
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
- action: patch 'advanced_math_multiple_choice_verification'
- val score: 0.531
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -17,3 +17,4 @@
 3. **Beware of Distractor Traps**: Evaluate whether "one of the remaining options is correct" (often a meta-distractor) is a genuine indicator or if a specific explicit option (like an exact equality or full equivalence) is mathematically proven.
 4. **Cross-Check Definitions**: Ensure terms such as generalized series, Casimir eigenvalues, or transseriality axioms match the strongest valid theorems.
 5. **Verify Exact Formulas and Scaling Exponents**: When questions distinguish between bounds ($O(\cdot)$) and exact asymptotic equivalents or exact moment formulas, rigorously check whether the exact coefficient or exponent is proven via explicit differential equations, characteristic methods, or Casimir/representation calculations. Do not default to inequalities when exact equalities are derivable.
+6. **Evaluate Meta-Distractor Validity**: When an option states 'One of the remaining options is correct, but a stronger result can be proven', rigorously check whether the specific explicit formula, exact asymptotic bound, or full equivalence (such as complete partition regularity in Ramsey theory or exact moment formulas) is already fully stated and proven in one of the other options. Do not default to the meta-distractor when the explicit theorem or equality is definitively established.

```

## Iteration 7
- action: no_action ''
- val score: n/a
- decision: **no_change**
- diff:
```diff

```
