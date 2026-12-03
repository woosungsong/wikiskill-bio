---
name: cell_morphology_analysis
origin: Created to address failures in cell viability classification from bright-field microscopy images
patterns_addressed:
- False positives: Model over-relied on 'intact membranes' and 'visible organelles' without considering subtle signs of cell death like membrane blebbing or cytoplasmic shrinkage
- False negatives: Model over-relied on 'fragmented cytoplasm' and 'dark debris' without considering that these could be artifacts or stressed but viable cells
- Ambiguous cases: Model failed to synthesize multiple morphological indicators into a coherent assessment
evolution_history:
- Initial creation: To provide a structured approach to morphological analysis for cell viability classification
- Rationale: The existing model was making both false positives and false negatives, suggesting it needed a more nuanced, multi-factor analysis approach
- Expected impact: Improved accuracy by considering multiple morphological features simultaneously rather than relying on single features