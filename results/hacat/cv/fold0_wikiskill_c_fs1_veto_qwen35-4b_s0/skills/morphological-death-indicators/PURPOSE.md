---
name: morphological-death-indicators
origin: Pattern analysis of 'over-reliance-on-darkness-for-death' and 'false-positive-contrast' failures in bright-field cell classification.
patterns_addressed:
- over-reliance-on-darkness-for-death: Agents misclassify dead cells as alive by conflating 'dark nuclei' with 'active tissue'.
- false-positive-contrast: High contrast in 'dead' patches is misinterpreted as 'metabolic activity' due to lack of context about nuclear condensation.
evolution_history:
- v1.0: Created to address consistent failures where agents predicted 'alive' for patches with condensed nuclei or high contrast, failing to distinguish death indicators from life indicators in bright-field microscopy.