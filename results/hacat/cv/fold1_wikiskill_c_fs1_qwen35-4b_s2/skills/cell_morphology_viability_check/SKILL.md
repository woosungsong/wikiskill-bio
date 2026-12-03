---
name: cell_morphology_viability_check
description: Classifies adherent cells as dead (0) or alive (1) based on visible morphology in bright-field microscopy.

## When to Apply
- When analyzing bright-field microscopy image patches of adherent cells.
- When the agent observes ambiguous features (e.g., condensed nuclei, dark cytoplasm, or internal clumping) that could indicate either death or viable stress responses.

## When NOT to Apply
- When the cell clearly shows lysis, membrane rupture, or complete structural disintegration (already covered by general death patterns).
- When the cell clearly shows elongated shape, visible organelles, and intact membrane (already covered by general alive patterns).

## Instructions
1. **Check Membrane Integrity First**: Determine if the cell outline is smooth, continuous, and intact. If the membrane is fragmented, irregular, or ruptured, classify as **dead (0)** regardless of internal features.
2. **Distinguish Pyknosis from Necrosis**: If nuclei appear dark and condensed (pyknotic):
   - If the cell outline is intact and cytoplasm is organized, classify as **alive (1)** (pyknosis is a physiological response, not death).
   - If the cell outline is irregular/fragmented or cytoplasm is disorganized, classify as **dead (0)**.
3. **Verify Cytoplasmic Organization**: If internal structures are visible:
   - If structures are organized with clear boundaries and suggest functional organelles, classify as **alive (1)**.
   - If structures are dark, condensed, or clumped without clear organization (mimicking debris), classify as **dead (0)**.
4. **Final Decision**: Only classify as **dead (0)** if there is clear evidence of membrane disruption OR (intact membrane AND pyknotic nuclei with fragmented outline) OR (intact membrane AND disorganized/debris-like internal structures).
   Otherwise, classify as **alive (1)**.