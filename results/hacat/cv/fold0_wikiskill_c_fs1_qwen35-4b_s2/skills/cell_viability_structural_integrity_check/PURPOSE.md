---
name: cell_viability_structural_integrity_check
origin: Addressing false positives (mistaking debris/fragments for cells) and false negatives (missing viable cells with non-canonical shapes or local artifacts) in bright-field microscopy classification.
patterns_addressed:
- false-positive-alive-dead-tasks: Enforces explicit structural integrity checks to prevent mistaking debris for organized cells.
evolution_history:
- v1.0: Initial creation based on analysis of 5 execution traces (4 false positives, 1 false negative) showing agent over-reliance on simple boundary/texture cues without verifying population integrity or internal complexity.
---