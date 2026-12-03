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
- decision: **ACCEPTED**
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
- action: patch 'cell_viability_reasoning'
- val balanced accuracy: 0.553
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -22,4 +22,7 @@
 - **Example 1**: A cell with an intact membrane and visible organelles but with signs of membrane blebbing or cytoplasmic vacuolization should be classified as 'dead' (0) due to the presence of early-stage apoptosis.
 - **Example 2**: A cell with cellular debris and fragmentation but with signs of metabolic activity should be classified as 'alive' (1) due to the presence of early-stage apoptosis or nutrient deprivation.
 - **Example 3**: A cell with a well-defined nucleus and cytoplasmic granularity but with signs of membrane blebbing or cytoplasmic vacuolization should be classified as 'dead' (0) due to the presence of early-stage apoptosis.
-- **Example 4**: A cell with a continuous and smooth boundary but with signs of cytoplasmic vacuolization or early apoptotic changes should be classified as 'dead' (0) due to the presence of early-stage apoptosis.+- **Example 4**: A cell with a continuous and smooth boundary but with signs of cytoplasmic vacuolization or early apoptotic changes should be classified as 'dead' (0) due to the presence of early-stage apoptosis.
+6. **Check for subtle signs of cell death**: Look for membrane blebbing, cytoplasmic vacuolization, irregular organelle distribution, or early apoptotic changes. If these are present, classify as 'dead' (0) even if the cell appears structurally intact.
+7. **Check for subtle signs of early-stage apoptosis**: Look for cells with signs of metabolic activity but also signs of early-stage apoptosis or nutrient deprivation. If these are present, classify as 'alive' (1) even if the cell shows some signs of cell death.
+8. **Re-evaluate based on gold label**: If the model predicts 'alive' but the gold label is 'dead', re-evaluate for subtle signs of cell death. If the model predicts 'dead' but the gold label is 'alive', re-evaluate for subtle signs of early-stage apoptosis or nutrient deprivation.

```

## Iteration 4
- action: patch 'cell_viability_reasoning'
- val balanced accuracy: 0.553
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -22,4 +22,7 @@
 - **Example 1**: A cell with an intact membrane and visible organelles but with signs of membrane blebbing or cytoplasmic vacuolization should be classified as 'dead' (0) due to the presence of early-stage apoptosis.
 - **Example 2**: A cell with cellular debris and fragmentation but with signs of metabolic activity should be classified as 'alive' (1) due to the presence of early-stage apoptosis or nutrient deprivation.
 - **Example 3**: A cell with a well-defined nucleus and cytoplasmic granularity but with signs of membrane blebbing or cytoplasmic vacuolization should be classified as 'dead' (0) due to the presence of early-stage apoptosis.
-- **Example 4**: A cell with a continuous and smooth boundary but with signs of cytoplasmic vacuolization or early apoptotic changes should be classified as 'dead' (0) due to the presence of early-stage apoptosis.+- **Example 4**: A cell with a continuous and smooth boundary but with signs of cytoplasmic vacuolization or early apoptotic changes should be classified as 'dead' (0) due to the presence of early-stage apoptosis.
+6. **Check for subtle signs of cell death**: Look for membrane blebbing, cytoplasmic vacuolization, irregular organelle distribution, or early apoptotic changes. If these are present, classify as 'dead' (0) even if the cell appears structurally intact.
+7. **Check for subtle signs of early-stage apoptosis**: Look for cells with signs of metabolic activity but also signs of early-stage apoptosis or nutrient deprivation. If these are present, classify as 'alive' (1) even if the cell shows some signs of cell death.
+8. **Re-evaluate based on gold label**: If the model predicts 'alive' but the gold label is 'dead', re-evaluate for subtle signs of cell death. If the model predicts 'dead' but the gold label is 'alive', re-evaluate for subtle signs of early-stage apoptosis or nutrient deprivation.

```

## Iteration 5
- action: patch 'cell_viability_reasoning'
- val balanced accuracy: 0.553
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -3,7 +3,9 @@
 name: cell_viability_reasoning
 description: Provides nuanced reasoning for classifying bright-field microscopy image patches of adherent cells as dead (0) or alive (1) based on visible morphology.
 
