# Skill Impact Tracker

## Iteration 0
- action: create 'morphological_confidence_check'
- val balanced accuracy: 0.655
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,20 @@
+### morphological_confidence_check/SKILL.md
+---
+name: morphological_confidence_check
+description: Evaluates whether observed morphological features are sufficient to confidently classify cell viability. If structures are indistinguishable due to blur, low contrast, or partial capture, the agent should flag the task for review rather than defaulting to 'dead'.
+
+## When to Apply
+- When the agent observes: "blurred background", "no distinct cell boundaries", "uniform gray texture", "lack of defined structures", or "faint/indistinct morphology".
+- When the agent cannot confirm the presence of nuclei, organelles, or clear cell boundaries due to image quality or patch positioning.
+- When the patch contains only debris or fragmented remnants without clear evidence of a living cell.
+
+## When NOT to Apply
+- When clear, high-contrast boundaries and organelles are visible, even if the cell is not perfectly circular.
+- When the agent can confidently identify signs of lysis, fragmentation, or necrosis (e.g., "membrane rupture", "cytoplasmic collapse", "dark irregular debris with no internal structure").
+
+## Instructions
+1. If the agent observes low image quality (blur, low contrast) or indistinct structures, do NOT classify as 'dead' (0).
+2. Instead, flag the task for human review or request a higher-quality patch.
+3. If the patch shows only debris or fragmented remnants without clear evidence of a living cell, flag as 'out of bounds' or 'debris only' rather than 'dead cell'.
+4. Only classify as 'dead' (0) when there is clear evidence of lysis, fragmentation, or necrosis (e.g., "membrane rupture", "cytoplasmic collapse", "dark irregular debris with no internal structure").
+5. If structures are faint but internally organized (e.g., "faint cytoplasmic texture", "dim but continuous outline"), classify as 'alive' (1) rather than 'dead'.
```

## Iteration 1
- action: patch 'morphological_confidence_check'
- val balanced accuracy: 0.734
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -12,7 +12,11 @@
 - When clear, high-contrast boundaries and organelles are visible, even if the cell is not perfectly circular.
 - When the agent can confidently identify signs of lysis, fragmentation, or necrosis (e.g., "membrane rupture", "cytoplasmic collapse", "dark irregular debris with no internal structure").
 
-## Instructions
+1. If the agent observes low image quality (blur, low contrast) or indistinct structures, do NOT classify as 'dead' (0). Instead, flag the task for human review or request a higher-quality patch.
+2. If the patch shows only debris, fragmented remnants, or signs of lysis (e.g., 'membrane rupture', 'cytoplasmic collapse', 'dark irregular debris with no internal structure'), DO NOT classify as 'dead' (0). Instead, flag as 'out of bounds' or 'debris only' and request a higher-quality patch.
+3. Only classify as 'dead' (0) when there is CLEAR evidence of a dead cell with defined boundaries but no internal structure (e.g., 'shrunken membrane', 'condensed nucleus', 'fragmented but organized cytoplasm').
+4. If structures are faint but internally organized (e.g., 'faint cytoplasmic texture', 'dim but continuous outline'), classify as 'alive' (1) rather than 'dead'.
+5. If the agent cannot confirm the presence of nuclei, organelles, or clear cell boundaries due to image quality or patch positioning, flag the task for review rather than defaulting to 'dead'.
 1. If the agent observes low image quality (blur, low contrast) or indistinct structures, do NOT classify as 'dead' (0).
 2. Instead, flag the task for human review or request a higher-quality patch.
 3. If the patch shows only debris or fragmented remnants without clear evidence of a living cell, flag as 'out of bounds' or 'debris only' rather than 'dead cell'.

```

## Iteration 2
- action: patch 'morphological_confidence_check'
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 3
- action: patch 'morphological_confidence_check'
- val balanced accuracy: 0.746
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -21,4 +21,5 @@
 2. Instead, flag the task for human review or request a higher-quality patch.
 3. If the patch shows only debris or fragmented remnants without clear evidence of a living cell, flag as 'out of bounds' or 'debris only' rather than 'dead cell'.
 4. Only classify as 'dead' (0) when there is clear evidence of lysis, fragmentation, or necrosis (e.g., "membrane rupture", "cytoplasmic collapse", "dark irregular debris with no internal structure").
-5. If structures are faint but internally organized (e.g., "faint cytoplasmic texture", "dim but continuous outline"), classify as 'alive' (1) rather than 'dead'.+5. If structures are faint but internally organized (e.g., "faint cytoplasmic texture", "dim but continuous outline"), classify as 'alive' (1) rather than 'dead'.
+6. If the agent observes 'dark irregular debris', 'fragmented remnants without defined cell boundaries', or 'membrane rupture' but cannot confirm the presence of a living cell, DO NOT classify as 'dead' (0). Instead, flag the task for human review or request a higher-quality patch, as the patch may contain only debris from a living cell (out of bounds scenario).

```

## Iteration 4
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 5
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 6
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 7
- action: patch 'morphological_confidence_check'
- val balanced accuracy: 0.722
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -9,6 +9,9 @@
 - When the patch contains only debris or fragmented remnants without clear evidence of a living cell.
 
 ## When NOT to Apply
+- When clear, high-contrast boundaries and organelles are visible, even if the cell is not perfectly circular.
+- When the agent can confidently identify signs of lysis, fragmentation, or necrosis (e.g., "membrane rupture", "cytoplasmic collapse", "dark irregular debris with no internal structure") **AND** the morphology is consistent with a dead cell (e.g., "shrunken membrane", "condensed nucleus", "fragmented but organized cytoplasm").
+- **CRITICAL**: When the agent observes "dark irregular debris", "fragmented remnants without defined cell boundaries", or "membrane rupture" but **cannot confirm the presence of a living cell**, DO NOT classify as 'dead' (0). Instead, flag the task for human review or request a higher-quality patch, as the patch may contain only debris from a living cell (out of bounds scenario).
 - When clear, high-contrast boundaries and organelles are visible, even if the cell is not perfectly circular.
 - When the agent can confidently identify signs of lysis, fragmentation, or necrosis (e.g., "membrane rupture", "cytoplasmic collapse", "dark irregular debris with no internal structure").
 

```
