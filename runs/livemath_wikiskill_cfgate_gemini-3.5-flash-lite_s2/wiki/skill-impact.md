# Skill Impact Tracker

## Iteration 0
- action: create 'rigorous_math_option_verification'
- val score: 0.625
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,18 @@
+### rigorous_math_option_verification/SKILL.md
+---
+name: rigorous_math_option_verification
+description: Rigorously verify mathematical options by checking exact quantifiers, boundary conditions, indices, and formulas rather than relying on high-level semantic matching.
+---
+
+## When to Apply
+- When answering advanced mathematical, theoretical physics, or probability multiple-choice questions where options differ by subtle exponents, indices, domain bounds, or boundary/flatness conditions.
+- When multiple options look plausible and differ only in constants, exponents, or specific hypotheses (e.g. existence with or without a smoothness/flatness assumption).
+
+## When NOT to Apply
+- Simple arithmetic or direct computation questions with unambiguously unique numerical answers.
+
+## Instructions
+1. Break down every option into its exact logical components: quantifiers, parameter ranges, and required hypotheses.
+2. Trace the exact theorem or derivation step that guarantees the tightest/strongest result.
+3. Verify whether weaker statements are incorrectly chosen over stronger statements, or vice-versa depending on the question's phrasing ('strongest statement').
+4. Never guess based on superficial familiarity; explicitly match every term in the chosen option against the mathematical problem statement.
```

## Iteration 1
- action: patch 'rigorous_math_option_verification'
- val score: 0.500
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -15,4 +15,5 @@
 1. Break down every option into its exact logical components: quantifiers, parameter ranges, and required hypotheses.
 2. Trace the exact theorem or derivation step that guarantees the tightest/strongest result.
 3. Verify whether weaker statements are incorrectly chosen over stronger statements, or vice-versa depending on the question's phrasing ('strongest statement').
-4. Never guess based on superficial familiarity; explicitly match every term in the chosen option against the mathematical problem statement.+4. Never guess based on superficial familiarity; explicitly match every term in the chosen option against the mathematical problem statement.
+5. Beware of distractor options that present overly specific closed-form exact equalities (e.g., exact moment formulas or exact combinatorial counts) when bounds, asymptotic rates, or conditional existence statements are actually the rigorous theorems. Conversely, verify whether exact formulas (like option (C) vs bounds) are indeed valid exact solutions derived from Casimir eigenvalues or representation theory.

```

## Iteration 2
- action: patch 'rigorous_math_option_verification'
- val score: 0.594
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -15,4 +15,5 @@
 1. Break down every option into its exact logical components: quantifiers, parameter ranges, and required hypotheses.
 2. Trace the exact theorem or derivation step that guarantees the tightest/strongest result.
 3. Verify whether weaker statements are incorrectly chosen over stronger statements, or vice-versa depending on the question's phrasing ('strongest statement').
-4. Never guess based on superficial familiarity; explicitly match every term in the chosen option against the mathematical problem statement.+4. Never guess based on superficial familiarity; explicitly match every term in the chosen option against the mathematical problem statement.
+5. Carefully evaluate whether an explicit closed-form formula option (such as an exact moment or asymptotic series) is genuinely a complete theorem or if it represents a distractor where a stronger, more general, or logically superior statement (such as 'One of the remaining options is correct, but a stronger result can be proven') holds.

```

## Iteration 3
- action: patch 'rigorous_math_option_verification'
- val score: 0.562
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -15,4 +15,5 @@
 1. Break down every option into its exact logical components: quantifiers, parameter ranges, and required hypotheses.
 2. Trace the exact theorem or derivation step that guarantees the tightest/strongest result.
 3. Verify whether weaker statements are incorrectly chosen over stronger statements, or vice-versa depending on the question's phrasing ('strongest statement').
-4. Never guess based on superficial familiarity; explicitly match every term in the chosen option against the mathematical problem statement.+4. Never guess based on superficial familiarity; explicitly match every term in the chosen option against the mathematical problem statement.
+5. Specifically examine whether options claiming 'a stronger result can be proven' or precise domain/flatness assumptions are required, preventing premature selection of superficially exact formulas or incomplete statements.

```

## Iteration 4
- action: no_action ''
- val score: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 5
- action: patch 'rigorous_math_option_verification'
- val score: 0.438
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -15,4 +15,5 @@
 1. Break down every option into its exact logical components: quantifiers, parameter ranges, and required hypotheses.
 2. Trace the exact theorem or derivation step that guarantees the tightest/strongest result.
 3. Verify whether weaker statements are incorrectly chosen over stronger statements, or vice-versa depending on the question's phrasing ('strongest statement').
-4. Never guess based on superficial familiarity; explicitly match every term in the chosen option against the mathematical problem statement.+4. Never guess based on superficial familiarity; explicitly match every term in the chosen option against the mathematical problem statement.
+5. Specifically check whether any option states 'One of the remaining options is correct, but a stronger result can be proven' or similar catch-all assertions. Verify whether explicit formulas, specific colorings, or restricted domains are actually special cases of broader, unconditional theorems that render the catch-all option correct.

```

## Iteration 6
- action: no_action ''
- val score: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 7
- action: create 'math_catch_all_stronger_result_verification'
- val score: 0.500
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -1,3 +1,21 @@
+### math_catch_all_stronger_result_verification/SKILL.md
+---
+name: math_catch_all_stronger_result_verification
+description: Carefully evaluate advanced mathematical multiple-choice questions containing catch-all options regarding stronger results, avoiding premature selection of superficial formulas or incomplete bounds.
+---
+
+## When to Apply
+- When answering advanced mathematical reasoning questions where one of the options states 'One of the remaining options is correct, but a stronger result can be proven' or similar catch-all assertions.
+- When multiple choices present explicit exact formulas, bounds, or restricted hypotheses that might be special cases of more general theorems.
+
+## When NOT to Apply
+- Standard computational or direct calculation questions without conceptual or structural option phrasing.
+
+## Instructions
+1. Do not automatically choose or dismiss catch-all options ('One of the remaining options is correct...').
+2. Rigorously check whether explicit formulas, specific domain assumptions, or bounds are genuinely sharp and unconditional, or if they represent special cases that are superseded by a broader theorem.
+3. Verify whether the exact statement given in another option is fully valid and represents the strongest possible result, in which case the catch-all option is incorrect.
+4. Ensure that any added hypotheses (such as flatness, smoothness, or parameter constraints) are genuinely required for the theorem to hold rather than being artifacts of a particular proof technique. ### rigorous_math_option_verification/SKILL.md
 ---
 name: rigorous_math_option_verification

```
