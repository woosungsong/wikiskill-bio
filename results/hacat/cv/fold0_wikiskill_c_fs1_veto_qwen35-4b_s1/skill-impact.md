# Skill Impact Tracker

## Iteration 0
- action: create 'viability_negative_constraint'
- val balanced accuracy: 0.513
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,26 @@
+### viability_negative_constraint/SKILL.md
+---
+name: viability_negative_constraint
+description: Enforces a negative constraint to prevent false positives on dead cells by requiring organized internal structure.
+
+## When to Apply
+- When the agent predicts `1` (alive) but the visual evidence consists primarily of:
+  - Bright spots or high-contrast regions without clear organelles.
+  - Irregular shapes or fragmented structures.
+  - A single bright region without defined cytoplasmic texture or a distinct, organized nucleus.
+- When the agent observes 'bright, irregularly shaped internal structure' or 'high contrast' but cannot confirm metabolic activity through organized morphology.
+
+## When NOT to Apply
+- When the agent observes multiple distinct, dark, well-defined organelles (e.g., nucleus, mitochondria) with clear cytoplasmic texture.
+- When the cell exhibits intact, continuous membrane boundaries *and* clear internal compartmentalization.
+- When the visual evidence explicitly confirms active cellular metabolism through structured morphology.
+
+## Instructions
+1. **Prioritize Structure Over Brightness**: Do not classify a cell as alive based solely on brightness, contrast, or irregular shapes. Brightness alone is insufficient evidence of viability.
+2. **Require Organized Internal Structure**: For a cell to be classified as `1` (alive), it must exhibit:
+   - A distinct, well-defined nucleus or organelle with clear boundaries.
+   - Visible cytoplasmic texture that is granular or structured, not just a uniform bright region.
+   - Evidence of metabolic activity through organized intracellular components.
+3. **Default to Dead if Structure is Missing**: If the primary visual features are bright spots, irregular shapes, or high contrast *without* corroborating organized internal structure, default to `0` (dead).
+4. **Corroboration Rule**: If only one feature (e.g., a bright spot) suggests viability, require at least one additional structural indicator (e.g., defined nucleus, cytoplasmic texture) to confirm `1`. Otherwise, classify as `0`.
+5. **Explicit Negative Check**: Before finalizing a `1` prediction, explicitly check: 'Does this cell have organized internal structure? If no, is the brightness an artifact or debris? If yes, classify as dead.'
```

## Iteration 1
- action: create 'viability_negative_constraint'
- val balanced accuracy: 0.513
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,26 @@
+### viability_negative_constraint/SKILL.md
+---
+name: viability_negative_constraint
+description: Enforces a negative constraint to prevent false positives on dead cells by requiring organized internal structure.
+
+## When to Apply
+- When the agent predicts `1` (alive) but the visual evidence consists primarily of:
+  - Bright spots or high-contrast regions without clear organelles.
+  - Irregular shapes or fragmented structures.
+  - A single bright region without defined cytoplasmic texture or a distinct, organized nucleus.
+- When the agent observes 'bright, irregularly shaped internal structure' or 'high contrast' but cannot confirm metabolic activity through organized morphology.
+
+## When NOT to Apply
+- When the agent observes multiple distinct, dark, well-defined organelles (e.g., nucleus, mitochondria) with clear cytoplasmic texture.
+- When the cell exhibits intact, continuous membrane boundaries *and* clear internal compartmentalization.
+- When the visual evidence explicitly confirms active cellular metabolism through structured morphology.
+
+## Instructions
+1. **Prioritize Structure Over Brightness**: Do not classify a cell as alive based solely on brightness, contrast, or irregular shapes. Brightness alone is insufficient evidence of viability.
+2. **Require Organized Internal Structure**: For a cell to be classified as `1` (alive), it must exhibit:
+   - A distinct, well-defined nucleus or organelle with clear boundaries.
+   - Visible cytoplasmic texture that is granular or structured, not just a uniform bright region.
+   - Evidence of metabolic activity through organized intracellular components.
+3. **Default to Dead if Structure is Missing**: If the primary visual features are bright spots, irregular shapes, or high contrast *without* corroborating organized internal structure, default to `0` (dead).
+4. **Corroboration Rule**: If only one feature (e.g., a bright spot) suggests viability, require at least one additional structural indicator (e.g., defined nucleus, cytoplasmic texture) to confirm `1`. Otherwise, classify as `0`.
+5. **Explicit Negative Check**: Before finalizing a `1` prediction, explicitly check: 'Does this cell have organized internal structure? If no, is the brightness an artifact or debris? If yes, classify as dead.'
```