-## When to Apply
+- When the model predicts 'alive' (1) but the gold label is 'dead' (0), and the reasoning is based solely on the presence of an intact membrane or visible organelles without considering subtle signs of cell death.
+- When the model predicts 'dead' (0) but the gold label is 'alive' (1), and the reasoning is based on the presence of cellular debris or fragmentation without considering the possibility of early-stage apoptosis or nutrient deprivation.
+- **CRITICAL**: When the model predicts 'alive' (1) but the gold label is 'dead' (0), and the reasoning relies on 'distinct, dark nucleus' or 'bright nucleus' without explicitly flagging 'pyknosis' (condensed, shrunken nucleus) as a definitive sign of death.
 - When the model predicts 'alive' (1) but the gold label is 'dead' (0), and the reasoning is based solely on the presence of an intact membrane or visible organelles without considering subtle signs of cell death.
 - When the model predicts 'dead' (0) but the gold label is 'alive' (1), and the reasoning is based on the presence of cellular debris or fragmentation without considering the possibility of early-stage apoptosis or nutrient deprivation.
 
@@ -22,4 +24,8 @@
 - **Example 1**: A cell with an intact membrane and visible organelles but with signs of membrane blebbing or cytoplasmic vacuolization should be classified as 'dead' (0) due to the presence of early-stage apoptosis.
 - **Example 2**: A cell with cellular debris and fragmentation but with signs of metabolic activity should be classified as 'alive' (1) due to the presence of early-stage apoptosis or nutrient deprivation.
 - **Example 3**: A cell with a well-defined nucleus and cytoplasmic granularity but with signs of membrane blebbing or cytoplasmic vacuolization should be classified as 'dead' (0) due to the presence of early-stage apoptosis.
-- **Example 4**: A cell with a continuous and smooth boundary but with signs of cytoplasmic vacuolization or early apoptotic changes should be classified as 'dead' (0) due to the presence of early-stage apoptosis.+- **Example 4**: A cell with a continuous and smooth boundary but with signs of cytoplasmic vacuolization or early apoptotic changes should be classified as 'dead' (0) due to the presence of early-stage apoptosis.
+6. **Evaluate the nucleus carefully**: A 'distinct, dark nucleus' or 'bright nucleus' is not always a sign of viability. It could be 'pyknosis' (condensed, shrunken nucleus), which is a definitive sign of death. If the nucleus appears dark, condensed, or shrunken, classify the cell as 'dead' (0) regardless of membrane integrity.
+7. **Synthesize multiple weak signs**: Do not rely on a single feature (e.g., 'intact membrane' or 'visible organelles'). Combine multiple weak signs of death (e.g., 'shrunken' + 'dark nucleus' + 'loss of cytoplasm') into a single 'dead' prediction. If multiple weak signs of death are present, classify the cell as 'dead' (0) even if the membrane appears intact.
+- **Example 5**: A cell with an intact membrane and a 'distinct, dark nucleus' should be classified as 'dead' (0) if the nucleus appears condensed or shrunken (pyknosis), as this is a definitive sign of death, not viability.
+- **Example 6**: A cell with an intact membrane but 'shrunken cytoplasm' and 'dark, condensed nucleus' should be classified as 'dead' (0) due to the combination of multiple weak signs of death, even if the membrane appears intact.

