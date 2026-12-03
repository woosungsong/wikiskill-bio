---
name: cell_viability_reasoning
origin: Pattern analysis of false negatives (ignoring pyknosis) and false positives (over-interpreting dark nuclei) in bright-field cell classification.
patterns_addressed:
- false_negative_dead_cells: Addresses the tendency to rely solely on intact boundaries and ignore internal necrotic signs like pyknosis.
- false_positive_alive_cells: Addresses the tendency to misinterpret normal nuclear density as pyknosis and ignore refractile cytoplasm.
evolution_history:
- v1.0: Initial creation based on analysis of 4 failed traces and pattern pages. Focuses on refractility as the key differentiator between viable and necrotic cytoplasm.
---