## Iteration 2
- action: create 'morphological_viability_check'
- val balanced accuracy: 0.549
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,30 @@
+### morphological_viability_check/SKILL.md
+---
+name: morphological_viability_check
+description: Enforces a balanced assessment of cell viability by requiring organized internal structure while acknowledging that darkness alone does not indicate death.
+
+## When to Apply
+- When the agent predicts `1` (alive) but the visual evidence consists primarily of:
+  - Bright spots or high-contrast regions without clear organelles.
+  - Irregular shapes or fragmented structures.
+  - A single bright region without defined cytoplasmic texture or a distinct, organized nucleus.
+- When the agent predicts `0` (dead) but the visual evidence consists primarily of:
+  - Dark or low-contrast regions with no clear indication of cell death.
+  - Homogeneous backgrounds that lack high contrast but do not show signs of necrosis or debris.
+
+## When NOT to Apply
+- When the agent observes multiple distinct, dark, well-defined organelles (e.g., nucleus, mitochondria) with clear cytoplasmic texture.
+- When the cell exhibits intact, continuous membrane boundaries *and* clear internal compartmentalization.
+- When the visual evidence explicitly confirms active cellular metabolism through structured morphology.
+
+## Instructions
+1. **Prioritize Structure Over Brightness**: Do not classify a cell as alive based solely on brightness, contrast, or irregular shapes. Brightness alone is insufficient evidence of viability.
+2. **Require Organized Internal Structure**: For a cell to be classified as `1` (alive), it must exhibit:
+   - A distinct, well-defined nucleus or organelle with clear boundaries.
+   - Visible cytoplasmic texture that is granular or structured, not just a uniform bright region.
+   - Evidence of metabolic activity through organized intracellular components.
+3. **Default to Dead if Structure is Missing**: If the primary visual features are bright spots, irregular shapes, or high contrast *without* corroborating organized internal structure, default to `0` (dead).
+4. **Acknowledge Darkness**: Do not classify a cell as dead based solely on darkness or low contrast. If the visual evidence lacks high contrast but does not show signs of necrosis or debris, consider the possibility of a viable cell.
+5. **Corroboration Rule**: If only one feature (e.g., a bright spot) suggests viability, require at least one additional structural indicator (e.g., defined nucleus, cytoplasmic texture) to confirm `1`. Otherwise, classify as `0`.
+6. **Explicit Negative Check**: Before finalizing a `1` prediction, explicitly check: 'Does this cell have organized internal structure? If no, is the brightness an artifact or debris? If yes, classify as dead.'
+7. **Explicit Positive Check**: Before finalizing a `0` prediction, explicitly check: 'Is the darkness due to low contrast or actual cell death? If the latter, classify as dead. If the former, consider the possibility of a viable cell.'
```

## Iteration 3
- action: create 'viability_negative_constraint'
- val balanced accuracy: 0.615
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,28 @@
+### viability_negative_constraint/SKILL.md
+---
+name: viability_negative_constraint
+description: Enforces a negative constraint to prevent false positives on dead cells by requiring organized internal structure.
+
+## When to Apply
+- When the agent predicts `1` (alive) but the visual evidence consists primarily of:
+  - Bright spots or high-contrast regions without clear organelles.
+  - Irregular shapes or fragmented structures.
+  - A single bright region without defined cytoplasmic texture or a distinct, organized nucleus.
+- When the agent observes 'bright, irregularly shaped internal structure' or 'high contrast' but cannot confirm metabolic activity through organized morphology.
+- When the agent observes 'dark clusters' or 'aggregates' without specific organelle detail (like a bright nucleus or granular cytoplasm).
+
+## When NOT to Apply
+- When the agent observes multiple distinct, dark, well-defined organelles (e.g., nucleus, mitochondria) with clear cytoplasmic texture.
+- When the cell exhibits intact, continuous membrane boundaries *and* clear internal compartmentalization.
+- When the visual evidence explicitly confirms active cellular metabolism through structured morphology.
+
+## Instructions
+1. **Prioritize Structure Over Brightness**: Do not classify a cell as alive based solely on brightness, contrast, or irregular shapes. Brightness alone is insufficient evidence of viability.
+2. **Require Organized Internal Structure**: For a cell to be classified as `1` (alive), it must exhibit:
+   - A distinct, well-defined nucleus or organelle with clear boundaries.
+   - Visible cytoplasmic texture that is granular or structured, not just a uniform bright region.
+   - Evidence of metabolic activity through organized intracellular components.
+3. **Default to Dead if Structure is Missing**: If the primary visual features are bright spots, irregular shapes, high contrast, or dark clusters *without* corroborating organized internal structure, default to `0` (dead).
+4. **Corroboration Rule**: If only one feature (e.g., a bright spot, irregular shape, or dark cluster) suggests viability, require at least one additional structural indicator (e.g., defined nucleus, granular cytoplasm) to confirm `1`. Otherwise, classify as `0`.
+5. **Explicit Negative Check**: Before finalizing a `1` prediction, explicitly check: 'Does this cell have organized internal structure? If no, is the brightness an artifact or debris? If yes, classify as dead.'
+6. **Boundary Alone is Insufficient**: The presence of a cell boundary, refractile spots, or internal texture alone is insufficient evidence of viability; internal structural complexity and organization are required.
```