```

## Iteration 6
- action: patch 'cell_viability_reasoning'
- val balanced accuracy: 0.553
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -3,7 +3,9 @@
 name: cell_viability_reasoning
 description: Provides nuanced reasoning for classifying bright-field microscopy image patches of adherent cells as dead (0) or alive (1) based on visible morphology.
 
-## When to Apply
+- When the model predicts 'alive' (1) but the gold label is 'dead' (0), and the reasoning is based solely on the presence of an intact membrane or visible organelles without considering subtle signs of cell death.
+- When the model predicts 'dead' (0) but the gold label is 'alive' (1), and the reasoning is based on the presence of cellular debris or fragmentation without considering the possibility of early-stage apoptosis or nutrient deprivation.
+- **CRITICAL**: When the model predicts 'alive' (1) but the gold label is 'dead' (0), and the reasoning relies on 'distinct, dark nucleus' or 'bright nucleus' without explicitly flagging 'pyknosis' (condensed, shrunken nucleus) as a definitive sign of death.
 - When the model predicts 'alive' (1) but the gold label is 'dead' (0), and the reasoning is based solely on the presence of an intact membrane or visible organelles without considering subtle signs of cell death.
 - When the model predicts 'dead' (0) but the gold label is 'alive' (1), and the reasoning is based on the presence of cellular debris or fragmentation without considering the possibility of early-stage apoptosis or nutrient deprivation.
 
@@ -22,4 +24,8 @@
 - **Example 1**: A cell with an intact membrane and visible organelles but with signs of membrane blebbing or cytoplasmic vacuolization should be classified as 'dead' (0) due to the presence of early-stage apoptosis.
 - **Example 2**: A cell with cellular debris and fragmentation but with signs of metabolic activity should be classified as 'alive' (1) due to the presence of early-stage apoptosis or nutrient deprivation.
 - **Example 3**: A cell with a well-defined nucleus and cytoplasmic granularity but with signs of membrane blebbing or cytoplasmic vacuolization should be classified as 'dead' (0) due to the presence of early-stage apoptosis.
-- **Example 4**: A cell with a continuous and smooth boundary but with signs of cytoplasmic vacuolization or early apoptotic changes should be classified as 'dead' (0) due to the presence of early-stage apoptosis.+- **Example 4**: A cell with a continuous and smooth boundary but with signs of cytoplasmic vacuolization or early apoptotic changes should be classified as 'dead' (0) due to the presence of early-stage apoptosis.
+6. **Evaluate the nucleus carefully**: A 'distinct, dark nucleus' or 'bright nucleus' is not always a sign of viability. It could be 'pyknosis' (condensed, shrunken nucleus), which is a definitive sign of death. If the nucleus appears dark, condensed, or shrunken, classify the cell as 'dead' (0) regardless of membrane integrity.
+7. **Synthesize multiple weak signs**: Do not rely on a single feature (e.g., 'intact membrane' or 'visible organelles'). Combine multiple weak signs of death (e.g., 'shrunken' + 'dark nucleus' + 'loss of cytoplasm') into a single 'dead' prediction. If multiple weak signs of death are present, classify the cell as 'dead' (0) even if the membrane appears intact.
+- **Example 5**: A cell with an intact membrane and a 'distinct, dark nucleus' should be classified as 'dead' (0) if the nucleus appears condensed or shrunken (pyknosis), as this is a definitive sign of death, not viability.
+- **Example 6**: A cell with an intact membrane but 'shrunken cytoplasm' and 'dark, condensed nucleus' should be classified as 'dead' (0) due to the combination of multiple weak signs of death, even if the membrane appears intact.

```

## Iteration 7
- action: patch 'cell_viability_reasoning'
- val balanced accuracy: 0.579
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -22,4 +22,7 @@
 - **Example 1**: A cell with an intact membrane and visible organelles but with signs of membrane blebbing or cytoplasmic vacuolization should be classified as 'dead' (0) due to the presence of early-stage apoptosis.
 - **Example 2**: A cell with cellular debris and fragmentation but with signs of metabolic activity should be classified as 'alive' (1) due to the presence of early-stage apoptosis or nutrient deprivation.
 - **Example 3**: A cell with a well-defined nucleus and cytoplasmic granularity but with signs of membrane blebbing or cytoplasmic vacuolization should be classified as 'dead' (0) due to the presence of early-stage apoptosis.
-- **Example 4**: A cell with a continuous and smooth boundary but with signs of cytoplasmic vacuolization or early apoptotic changes should be classified as 'dead' (0) due to the presence of early-stage apoptosis.+- **Example 4**: A cell with a continuous and smooth boundary but with signs of cytoplasmic vacuolization or early apoptotic changes should be classified as 'dead' (0) due to the presence of early-stage apoptosis.
+- **CRITICAL**: When the model predicts 'alive' (1) but the gold label is 'dead' (0), and the reasoning relies on 'distinct, dark nucleus' or 'dark, clustered organelles' without explicitly flagging 'pyknosis' (condensed, shrunken nucleus) as a definitive sign of death.
+6. **Evaluate the nucleus carefully**: A 'distinct, dark nucleus' or 'dark, clustered organelles' is not always a sign of viability. It could be 'pyknosis' (condensed, shrunken nucleus), which is a definitive sign of death. If the nucleus appears dark, condensed, or shrunken, classify the cell as 'dead' (0) regardless of membrane integrity or other signs of metabolic activity.
+- **Example 5**: A cell with an intact membrane and a 'distinct, dark nucleus' should be classified as 'dead' (0) if the nucleus appears condensed or shrunken (pyknosis), as this is a definitive sign of death, not viability.

```
