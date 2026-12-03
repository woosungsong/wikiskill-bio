# Skill Impact Tracker

## Iteration 0
- action: create 'cell-viability-hierarchy'
- val balanced accuracy: 0.688
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,19 @@
+### cell-viability-hierarchy/SKILL.md
+---
+name: cell-viability-hierarchy
+description: Enforces a hierarchical feature weighting system for cell viability classification, prioritizing membrane integrity over nuclear state and cytoplasmic texture.
+
+## When to Apply
+- When the agent predicts 'dead' (0) based primarily on 'dark/condensed nuclei' or 'granular cytoplasm' without sufficient evidence of membrane lysis or structural collapse.
+- When the agent fails to distinguish between normal chromatin condensation (e.g., interphase) and pathological pyknosis.
+- When the agent treats 'granular' cytoplasm as a definitive death signal regardless of nuclear state.
+
+## When NOT to Apply
+- When the agent correctly identifies 'intact cell membranes' and 'refractile cytoplasm' as primary indicators of viability.
+- When the agent observes clear signs of membrane lysis, cytoplasmic fragmentation, or pyknotic nuclei accompanied by structural collapse.
+
+## Instructions
+1. **Membrane Integrity First**: Check for clear, continuous cell boundaries. If boundaries are intact and continuous, prioritize 'alive' (1) unless accompanied by severe cytoplasmic collapse or fragmentation.
+2. **Nuclear State Second**: Evaluate nuclear state (refractile vs. condensed). Dark/condensed nuclei alone are not sufficient for 'dead' (0); they must be accompanied by membrane loss or cytoplasmic fragmentation.
+3. **Cytoplasmic Texture Third**: Treat 'granular' or 'dense' cytoplasm as a potential death signal only when combined with nuclear condensation or membrane loss. If cytoplasm is granular but the nucleus is refractile and membranes are intact, classify as 'alive' (1).
+4. **Final Decision**: If membrane integrity is intact and no clear signs of structural collapse are present, default to 'alive' (1) even if nuclei appear dark or condensed.
```

## Iteration 1
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 2
- action: create 'cell-viability-context-aware'
- val balanced accuracy: 0.688
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,21 @@
+### cell-viability-context-aware/SKILL.md
+---
+name: cell-viability-context-aware
+description: Enforces context-aware feature weighting for cell viability classification, prioritizing membrane integrity over nuclear state and cytoplasmic texture, and preventing hallucination of structural defects.
+
+## When to Apply
+- When the agent predicts 'dead' (0) based primarily on 'dark/condensed nuclei' or 'granular cytoplasm' without sufficient evidence of membrane lysis or structural collapse.
+- When the agent hallucinates 'fragmentation' or 'loss of boundaries' in images containing only diffuse background noise or low-contrast artifacts.
+- When the agent incorrectly predicts 'alive' (1) when a nucleolus is visible, failing to detect cells that are actually dead due to other morphological changes.
+
+## When NOT to Apply
+- When the agent correctly identifies 'intact cell membranes' and 'refractile cytoplasm' as primary indicators of viability.
+- When the agent observes clear signs of membrane lysis, cytoplasmic fragmentation, or pyknotic nuclei accompanied by structural collapse.
+
+## Instructions
+1. **Membrane Integrity First**: Check for clear, continuous cell boundaries. If boundaries are intact and continuous, prioritize 'alive' (1) unless accompanied by severe cytoplasmic collapse or fragmentation.
+2. **Nuclear State Second**: Evaluate nuclear state (refractile vs. condensed). Dark/condensed nuclei alone are not sufficient for 'dead' (0); they must be accompanied by membrane loss or cytoplasmic fragmentation. Distinguish between normal chromatin condensation (e.g., interphase) and pathological pyknosis.
+3. **Cytoplasmic Texture Third**: Treat 'granular' or 'dense' cytoplasm as a potential death signal only when combined with nuclear condensation or membrane loss. If cytoplasm is granular but the nucleus is refractile and membranes are intact, classify as 'alive' (1).
+4. **Structural Integrity Check**: If the agent observes 'fragmentation' or 'loss of boundaries' but the image shows only diffuse background noise or low-contrast artifacts without distinct cellular structures, treat this as a hallucination and default to 'alive' (1) unless other strong death indicators are present.
+5. **Nucleolus Consideration**: Do not use the presence of a nucleolus as a definitive sign of viability. A nucleolus can be present in dead cells. Rely on membrane integrity and cytoplasmic texture for viability determination.
+6. **Final Decision**: If membrane integrity is intact and no clear signs of structural collapse are present, default to 'alive' (1) even if nuclei appear dark or condensed.
```

