# Skill Impact Tracker

## Iteration 0
- action: create 'cell_viability_reasoning'
- val balanced accuracy: 0.679
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,25 @@
+### cell_viability_reasoning/SKILL.md
+---
+name: cell_viability_reasoning
+description: Reasoning skill for classifying adherent cell viability based on bright-field morphology.
+
+## When to Apply
+- When analyzing bright-field microscopy image patches of adherent cells.
+- When the agent observes ambiguous features (e.g., dark nuclei, intact boundaries) that could indicate either life or death.
+
+## When NOT to Apply
+- When the cell is clearly lysed with no visible structure (trivial dead case).
+- When the cell is clearly refractile with distinct organelles and intact membrane (trivial alive case).
+- When the task requires sub-cellular localization or quantification.
+
+## Instructions
+1. **Assess Membrane Integrity**: Determine if the cell boundary is continuous, smooth, and unbroken. Fragmentation or collapse strongly suggests death.
+2. **Evaluate Nuclear Texture**: Check for signs of **pyknosis** (shrinkage, hyperchromasia, condensed chromatin). A dark, condensed nucleus alone is NOT definitive proof of death; it must be accompanied by other signs of necrosis.
+3. **Assess Cytoplasmic Refractility**: This is the **critical differentiator**.
+   - **Alive**: Cytoplasm should show bright, refractile structures (organelles, granules) with distinct texture.
+   - **Dead**: Cytoplasm appears uniform, amorphous, debris-like, or lacks refractile structures.
+4. **Synthesize Decision**:
+   - **Predict ALIVE (1)** ONLY if: (Intact Membrane) AND (Refractile Cytoplasm) AND (Nuclear texture is consistent with viable cell, not necessarily normal density).
+   - **Predict DEAD (0)** ONLY if: (Membrane rupture/collapse) OR (Loss of refractility/amorphous cytoplasm) OR (Clear pyknosis with structural disorganization).
+   - **Avoid False Negatives**: Do not predict alive if the cytoplasm is uniform and non-refractile, even if the membrane is intact.
+   - **Avoid False Positives**: Do not predict dead if the cytoplasm is refractile and organized, even if the nucleus appears dark or condensed.
```

## Iteration 1
- action: patch 'cell_viability_reasoning'
- val balanced accuracy: 0.718
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -12,7 +12,18 @@
 - When the cell is clearly refractile with distinct organelles and intact membrane (trivial alive case).
 - When the task requires sub-cellular localization or quantification.
 
-## Instructions
+1. **Assess Membrane Integrity**: Determine if the cell boundary is continuous, smooth, and unbroken. Fragmentation or collapse strongly suggests death, BUT this must be corroborated by other signs.
+2. **Evaluate Nuclear Texture**: Check for signs of **pyknosis** (shrinkage, hyperchromasia, condensed chromatin). A dark, condensed nucleus alone is NOT definitive proof of death; it must be accompanied by other signs of necrosis.
+3. **Assess Cytoplasmic Refractility**: This is the **PRIMARY differentiator** for viability.
+   - **Alive**: Cytoplasm MUST show bright, refractile structures (organelles, granules) with distinct texture. **Even if the nucleus appears dark or condensed, if the cytoplasm is clearly refractile and organized, the cell is ALIVE.**
+   - **Dead**: Cytoplasm appears uniform, amorphous, debris-like, or lacks refractile structures. **Loss of refractility is a stronger indicator of death than nuclear condensation alone.**
+4. **Synthesize Decision**:
+   - **Predict ALIVE (1)** ONLY if: (Intact Membrane) AND (Refractile Cytoplasm). **Nuclear texture is secondary**; a dark nucleus is acceptable if cytoplasm is refractile and organized.
+   - **Predict DEAD (0)** ONLY if: (Membrane rupture/collapse) OR (Loss of refractility/amorphous cytoplasm) OR (Clear pyknosis with structural disorganization).
+   - **Avoid False Negatives**: Do not predict alive if the cytoplasm is uniform and non-refractile, even if the membrane is intact.
+   - **Avoid False Positives**: Do NOT predict dead if the cytoplasm is refractile and organized, even if the nucleus appears dark or condensed or the boundary is slightly irregular. **Refractile cytoplasm trumps nuclear appearance.**
+   - **Avoid False Negatives**: Do not predict alive if the cytoplasm is uniform and non-refractile, even if the membrane is intact.
+   - **Avoid False Positives**: Do NOT predict dead if the cytoplasm is refractile and organized, even if the nucleus appears dark or condensed or the boundary is slightly irregular. **Refractile cytoplasm trumps nuclear appearance.**
 1. **Assess Membrane Integrity**: Determine if the cell boundary is continuous, smooth, and unbroken. Fragmentation or collapse strongly suggests death.
 2. **Evaluate Nuclear Texture**: Check for signs of **pyknosis** (shrinkage, hyperchromasia, condensed chromatin). A dark, condensed nucleus alone is NOT definitive proof of death; it must be accompanied by other signs of necrosis.
 3. **Assess Cytoplasmic Refractility**: This is the **critical differentiator**.

```

## Iteration 2
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 3
- action: patch 'cell_viability_reasoning'
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 4
- action: patch 'cell_viability_reasoning'
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 5
- action: patch 'cell_viability_reasoning'
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 6
- action: patch 'cell_viability_reasoning'
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 7
- action: patch 'cell_viability_reasoning'
- val balanced accuracy: 0.726
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -14,7 +14,10 @@
 
 1. **Assess Membrane Integrity**: Determine if the cell boundary is continuous, smooth, and unbroken. Fragmentation or collapse strongly suggests death, BUT this must be corroborated by other signs.
 2. **Evaluate Nuclear Texture**: Check for signs of **pyknosis** (shrinkage, hyperchromasia, condensed chromatin). A dark, condensed nucleus alone is NOT definitive proof of death; it must be accompanied by other signs of necrosis.
-3. **Assess Cytoplasmic Refractility**: This is the **PRIMARY differentiator** for viability.
+3. **Assess Cytoplasmic Refractility**: This is a **strong indicator** of viability, but not absolute.
+   - **Alive**: Cytoplasm shows bright, refractile structures (organelles, granules) with distinct texture.
+   - **Dead**: Cytoplasm appears uniform, amorphous, debris-like, or lacks refractile structures.
+   - **Note**: Loss of refractility is a strong indicator of death, but must be corroborated by other signs (e.g., pyknosis, membrane collapse).
    - **Alive**: Cytoplasm MUST show bright, refractile structures (organelles, granules) with distinct texture. **Even if the nucleus appears dark or condensed, if the cytoplasm is clearly refractile and organized, the cell is ALIVE.**
    - **Dead**: Cytoplasm appears uniform, amorphous, debris-like, or lacks refractile structures. **Loss of refractility is a stronger indicator of death than nuclear condensation alone.**
 4. **Synthesize Decision**:

```
