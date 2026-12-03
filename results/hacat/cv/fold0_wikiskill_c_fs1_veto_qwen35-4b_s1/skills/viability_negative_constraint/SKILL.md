---
name: viability_negative_constraint
description: Enforces a negative constraint to prevent false positives on dead cells by requiring organized internal structure.

## When to Apply
- When the agent predicts `1` (alive) but the visual evidence consists primarily of:
  - Bright spots or high-contrast regions without clear organelles.
  - Irregular shapes or fragmented structures.
  - A single bright region without defined cytoplasmic texture or a distinct, organized nucleus.
- When the agent observes 'bright, irregularly shaped internal structure' or 'high contrast' but cannot confirm metabolic activity through organized morphology.
- When the agent observes 'dark clusters' or 'aggregates' without specific organelle detail (like a bright nucleus or granular cytoplasm).

## When NOT to Apply
- When the agent observes multiple distinct, dark, well-defined organelles (e.g., nucleus, mitochondria) with clear cytoplasmic texture.
- When the cell exhibits intact, continuous membrane boundaries *and* clear internal compartmentalization.
- When the visual evidence explicitly confirms active cellular metabolism through structured morphology.

## Instructions
1. **Prioritize Structure Over Brightness**: Do not classify a cell as alive based solely on brightness, contrast, or irregular shapes. Brightness alone is insufficient evidence of viability.
2. **Require Organized Internal Structure**: For a cell to be classified as `1` (alive), it must exhibit:
   - A distinct, well-defined nucleus or organelle with clear boundaries.
   - Visible cytoplasmic texture that is granular or structured, not just a uniform bright region.
   - Evidence of metabolic activity through organized intracellular components.
3. **Default to Dead if Structure is Missing**: If the primary visual features are bright spots, irregular shapes, high contrast, or dark clusters *without* corroborating organized internal structure, default to `0` (dead).
4. **Corroboration Rule**: If only one feature (e.g., a bright spot, irregular shape, or dark cluster) suggests viability, require at least one additional structural indicator (e.g., defined nucleus, granular cytoplasm) to confirm `1`. Otherwise, classify as `0`.
5. **Explicit Negative Check**: Before finalizing a `1` prediction, explicitly check: 'Does this cell have organized internal structure? If no, is the brightness an artifact or debris? If yes, classify as dead.'
6. **Boundary Alone is Insufficient**: The presence of a cell boundary, refractile spots, or internal texture alone is insufficient evidence of viability; internal structural complexity and organization are required.