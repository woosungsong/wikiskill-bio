---
name: viability_negative_constraint
origin: Pattern hallucinated_viability
patterns_addressed:
- hallucinated_viability
- false_negative_dead_cells (complementary)
evolution_history:
- Iteration 0: Initial proposal rejected (val=0.513)
- Iteration 1: Same proposal rejected (val=0.513)
- Iteration 2: morphological_viability_check proposed (val=0.549), rejected
- Current: Refined viability_negative_constraint based on accumulated evidence from 4+ failed traces showing consistent false positives on bright spots, irregular shapes, and dark clusters without organized organelles.