---
name: cell-viability-hierarchy
origin: Pattern analysis of over-reliance on dark/condensed nuclei and inconsistent cytoplasmic texture weighting in bright-field microscopy cell classification.
patterns_addressed:
- over-reliance-on-dark-condensed-nuclei-for-death-detection
- inconsistent-weighting-of-cytoplasmic-texture

## Evolution History
- v1.0: Created to address failures where the agent predicts 'dead' based solely on dark/condensed nuclei or granular cytoplasm, missing viable cells with normal chromatin condensation. Enforces a hierarchical feature weighting system: Membrane Integrity > Nuclear State > Cytoplasmic Texture.