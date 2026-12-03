# Skill Impact Tracker

## Iteration 0
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 1
- action: create 'cell_viability_reasoning'
- val balanced accuracy: 0.553
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,25 @@
+### cell_viability_reasoning/SKILL.md
+---
+name: cell_viability_reasoning
+description: Provides nuanced reasoning for classifying bright-field microscopy image patches of adherent cells as dead (0) or alive (1) based on visible morphology.
+
+## When to Apply
+- When the model predicts 'alive' (1) but the gold label is 'dead' (0), and the reasoning is based solely on the presence of an intact membrane or visible organelles without considering subtle signs of cell death.
+- When the model predicts 'dead' (0) but the gold label is 'alive' (1), and the reasoning is based on the presence of cellular debris or fragmentation without considering the possibility of early-stage apoptosis or nutrient deprivation.
+
+## When NOT to Apply
+- When the cell clearly shows signs of lysis, fragmentation, or complete disintegration, and the gold label is 'dead' (0).
+- When the cell clearly shows signs of metabolic activity, such as distinct organelles, cytoplasmic granularity, or a well-defined nucleus, and the gold label is 'alive' (1).
+
+## Instructions
+1. **Analyze the cell's overall health**: Consider the context of the cell's overall health, not just the presence of structural components. Look for subtle signs of cell death such as membrane blebbing, cytoplasmic vacuolization, or early apoptotic changes.
+2. **Evaluate the presence of organelles**: While the presence of organelles is a sign of metabolic activity, it is not sufficient to classify a cell as 'alive'. Consider the context of the organelles' distribution and activity.
+3. **Consider the cell's boundaries**: Look for signs of membrane integrity, such as a continuous and smooth boundary. However, consider the possibility of early-stage apoptosis or nutrient deprivation, which might not immediately affect the cell's boundaries.
+4. **Provide nuanced reasoning**: When classifying a cell as 'alive', provide reasoning that considers the context of the cell's overall health and not just the presence of structural components. When classifying a cell as 'dead', provide reasoning that considers the possibility of early-stage apoptosis or nutrient deprivation.
+5. **Consider the gold label**: If the model predicts 'alive' but the gold label is 'dead', consider the possibility of early-stage apoptosis or nutrient deprivation. If the model predicts 'dead' but the gold label is 'alive', consider the possibility of early-stage apoptosis or nutrient deprivation.
+
+## Examples
+- **Example 1**: A cell with an intact membrane and visible organelles but with signs of membrane blebbing or cytoplasmic vacuolization should be classified as 'dead' (0) due to the presence of early-stage apoptosis.
+- **Example 2**: A cell with cellular debris and fragmentation but with signs of metabolic activity should be classified as 'alive' (1) due to the presence of early-stage apoptosis or nutrient deprivation.
+- **Example 3**: A cell with a well-defined nucleus and cytoplasmic granularity but with signs of membrane blebbing or cytoplasmic vacuolization should be classified as 'dead' (0) due to the presence of early-stage apoptosis.
+- **Example 4**: A cell with a continuous and smooth boundary but with signs of cytoplasmic vacuolization or early apoptotic changes should be classified as 'dead' (0) due to the presence of early-stage apoptosis.
```

## Iteration 2
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 3
- action: create 'cell_viability_nuclear_priority'
- val balanced accuracy: 0.598
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,25 @@
+### cell_viability_nuclear_priority/SKILL.md
+---
+name: cell_viability_nuclear_priority
+description: Prioritizes nuclear and cytoplasmic viability indicators over membrane integrity when classifying cell death.
+
+## When to Apply
+- When the model predicts 'alive' (1) but the observation includes 'dark, condensed nuclear morphology' (pyknosis), 'shrunken cell outline', or 'loss of cytoplasmic detail'.
+- When the model predicts 'alive' (1) based solely on 'intact cell membrane' or 'visible organelles' while ignoring signs of nuclear condensation or cytoplasmic collapse.
+
+## When NOT to Apply
+- When the cell clearly shows signs of lysis, fragmentation, or complete disintegration, and the gold label is 'dead' (0).
+- When the cell clearly shows signs of metabolic activity, such as distinct organelles, cytoplasmic granularity, or a well-defined nucleus, and the gold label is 'alive' (1).
+
+## Instructions
+1. **Analyze nuclear morphology first**: Check for 'dark, condensed nuclear morphology' (pyknosis), 'shrunken nucleus', or 'nuclear fragmentation'. If present, predict 'dead' (0) immediately.
+2. **Evaluate cytoplasmic state**: Check for 'loss of cytoplasmic detail', 'cytoplasmic collapse', or 'shrunken cell outline'. If present, predict 'dead' (0) regardless of membrane status.
+3. **Consider membrane integrity second**: Only if the nucleus and cytoplasm show no definitive signs of death, then evaluate membrane integrity. An intact membrane alone is insufficient to classify a cell as 'alive' if there are definitive signs of death in the nucleus or cytoplasm.
+4. **Provide nuanced reasoning**: When classifying a cell as 'alive', provide reasoning that considers the context of the cell's overall health and not just the presence of structural components. When classifying a cell as 'dead', provide reasoning that considers the possibility of early-stage apoptosis or nutrient deprivation.
+5. **Consider the gold label**: If the model predicts 'alive' but the gold label is 'dead', consider the possibility of early-stage apoptosis or nutrient deprivation. If the model predicts 'dead' but the gold label is 'alive', consider the possibility of early-stage apoptosis or nutrient deprivation.
+
+## Examples
+- **Example 1**: A cell with an intact membrane and visible organelles but with signs of membrane blebbing or cytoplasmic vacuolization should be classified as 'dead' (0) due to the presence of early-stage apoptosis.
+- **Example 2**: A cell with cellular debris and fragmentation but with signs of metabolic activity should be classified as 'alive' (1) due to the presence of early-stage apoptosis or nutrient deprivation.
+- **Example 3**: A cell with a well-defined nucleus and cytoplasmic granularity but with signs of membrane blebbing or cytoplasmic vacuolization should be classified as 'dead' (0) due to the presence of early-stage apoptosis.
+- **Example 4**: A cell with a continuous and smooth boundary but with signs of cytoplasmic vacuolization or early apoptotic changes should be classified as 'dead' (0) due to the presence of early-stage apoptosis.
```

