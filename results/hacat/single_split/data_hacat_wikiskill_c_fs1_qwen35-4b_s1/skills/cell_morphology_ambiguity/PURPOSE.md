---
name: cell_morphology_ambiguity
origin: Initial skill creation to address failures in ambiguous cell classification cases.
patterns_addressed:
- False negatives (pred=0, gold=1): Cells with 'dark, irregular bodies' but retained 'defined boundaries' or 'granular texture'.
- False positives (pred=1, gold=0): Cells with 'bright, refractile structures' but early signs of degradation.
- Ambiguous morphological states: Transitional cells that fall between clear alive and dead categories.
evolution_history:
- v1.0: Initial creation to provide concrete reasoning strategies for ambiguous cases.