## Iteration 4
- action: patch 'viability_negative_constraint'
- val balanced accuracy: 0.581
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -16,7 +16,14 @@
 - When the cell exhibits intact, continuous membrane boundaries *and* clear internal compartmentalization.
 - When the visual evidence explicitly confirms active cellular metabolism through structured morphology.
 
-## Instructions
+1. **Prioritize Structure Over Brightness**: Do not classify a cell as alive based solely on brightness, contrast, or irregular shapes. Brightness alone is insufficient evidence of viability.
+2. **Require Organized Internal Structure**: For a cell to be classified as `1` (alive), it must exhibit:
+   - A distinct, well-defined nucleus OR clear evidence of granular cytoplasmic texture OR organized intracellular components.
+   - Evidence of metabolic activity through structured morphology.
+3. **Default to Dead if Structure is Missing**: If the primary visual features are bright spots, irregular shapes, high contrast, or dark clusters *without* corroborating organized internal structure (nucleus, granular cytoplasm, or organized components), default to `0` (dead).
+4. **Corroboration Rule**: If only one feature (e.g., a bright spot, irregular shape, or dark cluster) suggests viability, require at least one additional structural indicator (e.g., defined nucleus, granular cytoplasm) to confirm `1`. Otherwise, classify as `0`.
+5. **Explicit Negative Check**: Before finalizing a `1` prediction, explicitly check: 'Does this cell have organized internal structure? If no, is the brightness an artifact or debris? If yes, classify as dead.'
+6. **Fragmentation and Darkness are Not Death**: The presence of fragmentation, irregularity, darkness, or lack of a distinct nucleus alone is insufficient evidence of death if the cell retains some signs of viability (e.g., intact boundaries, even if internal structure is not clearly defined). Do not default to `0` solely based on the absence of a nucleus or granular cytoplasm if other features suggest viability.
 1. **Prioritize Structure Over Brightness**: Do not classify a cell as alive based solely on brightness, contrast, or irregular shapes. Brightness alone is insufficient evidence of viability.
 2. **Require Organized Internal Structure**: For a cell to be classified as `1` (alive), it must exhibit:
    - A distinct, well-defined nucleus or organelle with clear boundaries.

```

## Iteration 5
- action: patch 'viability_negative_constraint'
- val balanced accuracy: 0.581
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -16,7 +16,14 @@
 - When the cell exhibits intact, continuous membrane boundaries *and* clear internal compartmentalization.
 - When the visual evidence explicitly confirms active cellular metabolism through structured morphology.
 
-## Instructions
+1. **Prioritize Structure Over Brightness**: Do not classify a cell as alive based solely on brightness, contrast, or irregular shapes. Brightness alone is insufficient evidence of viability.
+2. **Require Organized Internal Structure**: For a cell to be classified as `1` (alive), it must exhibit:
+   - A distinct, well-defined nucleus OR clear evidence of granular cytoplasmic texture OR organized intracellular components.
+   - Evidence of metabolic activity through structured morphology.
+3. **Default to Dead if Structure is Missing**: If the primary visual features are bright spots, irregular shapes, high contrast, or dark clusters *without* corroborating organized internal structure (nucleus, granular cytoplasm, or organized components), default to `0` (dead).
+4. **Corroboration Rule**: If only one feature (e.g., a bright spot, irregular shape, or dark cluster) suggests viability, require at least one additional structural indicator (e.g., defined nucleus, granular cytoplasm) to confirm `1`. Otherwise, classify as `0`.
+5. **Explicit Negative Check**: Before finalizing a `1` prediction, explicitly check: 'Does this cell have organized internal structure? If no, is the brightness an artifact or debris? If yes, classify as dead.'
+6. **Fragmentation and Darkness are Not Death**: The presence of fragmentation, irregularity, darkness, or lack of a distinct nucleus alone is insufficient evidence of death if the cell retains some signs of viability (e.g., intact boundaries, even if internal structure is not clearly defined). Do not default to `0` solely based on the absence of a nucleus or granular cytoplasm if other features suggest viability.
 1. **Prioritize Structure Over Brightness**: Do not classify a cell as alive based solely on brightness, contrast, or irregular shapes. Brightness alone is insufficient evidence of viability.
 2. **Require Organized Internal Structure**: For a cell to be classified as `1` (alive), it must exhibit:
    - A distinct, well-defined nucleus or organelle with clear boundaries.

```

