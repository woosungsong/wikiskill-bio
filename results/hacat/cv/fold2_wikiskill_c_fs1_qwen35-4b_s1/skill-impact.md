# Skill Impact Tracker

## Iteration 0
- action: create 'cell_morphology_analysis'
- val balanced accuracy: 0.778
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,23 @@
+### cell_morphology_analysis/SKILL.md
+---
+name: cell_morphology_analysis
+description: Analyzes bright-field microscopy image patches to classify adherent cells as dead (0) or alive (1) based on visible morphology.
+
+## When to Apply
+- When classifying bright-field microscopy image patches of adherent cells
+- When the model is uncertain about cell viability due to ambiguous morphological features
+- When previous classifications show high uncertainty or conflicting signals
+
+## When NOT to Apply
+- When the image is too blurry or low resolution to make reliable morphological assessments
+- When the cell is clearly outside the field of view or partially occluded
+- When the task requires additional context beyond visible morphology (e.g., time-lapse data, staining information)
+
+## Instructions
+1. **Assess Membrane Integrity**: Look for smooth, continuous cell boundaries. Note any irregularities like blebbing, shrinkage, or fragmentation.
+2. **Evaluate Cytoplasmic Texture**: Check for uniformity vs. granularity/fragmentation. Note any signs of lysis or disintegration.
+3. **Examine Nuclear Features**: Look for intact nuclei with visible nucleoli vs. condensed, dark, or fragmented nuclei.
+4. **Consider Contextual Clues**: Evaluate overall cell shape, density, and presence of debris or artifacts.
+5. **Synthesize Findings**: Weigh all morphological indicators together rather than relying on a single feature. Consider that some features (e.g., bright cytoplasm) can be present in both live and stressed cells.
+6. **Classify**: Assign 0 (dead) if multiple indicators suggest cell death (membrane collapse, fragmentation, nuclear condensation). Assign 1 (alive) if multiple indicators suggest viability (intact membranes, organized organelles, no lysis).
+7. **Provide Rationale**: Clearly state which morphological features support your classification and note any ambiguous features that were considered.
```

## Iteration 1
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 2
- action: patch 'cell_morphology_analysis'
- val balanced accuracy: 0.797
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -20,4 +20,5 @@
 4. **Consider Contextual Clues**: Evaluate overall cell shape, density, and presence of debris or artifacts.
 5. **Synthesize Findings**: Weigh all morphological indicators together rather than relying on a single feature. Consider that some features (e.g., bright cytoplasm) can be present in both live and stressed cells.
 6. **Classify**: Assign 0 (dead) if multiple indicators suggest cell death (membrane collapse, fragmentation, nuclear condensation). Assign 1 (alive) if multiple indicators suggest viability (intact membranes, organized organelles, no lysis).
-7. **Provide Rationale**: Clearly state which morphological features support your classification and note any ambiguous features that were considered.+7. **Provide Rationale**: Clearly state which morphological features support your classification and note any ambiguous features that were considered.
+8. **Dataset-Specific Nuance**: For `live10_MMStack` images, be cautious with features like 'dark nuclear regions' or 'granular cytoplasm'—these may represent normal variation or imaging artifacts rather than death. Only classify as dead (0) if multiple indicators (e.g., membrane collapse, fragmentation, lysis) are present. For `B2-10x_MMStack`, apply standard heuristics more strictly: darkness, condensation, and fragmentation are strong indicators of death.

```

## Iteration 3
- action: patch 'cell_morphology_analysis'
- val balanced accuracy: 0.696
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -21,4 +21,7 @@
 5. **Synthesize Findings**: Weigh all morphological indicators together rather than relying on a single feature. Consider that some features (e.g., bright cytoplasm) can be present in both live and stressed cells.
 6. **Classify**: Assign 0 (dead) if multiple indicators suggest cell death (membrane collapse, fragmentation, nuclear condensation). Assign 1 (alive) if multiple indicators suggest viability (intact membranes, organized organelles, no lysis).
 7. **Provide Rationale**: Clearly state which morphological features support your classification and note any ambiguous features that were considered.
-8. **Dataset-Specific Nuance**: For `live10_MMStack` images, be cautious with features like 'dark nuclear regions' or 'granular cytoplasm'—these may represent normal variation or imaging artifacts rather than death. Only classify as dead (0) if multiple indicators (e.g., membrane collapse, fragmentation, lysis) are present. For `B2-10x_MMStack`, apply standard heuristics more strictly: darkness, condensation, and fragmentation are strong indicators of death.
+8. **Dataset-Specific Nuance**: 
+   - **For `live10_MMStack`**: Viable cells frequently exhibit 'granular cytoplasm', 'refractile/bright cytoplasm', and 'slightly irregular boundaries'. Do NOT classify as dead (0) based solely on these features. Only classify as dead if there is clear evidence of membrane collapse, fragmentation, blebbing, or complete lysis. 'Dark nuclear regions' in live10 may represent normal nuclear density, not condensation.
+   - **For `B2-10x_MMStack`**: Apply standard heuristics strictly. 'Dark/condensed nuclei', 'granular/disorganized cytoplasm', and 'fragmented boundaries' are strong indicators of death (0).
+   - **Priority Rule**: For live10, prioritize 'membrane integrity' and 'absence of fragmentation/lysis' over cytoplasmic texture or nuclear appearance. A cell with intact membrane and no fragmentation is likely alive (1) even with granular cytoplasm or refractile features.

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
- action: patch 'cell_morphology_analysis'
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```
