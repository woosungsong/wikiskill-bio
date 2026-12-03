# Skill Impact Tracker

## Iteration 0
- action: create 'morphological-death-indicators'
- val balanced accuracy: 0.700
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,20 @@
+### morphological-death-indicators/SKILL.md
+---
+name: morphological-death-indicators
+description: Classifies cell death based on specific morphological indicators (nuclear condensation, membrane blebbing, loss of refractility) rather than general contrast or darkness.
+
+## When to Apply
+- When analyzing bright-field microscopy patches where cells appear dark, high-contrast, or have irregular shapes.
+- When the agent's initial reasoning relies on 'darkness = life' or 'high contrast = metabolic activity'.
+- When nuclear features are visible but their state (condensed vs. granular) is ambiguous.
+
+## When NOT to Apply
+- When cells clearly show granular cytoplasm, active organelles, and intact, non-condensed nuclei with normal refractility.
+- When the patch shows uniform, healthy cellular architecture with no signs of structural degradation.
+
+## Instructions
+1. **Prioritize Nuclear Morphology**: Explicitly evaluate nuclear state. Condensed, shrunken, or pyknotic nuclei (dark, homogeneous, irregular) indicate death regardless of overall contrast. Granular, evenly distributed chromatin indicates life.
+2. **Evaluate Membrane Integrity**: Look for signs of membrane blebbing, fragmentation, or loss of defined boundaries. Intact, smooth boundaries suggest life; irregular or broken boundaries suggest death.
+3. **Contextualize Contrast**: High contrast or dark regions are not inherently signs of life. In bright-field microscopy, dark, condensed nuclei are a hallmark of apoptosis/necrosis. Do not conflate 'darkness' with 'activity'.
+4. **Require Structural Evidence**: For a 'alive' prediction, require evidence of granular cytoplasm, active organelles, and non-condensed nuclei. A 'dead' prediction can be supported by condensed nuclei, membrane blebbing, or loss of structural integrity, even if the patch appears dark or high-contrast.
+5. **Avoid Hallucination**: Do not claim 'intact boundaries' or 'protrusions' if only vague outlines exist. If structural integrity is unclear, default to 'dead' unless strong evidence of life is present.
```

## Iteration 1
- action: patch 'morphological-death-indicators'
- val balanced accuracy: 0.711
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -13,8 +13,9 @@
 - When the patch shows uniform, healthy cellular architecture with no signs of structural degradation.
 
 ## Instructions
-1. **Prioritize Nuclear Morphology**: Explicitly evaluate nuclear state. Condensed, shrunken, or pyknotic nuclei (dark, homogeneous, irregular) indicate death regardless of overall contrast. Granular, evenly distributed chromatin indicates life.
+1. **Prioritize Nuclear Morphology**: Explicitly evaluate nuclear state. Condensed, shrunken, or pyknotic nuclei (dark, homogeneous, irregular) are strong indicators of death, but should not be treated as definitive proof without corroborating evidence. Granular, evenly distributed chromatin indicates life.
 2. **Evaluate Membrane Integrity**: Look for signs of membrane blebbing, fragmentation, or loss of defined boundaries. Intact, smooth boundaries suggest life; irregular or broken boundaries suggest death.
 3. **Contextualize Contrast**: High contrast or dark regions are not inherently signs of life. In bright-field microscopy, dark, condensed nuclei are a hallmark of apoptosis/necrosis. Do not conflate 'darkness' with 'activity'.
 4. **Require Structural Evidence**: For a 'alive' prediction, require evidence of granular cytoplasm, active organelles, and non-condensed nuclei. A 'dead' prediction can be supported by condensed nuclei, membrane blebbing, or loss of structural integrity, even if the patch appears dark or high-contrast.
-5. **Avoid Hallucination**: Do not claim 'intact boundaries' or 'protrusions' if only vague outlines exist. If structural integrity is unclear, default to 'dead' unless strong evidence of life is present.+6. **Balance Indicators**: If multiple death indicators (condensed nuclei, blebbing) are present but cytoplasmic granularity or membrane integrity is ambiguous, lean towards 'alive' unless there is overwhelming evidence of death. Avoid over-classifying as dead when structural features are only partially degraded.
+5. **Avoid Hallucination**: Do not claim 'intact boundaries' or 'protrusions' if only vague outlines exist. If structural integrity is unclear, require positive evidence of death features before predicting 'dead'; otherwise, default to 'alive' when life indicators are present.
```

## Iteration 2
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 3
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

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
- action: patch 'morphological-death-indicators'
- val balanced accuracy: 0.741
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -13,6 +13,14 @@
 - When the patch shows uniform, healthy cellular architecture with no signs of structural degradation.
 
 ## Instructions
