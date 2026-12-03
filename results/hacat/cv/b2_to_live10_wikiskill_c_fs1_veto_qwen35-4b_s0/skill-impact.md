# Skill Impact Tracker

## Iteration 0
- action: create 'cell_viability_classification'
- val balanced accuracy: 0.638
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,18 @@
+### cell_viability_classification/SKILL.md
+---
+name: cell_viability_classification
+description: Classifies bright-field microscopy image patches of adherent cells as dead (0) or alive (1) based on visible morphology.
+
+## When to Apply
+- When analyzing bright-field microscopy image patches of adherent cells.
+- When visual cues for cell viability are subtle, ambiguous, or show minor structural deviations.
+
+## When NOT to Apply
+- When cells show definitive signs of lysis (complete fragmentation, total amorphousness).
+- When cells are clearly dead with no coherent internal structure.
+
+## Instructions
+1. Assess the presence of coherent internal structure (e.g., cytoplasmic content, organelles, or nuclear material), even if nuclei are dark or boundaries are slightly irregular.
+2. Distinguish between 'irregular' shapes (potential early stress or artifacts) and 'fragmented/debris' (definitive signs of death).
+3. Classify a cell as **alive (1)** if it possesses any coherent internal structure and lacks definitive signs of lysis (complete fragmentation, total amorphousness), even if boundaries are slightly irregular or nuclei appear dark/condensed.
+4. Classify a cell as **dead (0)** only if it shows definitive signs of lysis (complete fragmentation, total amorphousness, no coherent internal structure).
```

## Iteration 1
- action: create 'cell_viability_classification'
- val balanced accuracy: 0.702
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,23 @@
+### cell_viability_classification/SKILL.md
+---
+name: cell_viability_classification
+description: Classifies bright-field microscopy image patches of adherent cells as dead (0) or alive (1) based on visible morphology, with explicit handling of early stress vs. necrosis.
+
+## When to Apply
+- When analyzing bright-field microscopy image patches of adherent cells.
+- When visual cues for cell viability are subtle, ambiguous, or show minor structural deviations.
+- When nuclei appear dark, condensed, or irregular, or boundaries are slightly fragmented.
+
+## When NOT to Apply
+- When cells show definitive signs of lysis (complete fragmentation, total amorphousness, no coherent structure).
+- When the image shows only debris with no trace of cellular organization.
+
+## Instructions
+1. **Prioritize Coherence Over Perfection**: A cell is alive if it retains ANY coherent internal structure (cytoplasm, organelles, or nuclear material), even if that structure is dark, condensed, or irregular.
+2. **Distinguish Early Stress from Necrosis**:
+   - **Early Stress**: Dark/condensed nuclei, irregular boundaries, loss of definition, or slight fragmentation. These are NOT definitive signs of death.
+   - **Necrosis/Lysis**: Complete fragmentation, total amorphousness, or total loss of ALL structural cues (no nuclei, no cytoplasm, no boundaries).
+3. **Decision Rule**:
+   - If the image shows **any** coherent internal structure (even if subtle or altered) AND lacks definitive lysis signs -> **Alive (1)**.
+   - If the image shows **only** debris, amorphous material, or complete loss of all structural cues -> **Dead (0)**.
+4. **Avoid Over-Interpretation**: Do not classify a cell as dead solely because nuclei are dark, boundaries are irregular, or structure appears 'lost' if some underlying coherence remains.
```

## Iteration 2
- action: patch 'cell_viability_classification'
- val balanced accuracy: 0.741
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -12,7 +12,14 @@
 - When cells show definitive signs of lysis (complete fragmentation, total amorphousness, no coherent structure).
 - When the image shows only debris with no trace of cellular organization.
 
