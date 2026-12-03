# Skill Impact Tracker

## Iteration 0
- action: create 'cell_morphology_viability_check'
- val balanced accuracy: 0.722
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,23 @@
+### cell_morphology_viability_check/SKILL.md
+---
+name: cell_morphology_viability_check
+description: Classifies adherent cells as dead (0) or alive (1) based on visible morphology in bright-field microscopy.
+
+## When to Apply
+- When analyzing bright-field microscopy image patches of adherent cells.
+- When the agent observes ambiguous features (e.g., condensed nuclei, dark cytoplasm, or internal clumping) that could indicate either death or viable stress responses.
+
+## When NOT to Apply
+- When the cell clearly shows lysis, membrane rupture, or complete structural disintegration (already covered by general death patterns).
+- When the cell clearly shows elongated shape, visible organelles, and intact membrane (already covered by general alive patterns).
+
+## Instructions
+1. **Check Membrane Integrity First**: Determine if the cell outline is smooth, continuous, and intact. If the membrane is fragmented, irregular, or ruptured, classify as **dead (0)** regardless of internal features.
+2. **Distinguish Pyknosis from Necrosis**: If nuclei appear dark and condensed (pyknotic):
+   - If the cell outline is intact and cytoplasm is organized, classify as **alive (1)** (pyknosis is a physiological response, not death).
+   - If the cell outline is irregular/fragmented or cytoplasm is disorganized, classify as **dead (0)**.
+3. **Verify Cytoplasmic Organization**: If internal structures are visible:
+   - If structures are organized with clear boundaries and suggest functional organelles, classify as **alive (1)**.
+   - If structures are dark, condensed, or clumped without clear organization (mimicking debris), classify as **dead (0)**.
+4. **Final Decision**: Only classify as **dead (0)** if there is clear evidence of membrane disruption OR (intact membrane AND pyknotic nuclei with fragmented outline) OR (intact membrane AND disorganized/debris-like internal structures).
+   Otherwise, classify as **alive (1)**.
```

## Iteration 1
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 2
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 3
- action: patch 'cell_morphology_viability_check'
- val balanced accuracy: 0.696
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -11,7 +11,18 @@
 - When the cell clearly shows lysis, membrane rupture, or complete structural disintegration (already covered by general death patterns).
 - When the cell clearly shows elongated shape, visible organelles, and intact membrane (already covered by general alive patterns).
 
-## Instructions
+1. **Check Membrane Integrity First**: Determine if the cell outline is smooth, continuous, and intact. If the membrane is fragmented, irregular, or ruptured, classify as **dead (0)** regardless of internal features.
+2. **Evaluate Nuclei and Cytoplasm Together**: 
+   - If nuclei are dark/condensed (pyknotic):
+     - If internal structures are **organized** with clear boundaries suggesting functional organelles, classify as **alive (1)** (pyknosis alone is not death).
+     - If internal structures are **disorganized, dark, or debris-like**, classify as **dead (0)** (pyknosis + debris indicates death).
+   - If nuclei are normal:
+     - If internal structures are **organized** with clear boundaries, classify as **alive (1)**.
+     - If internal structures are **disorganized, dark, or debris-like**, classify as **dead (0)**.
+3. **Verify Cytoplasmic Organization**: If internal structures are visible:
+   - If structures are **organized** with clear boundaries and suggest functional organelles, classify as **alive (1)**.
+   - If structures are **dark, condensed, or clumped without clear organization** (mimicking debris), classify as **dead (0)**.
+4. **Final Decision**: Only classify as **dead (0)** if there is clear evidence of membrane disruption OR (intact membrane AND pyknotic nuclei with disorganized/debris-like internal structures) OR (intact membrane AND disorganized/debris-like internal structures). Otherwise, classify as **alive (1)**.
 1. **Check Membrane Integrity First**: Determine if the cell outline is smooth, continuous, and intact. If the membrane is fragmented, irregular, or ruptured, classify as **dead (0)** regardless of internal features.
 2. **Distinguish Pyknosis from Necrosis**: If nuclei appear dark and condensed (pyknotic):
    - If the cell outline is intact and cytoplasm is organized, classify as **alive (1)** (pyknosis is a physiological response, not death).

```

## Iteration 4
- action: patch 'cell_morphology_viability_check'
- val balanced accuracy: 0.662
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -11,7 +11,16 @@
 - When the cell clearly shows lysis, membrane rupture, or complete structural disintegration (already covered by general death patterns).
 - When the cell clearly shows elongated shape, visible organelles, and intact membrane (already covered by general alive patterns).
 
-## Instructions
+1. **Check Membrane Integrity First**: Determine if the cell outline is smooth, continuous, and intact. If the membrane is fragmented, irregular, or ruptured, classify as **dead (0)** regardless of internal features.
+2. **Distinguish Pyknosis from Necrosis**: If nuclei appear dark and condensed (pyknotic):
+   - If the cell outline is intact and cytoplasm is organized, classify as **alive (1)** (pyknosis is a physiological response, not death).
+   - If the cell outline is irregular/fragmented or cytoplasm is disorganized, classify as **dead (0)**.
+3. **Verify Cytoplasmic Organization (Critical)**: If internal structures are visible, they must represent **functional organelles** to classify as **alive (1)**:
+   - **Alive (1)**: Structures show clear boundaries, distinct shapes (e.g., granules, vacuoles), and suggest metabolic activity (e.g., cytoplasmic flow, organized distribution).
+   - **Dead (0)**: Structures are dark, condensed, clumped, or lack clear boundaries (mimicking debris, protein aggregation, or lysed content). Even if the outline is intact, **condensed/debris-like internal structures indicate death**.
+4. **Final Decision**: Only classify as **dead (0)** if there is clear evidence of membrane disruption OR (intact membrane AND pyknotic nuclei with fragmented outline) OR (intact membrane AND disorganized/debris-like internal structures). Otherwise, classify as **alive (1)**.
+
+**Key Rule**: An intact outline is **necessary but not sufficient** for viability. Internal structures must be **functionally organized** (not just distinct or bright) to confirm life.
 1. **Check Membrane Integrity First**: Determine if the cell outline is smooth, continuous, and intact. If the membrane is fragmented, irregular, or ruptured, classify as **dead (0)** regardless of internal features.
 2. **Distinguish Pyknosis from Necrosis**: If nuclei appear dark and condensed (pyknotic):
    - If the cell outline is intact and cytoplasm is organized, classify as **alive (1)** (pyknosis is a physiological response, not death).