+1. **Prioritize Nuclear Morphology**: Explicitly evaluate nuclear state. Condensed, shrunken, or pyknotic nuclei (dark, homogeneous, irregular) are strong indicators of death. Granular, evenly distributed chromatin indicates life.
+2. **Evaluate Membrane Integrity**: Look for signs of membrane blebbing, fragmentation, or loss of defined boundaries. Intact, smooth boundaries suggest life; irregular or broken boundaries suggest death.
+3. **Contextualize Contrast**: High contrast or dark regions are not inherently signs of life. In bright-field microscopy, dark, condensed nuclei are a hallmark of apoptosis/necrosis. Do not conflate 'darkness' with 'activity'.
+4. **Require Structural Evidence**: For a 'alive' prediction, require evidence of granular cytoplasm, active organelles, and non-condensed nuclei. A 'dead' prediction can be supported by condensed nuclei, membrane blebbing, or loss of structural integrity, even if the patch appears dark or high-contrast.
+5. **Avoid Hallucination**: Do not claim 'intact boundaries' or 'protrusions' if only vague outlines exist. If structural integrity is unclear, require positive evidence of death features before predicting 'dead'; otherwise, default to 'alive' when life indicators are present.
+6. **Balance Indicators**: If multiple death indicators (condensed nuclei, blebbing) are present, lean towards 'dead' unless there is overwhelming evidence of life. Avoid over-classifying as alive when structural features are only partially degraded or ambiguous.
+7. **Granularity Warning**: Granular cytoplasm alone is NOT definitive proof of life. Distinguish between healthy granulation and chromatin dispersion in dying cells. If granularity is present but nuclear condensation or membrane blebbing is also observed, prioritize the death indicators.
+8. **Irregularity Warning**: Irregular shapes or protrusions are not always signs of active growth. In low-resolution or noisy patches, interpret irregularities cautiously and do not assume 'normal variation' without corroborating evidence of healthy structure.
 1. **Prioritize Nuclear Morphology**: Explicitly evaluate nuclear state. Condensed, shrunken, or pyknotic nuclei (dark, homogeneous, irregular) are strong indicators of death, but should not be treated as definitive proof without corroborating evidence. Granular, evenly distributed chromatin indicates life.
 2. **Evaluate Membrane Integrity**: Look for signs of membrane blebbing, fragmentation, or loss of defined boundaries. Intact, smooth boundaries suggest life; irregular or broken boundaries suggest death.
 3. **Contextualize Contrast**: High contrast or dark regions are not inherently signs of life. In bright-field microscopy, dark, condensed nuclei are a hallmark of apoptosis/necrosis. Do not conflate 'darkness' with 'activity'.

```

## Iteration 7
- action: patch 'morphological-death-indicators'
- val balanced accuracy: 0.764
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -13,6 +13,14 @@
 - When the patch shows uniform, healthy cellular architecture with no signs of structural degradation.
 
 ## Instructions
+1. **Nuclear State is Paramount**: Explicitly evaluate nuclear state. Condensed, shrunken, or pyknotic nuclei (dark, homogeneous, irregular) are **strongest indicators of death**, regardless of cytoplasmic texture or contrast. Non-condensed chromatin alone does not guarantee life if other death indicators are present.
+2. **Membrane Integrity is Critical**: Look for signs of membrane blebbing, fragmentation, or loss of defined boundaries. Intact, smooth boundaries suggest life; irregular, broken, or blebbing boundaries suggest death. **Do not interpret 'irregular shapes' or 'protrusions' as active growth** without corroborating evidence of healthy structure; treat them as potential signs of membrane instability.
+3. **Contextualize Contrast and Granularity**: High contrast or dark regions are not inherently signs of life. In bright-field microscopy, dark, condensed nuclei are a hallmark of apoptosis/necrosis. Do not conflate 'darkness' with 'activity'. **Granular cytoplasm alone is NOT definitive proof of life**. Distinguish between healthy granulation and chromatin dispersion in dying cells. If granularity is present but nuclear condensation or membrane blebbing is also observed, prioritize the death indicators.
+4. **Require Structural Evidence for 'Alive'**: For a 'alive' prediction, require **both** evidence of granular cytoplasm/active organelles **AND** non-condensed nuclei **AND** intact, smooth boundaries. A 'dead' prediction can be supported by condensed nuclei, membrane blebbing, or loss of structural integrity, even if the patch appears dark or high-contrast.
+5. **Avoid Hallucination**: Do not claim 'intact boundaries' or 'protrusions' if only vague outlines exist. If structural integrity is unclear, require positive evidence of death features before predicting 'dead'; otherwise, default to 'alive' when life indicators are present.
+6. **Balance Indicators**: If multiple death indicators (condensed nuclei, blebbing) are present but cytoplasmic granularity or membrane integrity is ambiguous, **lean towards 'dead'**. Avoid over-classifying as alive when structural features are only partially degraded or ambiguous. **Do not assume non-condensation overrides morphological instability** (e.g., irregularity, blebbing).
+7. **Granularity Warning**: Granular cytoplasm alone is NOT definitive proof of life. Distinguish between healthy granulation and chromatin dispersion in dying cells. If granularity is present but nuclear condensation or membrane blebbing is also observed, prioritize the death indicators.
+8. **Irregularity Warning**: Irregular shapes or protrusions are not always signs of active growth. In low-resolution or noisy patches, interpret irregularities cautiously and do not assume 'normal variation' without corroborating evidence of healthy structure. Treat irregularity as a potential sign of membrane instability unless clearly defined as active growth.
 1. **Prioritize Nuclear Morphology**: Explicitly evaluate nuclear state. Condensed, shrunken, or pyknotic nuclei (dark, homogeneous, irregular) are strong indicators of death. Granular, evenly distributed chromatin indicates life.
 2. **Evaluate Membrane Integrity**: Look for signs of membrane blebbing, fragmentation, or loss of defined boundaries. Intact, smooth boundaries suggest life; irregular or broken boundaries suggest death.
 3. **Contextualize Contrast**: High contrast or dark regions are not inherently signs of life. In bright-field microscopy, dark, condensed nuclei are a hallmark of apoptosis/necrosis. Do not conflate 'darkness' with 'activity'.

```
