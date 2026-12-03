---
name: cell_morphology_viability_check
origin: Pattern analysis of False Negatives (confusing pyknosis with necrosis) and False Positives (confusing debris with organelles) in bright-field microscopy cell classification.
patterns_addressed:
- B2-10x_MMStack_Pos0_0110: False Negative on Shrunken but Viable Cells (pyknosis misinterpreted as necrosis)
- B2-10x_MMStack_Pos0_0191: False Positive on Viable Cells with Internal Clumping (debris misinterpreted as organelles)
- B2-10x_MMStack_Pos0_0028: False Negative on High-Contrast Healthy Cells (healthy density misinterpreted as debris)
- B2-10x_MMStack_Pos0_0016: False Negative on Shrunken but Viable Cells (pyknosis misinterpreted as necrosis)
- B2-10x_MMStack_Pos0_0136: False Negative on Shrunken but Viable Cells (pyknosis misinterpreted as necrosis)

## Evolution History
- Created to address root causes of False Negatives and False Positives in cell viability classification.
- Focuses on distinguishing physiological nuclear condensation (pyknosis) from necrosis by requiring explicit membrane integrity checks.
- Focuses on distinguishing healthy organelles from dead-cell debris by requiring explicit cytoplasmic organization checks.
- Ensures that cells with intact membranes and organized cytoplasm are classified as alive, even if they show pyknosis or internal clumping.
- Ensures that cells with dark/condensed internal structures without clear organization are classified as dead, even if the membrane appears intact.
---