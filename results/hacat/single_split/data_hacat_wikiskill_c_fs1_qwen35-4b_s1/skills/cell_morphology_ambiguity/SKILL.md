---
name: cell_morphology_ambiguity
description: Classifies bright-field microscopy image patches of adherent cells as dead (0) or alive (1) based on visible morphology, with special attention to ambiguous cases where cells exhibit transitional or degraded features.

## When to Apply
- When the cell shows signs of both life and death (e.g., intact but dim cytoplasm, or fragmented but with residual structure).
- When the cell appears 'almost dead' but retains subtle signs of viability (e.g., faint granular texture, weak membrane continuity).
- When the cell appears 'almost alive' but shows early signs of degradation (e.g., slight membrane irregularity, reduced refractility).

## When NOT to Apply
- When the cell is clearly dead: no membrane, amorphous debris, complete loss of structure.
- When the cell is clearly alive: bright refractile nucleus, intact continuous membrane, strong granular texture.
- When the image quality is too poor to make any reliable morphological assessment.

## Instructions
1. **Assess Membrane Integrity**: Is the cell membrane continuous and well-defined? If yes, lean towards alive. If fragmented or collapsed, lean towards dead.
2. **Evaluate Cytoplasmic Texture**: Is there visible granular texture or internal structure? If yes, lean towards alive. If homogeneous, dark, or absent, lean towards dead.
3. **Check for Refractility**: Is the cell bright and refractile? If yes, lean towards alive. If dark or dim, lean towards dead.
4. **Handle Ambiguity**: If the cell shows mixed signals (e.g., intact membrane but dim cytoplasm), prioritize the presence of structural integrity over subtle degradation. If the cell shows early signs of death (e.g., slight membrane irregularity) but retains clear internal structure, prioritize the internal structure.
5. **Avoid Over-Interpretation**: Do not assume 'darkness' or 'irregularity' alone indicates death. Look for the absence of key features (membrane, granular texture, refractility).
6. **Final Decision**: If in doubt, err on the side of 'alive' if there is any evidence of structural integrity or internal organization.