## Iteration 4
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 5
- action: patch 'cell_viability_nuclear_priority'
- val balanced accuracy: 0.624
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -11,7 +11,12 @@
 - When the cell clearly shows signs of lysis, fragmentation, or complete disintegration, and the gold label is 'dead' (0).
 - When the cell clearly shows signs of metabolic activity, such as distinct organelles, cytoplasmic granularity, or a well-defined nucleus, and the gold label is 'alive' (1).
 
-## Instructions
+1. **Analyze for definitive death signs**: Check for 'dark, condensed nuclear morphology' (pyknosis), 'shrunken nucleus', or 'nuclear fragmentation'. If present AND accompanied by 'loss of cytoplasmic detail' or 'shrunken cell outline', predict 'dead' (0).
+2. **Look for subtle death indicators**: Even if the nucleus appears well-defined, check for subtle signs of death such as 'membrane blebbing', 'cytoplasmic vacuolization', 'loss of cytoplasmic granularity', or 'irregular cell boundaries'. If ANY of these are present, predict 'dead' (0).
+3. **Evaluate cytoplasmic state**: Check for 'loss of cytoplasmic detail', 'cytoplasmic collapse', or 'shrunken cell outline'. If present, predict 'dead' (0) regardless of membrane status.
+4. **Consider membrane integrity second**: Only if the nucleus and cytoplasm show no definitive signs of death, then evaluate membrane integrity. An intact membrane alone is insufficient to classify a cell as 'alive' if there are ANY signs of death in the nucleus or cytoplasm.
+5. **Provide nuanced reasoning**: When classifying a cell as 'alive', provide reasoning that considers the context of the cell's overall health and not just the presence of structural components. When classifying a cell as 'dead', provide reasoning that considers the possibility of early-stage apoptosis or nutrient deprivation.
+6. **Consider the gold label**: If the model predicts 'alive' but the gold label is 'dead', consider the possibility of early-stage apoptosis or nutrient deprivation. If the model predicts 'dead' but the gold label is 'alive', consider the possibility that the death signs are not yet definitive or the cell is in a transitional state.
 1. **Analyze nuclear morphology first**: Check for 'dark, condensed nuclear morphology' (pyknosis), 'shrunken nucleus', or 'nuclear fragmentation'. If present, predict 'dead' (0) immediately.
 2. **Evaluate cytoplasmic state**: Check for 'loss of cytoplasmic detail', 'cytoplasmic collapse', or 'shrunken cell outline'. If present, predict 'dead' (0) regardless of membrane status.
 3. **Consider membrane integrity second**: Only if the nucleus and cytoplasm show no definitive signs of death, then evaluate membrane integrity. An intact membrane alone is insufficient to classify a cell as 'alive' if there are definitive signs of death in the nucleus or cytoplasm.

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
