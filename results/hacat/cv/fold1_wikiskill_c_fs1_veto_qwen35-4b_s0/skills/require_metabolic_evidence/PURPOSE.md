---
name: require_metabolic_evidence
origin: Pattern 'overconfidence_in_intact_boundaries' identified critical failures where model predicts 'alive' for dead cells based solely on intact boundaries.

## Patterns Addressed
- overconfidence_in_intact_boundaries: Fixes prediction of 'alive' for dead cells with intact boundaries but no metabolic signs.

## Evolution History
- Created: Initial skill to enforce dual requirement of structural integrity AND metabolic activity for 'alive' predictions.
- Rationale: Addresses root cause of conflating 'membrane integrity' with 'metabolic viability' in bright-field microscopy analysis.