# Skill Impact Tracker

## Iteration 0
- action: create 'cell-viability-hierarchy'
- val balanced accuracy: 0.688
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,19 @@
+### cell-viability-hierarchy/SKILL.md
+---
+name: cell-viability-hierarchy
+description: Enforces a hierarchical feature weighting system for cell viability classification, prioritizing membrane integrity over nuclear state and cytoplasmic texture.
+
+## When to Apply
+- When the agent predicts 'dead' (0) based primarily on 'dark/condensed nuclei' or 'granular cytoplasm' without sufficient evidence of membrane lysis or structural collapse.
+- When the agent fails to distinguish between normal chromatin condensation (e.g., interphase) and pathological pyknosis.
+- When the agent treats 'granular' cytoplasm as a definitive death signal regardless of nuclear state.
+
+## When NOT to Apply
+- When the agent correctly identifies 'intact cell membranes' and 'refractile cytoplasm' as primary indicators of viability.
+- When the agent observes clear signs of membrane lysis, cytoplasmic fragmentation, or pyknotic nuclei accompanied by structural collapse.
+
+## Instructions
+1. **Membrane Integrity First**: Check for clear, continuous cell boundaries. If boundaries are intact and continuous, prioritize 'alive' (1) unless accompanied by severe cytoplasmic collapse or fragmentation.
+2. **Nuclear State Second**: Evaluate nuclear state (refractile vs. condensed). Dark/condensed nuclei alone are not sufficient for 'dead' (0); they must be accompanied by membrane loss or cytoplasmic fragmentation.
+3. **Cytoplasmic Texture Third**: Treat 'granular' or 'dense' cytoplasm as a potential death signal only when combined with nuclear condensation or membrane loss. If cytoplasm is granular but the nucleus is refractile and membranes are intact, classify as 'alive' (1).
+4. **Final Decision**: If membrane integrity is intact and no clear signs of structural collapse are present, default to 'alive' (1) even if nuclei appear dark or condensed.
```

## Iteration 1
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 2
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 3
- action: patch 'cell-viability-hierarchy'
- val balanced accuracy: 0.760
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -1,18 +1,24 @@
 ### cell-viability-hierarchy/SKILL.md
 ---
 name: cell-viability-hierarchy
-description: Enforces a hierarchical feature weighting system for cell viability classification, prioritizing membrane integrity over nuclear state and cytoplasmic texture.
+Enforces a hierarchical feature weighting system for cell viability classification, prioritizing nuclear state (dark/condensed) as the primary indicator of death, followed by membrane integrity and cytoplasmic texture.: Enforces a hierarchical feature weighting system for cell viability classification, prioritizing membrane integrity over nuclear state and cytoplasmic texture.
 
-## When to Apply
+- When the agent predicts 'alive' (1) despite observing 'dark/condensed nuclei' or 'pyknotic features' without sufficient evidence of membrane lysis or structural collapse.
+- When the agent fails to distinguish between normal chromatin condensation (e.g., interphase) and pathological pyknosis.
+- When the agent treats 'granular' cytoplasm as a definitive death signal regardless of nuclear state.
 - When the agent predicts 'dead' (0) based primarily on 'dark/condensed nuclei' or 'granular cytoplasm' without sufficient evidence of membrane lysis or structural collapse.
 - When the agent fails to distinguish between normal chromatin condensation (e.g., interphase) and pathological pyknosis.
 - When the agent treats 'granular' cytoplasm as a definitive death signal regardless of nuclear state.
 
-## When NOT to Apply
+- When the agent correctly identifies 'intact cell membranes' and 'refractile cytoplasm' as primary indicators of viability AND the nuclei are clearly refractile (not dark/condensed).
+- When the agent observes clear signs of membrane lysis, cytoplasmic fragmentation, or pyknotic nuclei accompanied by structural collapse.
 - When the agent correctly identifies 'intact cell membranes' and 'refractile cytoplasm' as primary indicators of viability.
 - When the agent observes clear signs of membrane lysis, cytoplasmic fragmentation, or pyknotic nuclei accompanied by structural collapse.
 
-## Instructions
+1. **Nuclear State First**: Evaluate nuclear state (refractile vs. condensed). Dark/condensed nuclei or pyknotic features are primary indicators of 'dead' (0); they should trigger a 'dead' prediction even if the membrane appears intact.
+2. **Membrane Integrity Second**: Check for clear, continuous cell boundaries. If boundaries are intact but the nucleus is dark/condensed, classify as 'dead' (0). Membrane loss alone is not required for death detection if nuclear condensation is present.
+3. **Cytoplasmic Texture Third**: Treat 'granular' or 'dense' cytoplasm as a potential death signal only when combined with nuclear condensation or membrane loss. If cytoplasm is granular but the nucleus is refractile and membranes are intact, classify as 'alive' (1).
+4. **Final Decision**: If the nucleus is dark/condensed or pyknotic, default to 'dead' (0) even if the membrane appears intact. Only classify as 'alive' (1) if the nucleus is clearly refractile and not condensed.
 1. **Membrane Integrity First**: Check for clear, continuous cell boundaries. If boundaries are intact and continuous, prioritize 'alive' (1) unless accompanied by severe cytoplasmic collapse or fragmentation.
 2. **Nuclear State Second**: Evaluate nuclear state (refractile vs. condensed). Dark/condensed nuclei alone are not sufficient for 'dead' (0); they must be accompanied by membrane loss or cytoplasmic fragmentation.
 3. **Cytoplasmic Texture Third**: Treat 'granular' or 'dense' cytoplasm as a potential death signal only when combined with nuclear condensation or membrane loss. If cytoplasm is granular but the nucleus is refractile and membranes are intact, classify as 'alive' (1).

```

## Iteration 4
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 5
- action: patch 'cell-viability-hierarchy'
- val balanced accuracy: 0.722
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -22,4 +22,7 @@
 1. **Membrane Integrity First**: Check for clear, continuous cell boundaries. If boundaries are intact and continuous, prioritize 'alive' (1) unless accompanied by severe cytoplasmic collapse or fragmentation.
 2. **Nuclear State Second**: Evaluate nuclear state (refractile vs. condensed). Dark/condensed nuclei alone are not sufficient for 'dead' (0); they must be accompanied by membrane loss or cytoplasmic fragmentation.
 3. **Cytoplasmic Texture Third**: Treat 'granular' or 'dense' cytoplasm as a potential death signal only when combined with nuclear condensation or membrane loss. If cytoplasm is granular but the nucleus is refractile and membranes are intact, classify as 'alive' (1).
-4. **Final Decision**: If membrane integrity is intact and no clear signs of structural collapse are present, default to 'alive' (1) even if nuclei appear dark or condensed.+4. **Final Decision**: If membrane integrity is intact and no clear signs of structural collapse are present, default to 'alive' (1) even if nuclei appear dark or condensed.
+- When the agent predicts 'alive' (1) despite observing 'dark/condensed nuclei' without additional evidence of cytoplasmic granularity or membrane loss.
+- When the agent observes 'dark/condensed nuclei' but also 'granular cytoplasm' and 'intact membranes' - in this case, classify as 'alive' (1) unless there is clear structural collapse.
+5. **Combined Signal Requirement**: For a 'dead' (0) classification, require at least TWO of the following: (a) dark/condensed nuclei, (b) granular/dense cytoplasm, (c) membrane loss/fragmentation. If only one signal is present (e.g., dark nuclei alone with intact membrane and uniform cytoplasm), default to 'alive' (1).

```

## Iteration 6
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 7
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```
