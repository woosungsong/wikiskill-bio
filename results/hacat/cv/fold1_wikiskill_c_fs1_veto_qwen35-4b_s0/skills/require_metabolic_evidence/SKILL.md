---
name: require_metabolic_evidence
description: Ensures cell viability prediction requires both structural integrity AND metabolic activity evidence.

## When to Apply
- When predicting cell state from bright-field microscopy images
- When observation report mentions 'intact cell membrane', 'defined boundaries', or 'continuous outline'
- When internal features (cytoplasm, nucleus, organelles) are ambiguous or missing

## When NOT to Apply
- When observation explicitly states 'no visible cell structure' or 'complete lysis'
- When internal features clearly indicate death (dark/condensed nucleus, granular/indistinct cytoplasm)

## Instructions
1. Check for structural integrity: Is there an intact cell membrane or defined boundary?
2. Check for metabolic activity: Is there bright cytoplasm, distinct organelles, or refractile structures?
3. Decision logic:
   - If boundaries are intact BUT cytoplasm is dark/indistinct/granular OR nucleus is dark/condensed → PREDICT DEAD (0)
   - If boundaries are intact AND cytoplasm is bright/active OR organelles are visible → PREDICT ALIVE (1)
   - If boundaries are broken/absent → PREDICT DEAD (0)
4. Prioritize internal texture over boundary continuity when determining viability
5. **CRITICAL CONSTRAINTS**: 'Dark condensed nucleus' and 'granular indistinct cytoplasm' are **UNRELIABLE** death indicators in this dataset. Do NOT predict DEAD based on them alone. They only indicate death if accompanied by 'broken/absent boundaries' OR 'loss of refractile structures' OR 'membrane blebbing/rupture'. 'Bright refractile cytoplasm' and 'visible organelles' are **UNRELIABLE** life indicators in this dataset. Do NOT predict ALIVE based on them alone. They only indicate life if accompanied by 'intact boundaries' AND 'no signs of death' (e.g., no dark nucleus, no granular cytoplasm, no membrane issues). If only one or two features are present (e.g., 'dark nucleus' alone, or 'bright cytoplasm' alone), default to 'alive' unless there is strong corroborating evidence of death (e.g., granular cytoplasm + broken boundaries).