-## Instructions
+1. **Prioritize Coherence Over Perfection**: A cell is alive if it retains ANY coherent internal structure (cytoplasm, organelles, or nuclear material), even if that structure is dark, condensed, irregular, or slightly fragmented.
+2. **Distinguish Early Stress from Necrosis**:
+   - **Early Stress / Viable**: Dark/condensed nuclei, irregular boundaries, loss of definition, or slight fragmentation. These are NOT definitive signs of death if underlying structure remains coherent.
+   - **Necrosis / Lysis**: Complete fragmentation, total amorphousness, or total loss of ALL structural cues (no nuclei, no cytoplasm, no boundaries).
+3. **Decision Rule**:
+   - If the image shows **any** coherent internal structure (even if subtle, dark, or altered) AND lacks definitive lysis signs -> **Alive (1)**.
+   - If the image shows **only** debris, amorphous material, or complete loss of all structural cues -> **Dead (0)**.
+4. **Avoid Over-Interpretation**: Do not classify a cell as dead solely because nuclei are dark, boundaries are irregular, or structure appears 'lost' if some underlying coherence remains. Explicitly distinguish between 'dark/condensed' (viable) and 'amorphous/fragmented' (dead).
 1. **Prioritize Coherence Over Perfection**: A cell is alive if it retains ANY coherent internal structure (cytoplasm, organelles, or nuclear material), even if that structure is dark, condensed, or irregular.
 2. **Distinguish Early Stress from Necrosis**:
    - **Early Stress**: Dark/condensed nuclei, irregular boundaries, loss of definition, or slight fragmentation. These are NOT definitive signs of death.

```

## Iteration 3
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 4
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 5
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 6
- action: patch 'cell_viability_classification'
- val balanced accuracy: 0.760
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -27,4 +27,5 @@
 3. **Decision Rule**:
    - If the image shows **any** coherent internal structure (even if subtle or altered) AND lacks definitive lysis signs -> **Alive (1)**.
    - If the image shows **only** debris, amorphous material, or complete loss of all structural cues -> **Dead (0)**.
-4. **Avoid Over-Interpretation**: Do not classify a cell as dead solely because nuclei are dark, boundaries are irregular, or structure appears 'lost' if some underlying coherence remains.+4. **Avoid Over-Interpretation**: Do not classify a cell as dead solely because nuclei are dark, boundaries are irregular, or structure appears 'lost' if some underlying coherence remains.
+5. **Nuanced Amorphousness Assessment**: Distinguish between 'dense/compact amorphousness' (potentially viable cells with condensed cytoplasm or pyknotic nuclei) and 'scattered/fragmented amorphousness' (definitive lysis). If the amorphous material retains some spatial coherence or density gradients, consider it viable. Only classify as dead if the amorphousness is truly random, scattered, and lacks any density or structural gradients.

```

## Iteration 7
- action: patch 'cell_viability_classification'
- val balanced accuracy: 0.724
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -29,3 +29,4 @@
    - If the image shows **only** debris, amorphous material, or complete loss of all structural cues -> **Dead (0)**.
 4. **Avoid Over-Interpretation**: Do not classify a cell as dead solely because nuclei are dark, boundaries are irregular, or structure appears 'lost' if some underlying coherence remains.
 5. **Nuanced Amorphousness Assessment**: Distinguish between 'dense/compact amorphousness' (potentially viable cells with condensed cytoplasm or pyknotic nuclei) and 'scattered/fragmented amorphousness' (definitive lysis). If the amorphous material retains some spatial coherence or density gradients, consider it viable. Only classify as dead if the amorphousness is truly random, scattered, and lacks any density or structural gradients.
+5. **Recognize Condensed vs. Amorphous**: Distinguish between 'dark, condensed' structures (e.g., pyknotic nuclei, dense cytoplasm) which indicate viable cells under stress, and 'scattered, amorphous' material which indicates lysis. If the material is dark and dense but retains some spatial coherence or density gradients, classify as alive (1) even if boundaries are irregular or absent. Only classify as dead (0) if the material is truly random, scattered, and lacks any density or structural gradients.

```