## Iteration 3
- action: create 'membrane-integrity-first'
- val balanced accuracy: 0.681
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,24 @@
+### membrane-integrity-first/SKILL.md
+---
+name: membrane-integrity-first
+description: Enforces membrane integrity as the primary indicator of cell viability, preventing over-reliance on nuclear state and cytoplasmic texture.
+
+## When to Apply
+- When the agent predicts 'dead' (0) based primarily on 'dark/condensed nuclei' or 'granular cytoplasm' without sufficient evidence of membrane lysis or structural collapse.
+- When the agent fails to distinguish between normal chromatin condensation (e.g., interphase) and pathological pyknosis.
+- When the agent treats 'granular' cytoplasm as a definitive death signal regardless of nuclear state.
+
+## When NOT to Apply
+- When the agent correctly identifies 'intact cell membranes' and 'refractile cytoplasm' as primary indicators of viability.
+- When the agent observes clear signs of membrane lysis, cytoplasmic fragmentation, or pyknotic nuclei accompanied by structural collapse.
+
+## Instructions
+1. **Membrane Integrity First**: Check for clear, continuous cell boundaries. If boundaries are intact and continuous, prioritize 'alive' (1) unless accompanied by severe cytoplasmic collapse or fragmentation.
+2. **Nuclear State Second**: Evaluate nuclear state (refractile vs. condensed). Dark/condensed nuclei alone are not sufficient for 'dead' (0); they must be accompanied by membrane loss or cytoplasmic fragmentation. Distinguish between normal chromatin condensation (e.g., interphase) and pathological pyknosis.
+3. **Cytoplasmic Texture Third**: Treat 'granular' or 'dense' cytoplasm as a potential death signal only when combined with nuclear condensation or membrane loss. If cytoplasm is granular but the nucleus is refractile and membranes are intact, classify as 'alive' (1).
+4. **Final Decision**: If membrane integrity is intact and no clear signs of structural collapse are present, default to 'alive' (1) even if nuclei appear dark or condensed.
+
+## Pattern Addressed
+- over-reliance-on-dark-condensed-nuclei-for-death-detection
+- false-negative-due-to-chromatin-condensation
+- inconsistent-weighting-of-cytoplasmic-texture
```

## Iteration 4
- action: create 'morphological-context-disambiguation'
- val balanced accuracy: 0.654
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,22 @@
+### morphological-context-disambiguation/SKILL.md
+---
+name: morphological-context-disambiguation
+description: Disambiguates cell viability by distinguishing normal chromatin condensation from pyknosis, treating granular cytoplasm as a viability signal when membranes are intact, and avoiding hallucinations of structural collapse.
+
+## When to Apply
+- When the agent predicts 'dead' (0) based primarily on 'dark/condensed nuclei' without sufficient evidence of membrane lysis or structural collapse.
+- When the agent hallucinates 'fragmentation' or 'loss of boundaries' in images containing only diffuse background noise or low-contrast artifacts.
+- When the agent incorrectly predicts 'alive' (1) when a nucleolus is visible, failing to detect cells that are actually dead due to other morphological changes.
+- When the agent treats 'granular' cytoplasm as a definitive death signal regardless of nuclear state.
+
+## When NOT to Apply
+- When the agent correctly identifies 'intact cell membranes' and 'refractile cytoplasm' as primary indicators of viability.
+- When the agent observes clear signs of membrane lysis, cytoplasmic fragmentation, or pyknotic nuclei accompanied by structural collapse.
+
+## Instructions
+1. **Membrane Integrity First**: Check for clear, continuous cell boundaries. If boundaries are intact and continuous, prioritize 'alive' (1) unless accompanied by severe cytoplasmic collapse or fragmentation.
+2. **Nuclear State Disambiguation**: Distinguish between normal chromatin condensation (e.g., interphase) and pathological pyknosis. A 'dark nucleus' is only a death signal if accompanied by: (a) Loss of membrane integrity, (b) Cytoplasmic fragmentation, or (c) Absence of a nucleolus. If the membrane is intact and a nucleolus is visible, the cell is likely alive regardless of nuclear density.
+3. **Cytoplasmic Texture as Viability Signal**: Treat 'granular' or 'dense' cytoplasm as a potential death signal only when combined with nuclear condensation or membrane loss. If cytoplasm is granular but the nucleus is refractile and membranes are intact, classify as 'alive' (1). Granular cytoplasm often indicates metabolic activity.
+4. **Avoid Structural Hallucinations**: If the agent observes 'fragmentation' or 'loss of boundaries' but the image shows only diffuse background noise or low-contrast artifacts without distinct cellular structures, treat this as a hallucination and default to 'alive' (1) unless other strong death indicators are present.
+5. **Nucleolus Consideration**: Do not use the presence of a nucleolus as a definitive sign of viability. A nucleolus can be present in dead cells. Rely on membrane integrity and cytoplasmic texture for viability determination. If the nucleolus is present but the cytoplasm is featureless, shrunken, or the nucleus is dark/condensed without a nucleolus, the cell may be dead.
+6. **Final Decision**: If membrane integrity is intact and no clear signs of structural collapse are present, default to 'alive' (1) even if nuclei appear dark or condensed.
```

