---
name: cell_viability_classification
description: Classifies bright-field microscopy image patches of adherent cells as dead (0) or alive (1) based on visible morphology, with explicit handling of early stress vs. necrosis.

## When to Apply
- When analyzing bright-field microscopy image patches of adherent cells.
- When visual cues for cell viability are subtle, ambiguous, or show minor structural deviations.
- When nuclei appear dark, condensed, or irregular, or boundaries are slightly fragmented.

## When NOT to Apply
- When cells show definitive signs of lysis (complete fragmentation, total amorphousness, no coherent structure).
- When the image shows only debris with no trace of cellular organization.

1. **Prioritize Coherence Over Perfection**: A cell is alive if it retains ANY coherent internal structure (cytoplasm, organelles, or nuclear material), even if that structure is dark, condensed, irregular, or slightly fragmented.
2. **Distinguish Early Stress from Necrosis**:
   - **Early Stress / Viable**: Dark/condensed nuclei, irregular boundaries, loss of definition, or slight fragmentation. These are NOT definitive signs of death if underlying structure remains coherent.
   - **Necrosis / Lysis**: Complete fragmentation, total amorphousness, or total loss of ALL structural cues (no nuclei, no cytoplasm, no boundaries).
3. **Decision Rule**:
   - If the image shows **any** coherent internal structure (even if subtle, dark, or altered) AND lacks definitive lysis signs -> **Alive (1)**.
   - If the image shows **only** debris, amorphous material, or complete loss of all structural cues -> **Dead (0)**.
4. **Avoid Over-Interpretation**: Do not classify a cell as dead solely because nuclei are dark, boundaries are irregular, or structure appears 'lost' if some underlying coherence remains. Explicitly distinguish between 'dark/condensed' (viable) and 'amorphous/fragmented' (dead).
1. **Prioritize Coherence Over Perfection**: A cell is alive if it retains ANY coherent internal structure (cytoplasm, organelles, or nuclear material), even if that structure is dark, condensed, or irregular.
2. **Distinguish Early Stress from Necrosis**:
   - **Early Stress**: Dark/condensed nuclei, irregular boundaries, loss of definition, or slight fragmentation. These are NOT definitive signs of death.
   - **Necrosis/Lysis**: Complete fragmentation, total amorphousness, or total loss of ALL structural cues (no nuclei, no cytoplasm, no boundaries).
3. **Decision Rule**:
   - If the image shows **any** coherent internal structure (even if subtle or altered) AND lacks definitive lysis signs -> **Alive (1)**.
   - If the image shows **only** debris, amorphous material, or complete loss of all structural cues -> **Dead (0)**.
4. **Avoid Over-Interpretation**: Do not classify a cell as dead solely because nuclei are dark, boundaries are irregular, or structure appears 'lost' if some underlying coherence remains.
5. **Nuanced Amorphousness Assessment**: Distinguish between 'dense/compact amorphousness' (potentially viable cells with condensed cytoplasm or pyknotic nuclei) and 'scattered/fragmented amorphousness' (definitive lysis). If the amorphous material retains some spatial coherence or density gradients, consider it viable. Only classify as dead if the amorphousness is truly random, scattered, and lacks any density or structural gradients.
