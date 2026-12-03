---
name: morphological_confidence_check
origin: Iteration 0 - False negatives on blurry/low-contrast live cells and debris-only patches due to over-reliance on distinct boundaries.
patterns_addressed:
- B2-10x_MMStack_Pos0_0051_Failure: False negative on blurry/low-contrast live cells.
- B2-10x_MMStack_Pos0_0028_Failure: False negative on debris-only patches.
- B2-10x_MMStack_Pos0_0262_Failure: False negative on apoptotic/necrotic cells due to strict morphological requirements.
evolution_history:
- Iteration 0: Created to address false negatives on blurry/low-contrast live cells and debris-only patches. Focuses on introducing a confidence check for image quality and internal organization.