## Iteration 5
- action: create 'membrane-integrity-hierarchy'
- val balanced accuracy: 0.714
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,19 @@
+### membrane-integrity-hierarchy/SKILL.md
+---
+name: membrane-integrity-hierarchy
+description: Enforces a hierarchical feature weighting system for cell viability classification, prioritizing membrane integrity over nuclear state and cytoplasmic texture.
+
+## When to Apply
+- When the agent predicts 'dead' (0) based primarily on 'dark/condensed nuclei' or 'granular cytoplasm' without sufficient evidence of membrane lysis or structural collapse.
+- When the agent fails to distinguish between normal chromatin condensation (e.g., interphase) and pathological pyknosis.
+- When the agent treats 'granular' cytoplasm as a definitive death signal regardless of nuclear state.
+
+## When NOT to Apply
+- When the agent correctly identifies 'intact cell membranes' and 'refractile cytoplasm' as primary indicators of viability.
+- When the agent observes clear signs of membrane lysis, cytoplasmic fragmentation, or pyknotic nuclei accompanied by structural collapse.
+
+## Instructions
+1. **Membrane Integrity First**: Check for clear, continuous cell boundaries. If boundaries are intact and continuous, prioritize 'alive' (1) unless accompanied by severe cytoplasmic collapse or fragmentation.
+2. **Nuclear State Second**: Evaluate nuclear state (refractile vs. condensed). Dark/condensed nuclei alone are not sufficient for 'dead' (0); they must be accompanied by membrane loss or cytoplasmic fragmentation. Distinguish between normal chromatin condensation (e.g., interphase) and pathological pyknosis.
+3. **Cytoplasmic Texture Third**: Treat 'granular' or 'dense' cytoplasm as a potential death signal only when combined with nuclear condensation or membrane loss. If cytoplasm is granular but the nucleus is refractile and membranes are intact, classify as 'alive' (1).
+4. **Final Decision**: If membrane integrity is intact and no clear signs of structural collapse are present, default to 'alive' (1) even if nuclei appear dark or condensed.
```

## Iteration 6
- action: create 'morphological-discrimination-refinement'
- val balanced accuracy: 0.602
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,24 @@
+### morphological-discrimination-refinement/SKILL.md
+---
+name: morphological-discrimination-refinement
+description: Refines cell viability classification by distinguishing normal chromatin condensation from pyknosis, and preventing over-reliance on cytoplasmic granularity as a death signal.
+
+## When to Apply
+- When the agent predicts 'dead' (0) based primarily on 'dark/condensed nuclei' or 'granular cytoplasm' without sufficient evidence of membrane lysis or structural collapse.
+- When the agent fails to distinguish between normal chromatin condensation (e.g., interphase) and pathological pyknosis.
+- When the agent treats 'granular' cytoplasm as a definitive death signal regardless of nuclear state.
+
+## When NOT to Apply
+- When the agent correctly identifies 'intact cell membranes' and 'refractile cytoplasm' as primary indicators of viability.
+- When the agent observes clear signs of membrane lysis, cytoplasmic fragmentation, or pyknotic nuclei accompanied by structural collapse.
+
+## Instructions
+1. **Membrane Integrity First**: Check for clear, continuous cell boundaries. If boundaries are intact and continuous, prioritize 'alive' (1) unless accompanied by severe cytoplasmic collapse or fragmentation.
+2. **Nuclear State Nuance**: Distinguish between normal chromatin condensation (e.g., interphase) and pathological pyknosis. A 'dark nucleus' is only a death signal if accompanied by: (a) Loss of membrane integrity, (b) Cytoplasmic fragmentation, or (c) Absence of a nucleolus. If the membrane is intact and a nucleolus is visible, the cell is likely alive regardless of nuclear density.
+3. **Cytoplasmic Texture Context**: Treat 'granular' or 'dense' cytoplasm as a potential death signal only when combined with nuclear condensation or membrane loss. If cytoplasm is granular but the nucleus is refractile and membranes are intact, classify as 'alive' (1). Granular cytoplasm often indicates metabolic activity.
+4. **Final Decision**: If membrane integrity is intact and no clear signs of structural collapse are present, default to 'alive' (1) even if nuclei appear dark or condensed.
+
+## Pattern Addressed
+- over-reliance-on-dark-condensed-nuclei-for-death-detection
+- false-negative-due-to-chromatin-condensation
+- inconsistent-weighting-of-cytoplasmic-texture
```

