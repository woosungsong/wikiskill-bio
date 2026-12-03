---
name: cell_viability_reasoning
origin: Created to address the high rate of false positives (predicting 'alive' when 'dead') and false negatives (predicting 'dead' when 'alive') in the classification of bright-field microscopy image patches of adherent cells.
patterns_addressed:
- Over-reliance on the presence of an intact membrane or visible organelles to classify cells as 'alive' without considering subtle signs of cell death.
- Failure to recognize early-stage apoptosis or nutrient deprivation as signs of cell death.
- Over-interpreting normal morphology as 'alive' when it's actually dead.
- Under-interpreting subtle signs of cell death as 'alive' when it's actually dead.
evolution_history:
- Iteration 0: No action taken.
- Iteration 1: Created 'cell_viability_reasoning' skill to address the high rate of false positives and false negatives in the classification of bright-field microscopy image patches of adherent cells.
---