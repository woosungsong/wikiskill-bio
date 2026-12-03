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

1. Check for structural integrity: Is there an intact cell membrane or defined boundary?
2. Check for metabolic activity: Is there bright cytoplasm, distinct organelles, or refractile structures?
3. Decision logic (Consensus of Evidence):
   - **Predict DEAD (0) ONLY if there is a CONSENSUS of strong death indicators**:
     - (Broken/absent boundaries) AND (dark/condensed nucleus) AND (granular/indistinct cytoplasm) OR
     - (Intact boundaries) AND (dark/condensed nucleus) AND (granular/indistinct cytoplasm) AND (loss of refractile structures OR membrane blebbing/rupture).
     - **Do NOT predict DEAD** based solely on 'dark nucleus' or 'granular cytoplasm' unless supported by additional signs (e.g., membrane issues, loss of refractility).
   - **Predict ALIVE (1) ONLY if there is a CONSENSUS of strong life indicators**:
     - (Intact boundaries) AND (bright/refractile cytoplasm) AND (distinct organelles) AND (no signs of membrane rupture or extreme granularity).
     - **Do NOT predict ALIVE** based solely on 'bright cytoplasm' or 'visible organelles' if there are conflicting signs (e.g., dark nucleus, granular cytoplasm, membrane issues).
   - **Ambiguous cases**: If only one or two features are present (e.g., 'dark nucleus' alone, or 'bright cytoplasm' alone), default to 'alive' unless there is strong corroborating evidence of death (e.g., granular cytoplasm + membrane issues).
4. Prioritize the combination of features: 'bright refractile cytoplasm' + 'distinct organelles' = strong life signal; 'dark nucleus' + 'granular cytoplasm' + 'membrane issues' = strong death signal. Avoid relying on single features (e.g., 'dark nucleus' alone, 'bright cytoplasm' alone) as definitive indicators. The agent must explicitly check for the **absence** of metabolic activity (not just the presence of a dark nucleus) before predicting 'dead'.
1. Check for structural integrity: Is there an intact cell membrane or defined boundary?
2. Check for metabolic activity: Is there bright cytoplasm, distinct organelles, or refractile structures?
3. Decision logic:
   - If boundaries are intact BUT cytoplasm is dark/indistinct/granular OR nucleus is dark/condensed → PREDICT DEAD (0)
   - If boundaries are intact AND cytoplasm is bright/active OR organelles are visible → PREDICT ALIVE (1)
   - If boundaries are broken/absent → PREDICT DEAD (0)
4. Prioritize internal texture over boundary continuity when determining viability