## Iteration 6
- action: patch 'viability_negative_constraint'
- val balanced accuracy: 0.581
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -16,7 +16,14 @@
 - When the cell exhibits intact, continuous membrane boundaries *and* clear internal compartmentalization.
 - When the visual evidence explicitly confirms active cellular metabolism through structured morphology.
 
-## Instructions
+1. **Prioritize Structure Over Brightness**: Do not classify a cell as alive based solely on brightness, contrast, or irregular shapes. Brightness alone is insufficient evidence of viability.
+2. **Require Organized Internal Structure**: For a cell to be classified as `1` (alive), it must exhibit:
+   - A distinct, well-defined nucleus OR clear evidence of granular cytoplasmic texture OR organized intracellular components.
+   - Evidence of metabolic activity through structured morphology.
+3. **Default to Dead if Structure is Missing**: If the primary visual features are bright spots, irregular shapes, high contrast, or dark clusters *without* corroborating organized internal structure (nucleus, granular cytoplasm, or organized components), default to `0` (dead).
+4. **Corroboration Rule**: If only one feature (e.g., a bright spot, irregular shape, or dark cluster) suggests viability, require at least one additional structural indicator (e.g., defined nucleus, granular cytoplasm) to confirm `1`. Otherwise, classify as `0`.
+5. **Explicit Negative Check**: Before finalizing a `1` prediction, explicitly check: 'Does this cell have organized internal structure? If no, is the brightness an artifact or debris? If yes, classify as dead.'
+6. **Fragmentation and Darkness are Not Death**: The presence of fragmentation, irregularity, darkness, or lack of a distinct nucleus alone is insufficient evidence of death if the cell retains some signs of viability (e.g., intact boundaries, even if internal structure is not clearly defined). Do not default to `0` solely based on the absence of a nucleus or granular cytoplasm if other features suggest viability.
 1. **Prioritize Structure Over Brightness**: Do not classify a cell as alive based solely on brightness, contrast, or irregular shapes. Brightness alone is insufficient evidence of viability.
 2. **Require Organized Internal Structure**: For a cell to be classified as `1` (alive), it must exhibit:
    - A distinct, well-defined nucleus or organelle with clear boundaries.

```

## Iteration 7
- action: patch 'viability_negative_constraint'
- val balanced accuracy: 0.607
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -4,6 +4,13 @@
 description: Enforces a negative constraint to prevent false positives on dead cells by requiring organized internal structure.
 
 ## When to Apply
+- When the agent predicts `1` (alive) but the visual evidence consists primarily of:
+  - Bright spots or high-contrast regions **without clear metabolic activity indicators** (e.g., no granular cytoplasm, no distinct nucleus, no organized organelles).
+  - Irregular shapes or fragmented structures **that could be artifacts or debris**.
+  - A single bright region **without corroborating structural complexity**.
+- When the agent observes 'bright, irregularly shaped internal structure' or 'high contrast' but **cannot confirm metabolic activity** through organized morphology.
+- When the agent observes 'dark clusters' or 'aggregates' **without specific organelle detail** (like a bright nucleus or granular cytoplasm).
+- **Crucially**: When the agent observes features that **look** like organelles (e.g., dark spots, clusters) but the overall morphology suggests **lack of metabolic activity** (e.g., uniform texture, no cytoplasmic flow, static appearance).
 - When the agent predicts `1` (alive) but the visual evidence consists primarily of:
   - Bright spots or high-contrast regions without clear organelles.
   - Irregular shapes or fragmented structures.

```
