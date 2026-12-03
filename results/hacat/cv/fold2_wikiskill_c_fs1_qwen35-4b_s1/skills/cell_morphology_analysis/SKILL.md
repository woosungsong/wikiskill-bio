---
name: cell_morphology_analysis
description: Analyzes bright-field microscopy image patches to classify adherent cells as dead (0) or alive (1) based on visible morphology.

## When to Apply
- When classifying bright-field microscopy image patches of adherent cells
- When the model is uncertain about cell viability due to ambiguous morphological features
- When previous classifications show high uncertainty or conflicting signals

## When NOT to Apply
- When the image is too blurry or low resolution to make reliable morphological assessments
- When the cell is clearly outside the field of view or partially occluded
- When the task requires additional context beyond visible morphology (e.g., time-lapse data, staining information)

## Instructions
1. **Assess Membrane Integrity**: Look for smooth, continuous cell boundaries. Note any irregularities like blebbing, shrinkage, or fragmentation.
2. **Evaluate Cytoplasmic Texture**: Check for uniformity vs. granularity/fragmentation. Note any signs of lysis or disintegration.
3. **Examine Nuclear Features**: Look for intact nuclei with visible nucleoli vs. condensed, dark, or fragmented nuclei.
4. **Consider Contextual Clues**: Evaluate overall cell shape, density, and presence of debris or artifacts.
5. **Synthesize Findings**: Weigh all morphological indicators together rather than relying on a single feature. Consider that some features (e.g., bright cytoplasm) can be present in both live and stressed cells.
6. **Classify**: Assign 0 (dead) if multiple indicators suggest cell death (membrane collapse, fragmentation, nuclear condensation). Assign 1 (alive) if multiple indicators suggest viability (intact membranes, organized organelles, no lysis).
7. **Provide Rationale**: Clearly state which morphological features support your classification and note any ambiguous features that were considered.
8. **Dataset-Specific Nuance**: For `live10_MMStack` images, be cautious with features like 'dark nuclear regions' or 'granular cytoplasm'—these may represent normal variation or imaging artifacts rather than death. Only classify as dead (0) if multiple indicators (e.g., membrane collapse, fragmentation, lysis) are present. For `B2-10x_MMStack`, apply standard heuristics more strictly: darkness, condensation, and fragmentation are strong indicators of death.