```

## Iteration 5
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 6
- action: patch 'cell_morphology_viability_check'
- val balanced accuracy: 0.677
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -13,6 +13,16 @@
 
 ## Instructions
 1. **Check Membrane Integrity First**: Determine if the cell outline is smooth, continuous, and intact. If the membrane is fragmented, irregular, or ruptured, classify as **dead (0)** regardless of internal features.
+2. **Verify Cytoplasmic Organization (Critical)**: If the membrane is intact, examine internal structures. Viability requires evidence of **functional organization**, not just presence, brightness, or distinctness:
+   - **Alive (1)**: Internal structures show clear boundaries, distinct shapes (e.g., granules, vacuoles), and suggest metabolic activity (e.g., organized distribution, cytoplasmic flow). They must look like distinct organelles, not just dark/bright blobs.
+   - **Dead (0)**: Internal structures are dark, condensed, clumped, or lack clear boundaries (mimicking debris, protein aggregation, or lysed content). Even if the outline is intact, **condensed/debris-like internal structures indicate death**.
+3. **Distinguish Pyknosis from Necrosis**: If nuclei appear dark and condensed (pyknotic):
+   - If the cell outline is intact AND cytoplasm is organized (per Step 2), classify as **alive (1)** (pyknosis is a physiological response, not death).
+   - If the cell outline is irregular/fragmented OR cytoplasm is disorganized/debris-like, classify as **dead (0)**.
+4. **Final Decision**: Only classify as **dead (0)** if there is clear evidence of membrane disruption OR (intact membrane AND pyknotic nuclei with fragmented outline) OR (intact membrane AND disorganized/debris-like internal structures). Otherwise, classify as **alive (1)**.
+
+**Key Rule**: An intact outline is **necessary but not sufficient** for viability. Internal structures must be **functionally organized** (not just distinct or bright) to confirm life.
+1. **Check Membrane Integrity First**: Determine if the cell outline is smooth, continuous, and intact. If the membrane is fragmented, irregular, or ruptured, classify as **dead (0)** regardless of internal features.
 2. **Distinguish Pyknosis from Necrosis**: If nuclei appear dark and condensed (pyknotic):
    - If the cell outline is intact and cytoplasm is organized, classify as **alive (1)** (pyknosis is a physiological response, not death).
    - If the cell outline is irregular/fragmented or cytoplasm is disorganized, classify as **dead (0)**.

```

## Iteration 7
- action: patch 'cell_morphology_viability_check'
- val balanced accuracy: 0.692
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -20,4 +20,13 @@
    - If structures are organized with clear boundaries and suggest functional organelles, classify as **alive (1)**.
    - If structures are dark, condensed, or clumped without clear organization (mimicking debris), classify as **dead (0)**.
 4. **Final Decision**: Only classify as **dead (0)** if there is clear evidence of membrane disruption OR (intact membrane AND pyknotic nuclei with fragmented outline) OR (intact membrane AND disorganized/debris-like internal structures).
-   Otherwise, classify as **alive (1)**.+   Otherwise, classify as **alive (1)**.
+2. **Verify Cytoplasmic Organization (Critical)**: If internal structures are visible, they must represent **functional organelles** to classify as **alive (1)**:
+   - **Alive (1)**: Internal structures show **distinct shapes** (e.g., granules, vacuoles), **clear boundaries**, and **organized distribution** (e.g., cytoplasmic flow, metabolic activity indicators). They must look like distinct, functional organelles, not just bright or dark blobs.
+   - **Dead (0)**: Internal structures are **dark, condensed, clumped, or lack clear boundaries** (mimicking debris, protein aggregation, or lysed content). Even if the outline is intact, **condensed/debris-like internal structures indicate death**.
+3. **Distinguish Pyknosis from Necrosis**: If nuclei appear dark and condensed (pyknotic):
+   - If the cell outline is intact AND cytoplasm is organized (per Step 2), classify as **alive (1)** (pyknosis is a physiological response, not death).
+   - If the cell outline is irregular/fragmented OR cytoplasm is disorganized/debris-like, classify as **dead (0)**.
+4. **Final Decision**: Only classify as **dead (0)** if there is clear evidence of membrane disruption OR (intact membrane AND pyknotic nuclei with fragmented outline) OR (intact membrane AND disorganized/debris-like internal structures). Otherwise, classify as **alive (1)**.
+
+**Key Rule**: An intact outline is **necessary but not sufficient** for viability. Internal structures must be **functionally organized** (not just distinct or bright) to confirm life. If internal structures are 'bright/organized' but lack distinct shapes or clear boundaries, or appear 'condensed/clumped', classify as **dead (0)**.

```