## Iteration 7
- action: create 'membrane-integrity-hierarchy'
- val balanced accuracy: 0.714
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,21 @@
+### membrane-integrity-hierarchy/SKILL.md
+---
+name: membrane-integrity-hierarchy
+description: Enforces a hierarchical feature weighting system for cell viability classification, prioritizing membrane integrity and structural integrity over nuclear state and cytoplasmic texture.
+
+## When to Apply
+- When the agent predicts 'dead' (0) based primarily on 'dark/condensed nuclei' or 'granular cytoplasm' without sufficient evidence of membrane lysis or structural collapse.
+- When the agent hallucinates 'fragmentation' or 'loss of boundaries' in images containing only diffuse background noise or low-contrast artifacts.
+- When the agent incorrectly predicts 'alive' (1) when a nucleolus is visible, failing to detect cells that are actually dead due to other morphological changes.
+
+## When NOT to Apply
+- When the agent correctly identifies 'intact cell membranes' and 'refractile cytoplasm' as primary indicators of viability.
+- When the agent observes clear signs of membrane lysis, cytoplasmic fragmentation, or pyknotic nuclei accompanied by structural collapse.
+
+## Instructions
+1. **Membrane Integrity First**: Check for clear, continuous cell boundaries. If boundaries are intact and continuous, prioritize 'alive' (1) unless accompanied by severe cytoplasmic collapse or fragmentation.
+2. **Structural Integrity Second**: Evaluate for signs of structural collapse (fragmentation, loss of boundaries, disorganized architecture). If the agent observes 'fragmentation' or 'loss of boundaries' but the image shows only diffuse background noise or low-contrast artifacts without distinct cellular structures, treat this as a hallucination and default to 'alive' (1) unless other strong death indicators are present.
+3. **Nuclear State Third**: Evaluate nuclear state (refractile vs. condensed). Dark/condensed nuclei alone are not sufficient for 'dead' (0); they must be accompanied by membrane loss or cytoplasmic fragmentation. Distinguish between normal chromatin condensation (e.g., interphase) and pathological pyknosis.
+4. **Cytoplasmic Texture Fourth**: Treat 'granular' or 'dense' cytoplasm as a potential death signal only when combined with nuclear condensation or membrane loss. If cytoplasm is granular but the nucleus is refractile and membranes are intact, classify as 'alive' (1).
+5. **Nucleolus Consideration**: Do not use the presence of a nucleolus as a definitive sign of viability. A nucleolus can be present in dead cells. Rely on membrane integrity and structural integrity for viability determination.
+6. **Final Decision**: If membrane integrity is intact and no clear signs of structural collapse are present, default to 'alive' (1) even if nuclei appear dark or condensed.
```
