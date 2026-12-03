# Skill Impact Tracker

## Iteration 0
- action: create 'require_metabolic_evidence'
- val balanced accuracy: 0.643
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,22 @@
+### require_metabolic_evidence/SKILL.md
+---
+name: require_metabolic_evidence
+description: Ensures cell viability prediction requires both structural integrity AND metabolic activity evidence.
+
+## When to Apply
+- When predicting cell state from bright-field microscopy images
+- When observation report mentions 'intact cell membrane', 'defined boundaries', or 'continuous outline'
+- When internal features (cytoplasm, nucleus, organelles) are ambiguous or missing
+
+## When NOT to Apply
+- When observation explicitly states 'no visible cell structure' or 'complete lysis'
+- When internal features clearly indicate death (dark/condensed nucleus, granular/indistinct cytoplasm)
+
+## Instructions
+1. Check for structural integrity: Is there an intact cell membrane or defined boundary?
+2. Check for metabolic activity: Is there bright cytoplasm, distinct organelles, or refractile structures?
+3. Decision logic:
+   - If boundaries are intact BUT cytoplasm is dark/indistinct/granular OR nucleus is dark/condensed → PREDICT DEAD (0)
+   - If boundaries are intact AND cytoplasm is bright/active OR organelles are visible → PREDICT ALIVE (1)
+   - If boundaries are broken/absent → PREDICT DEAD (0)
+4. Prioritize internal texture over boundary continuity when determining viability
```

## Iteration 1
- action: patch 'require_metabolic_evidence'
- val balanced accuracy: 0.592
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -12,7 +12,13 @@
 - When observation explicitly states 'no visible cell structure' or 'complete lysis'
 - When internal features clearly indicate death (dark/condensed nucleus, granular/indistinct cytoplasm)
 
-## Instructions
+1. Check for structural integrity: Is there an intact cell membrane or defined boundary?
+2. Check for metabolic activity: Is there bright cytoplasm, distinct organelles, or refractile structures?
+3. Decision logic:
+   - If boundaries are intact BUT cytoplasm is dark/indistinct/granular OR nucleus is dark/condensed → PREDICT DEAD (0) UNLESS 'bright refractile cytoplasm' is ALSO present AND 'distinct organelles' are visible. If 'bright cytoplasm' + 'distinct organelles' are present, predict ALIVE (1) even if nucleus is dark.
+   - If boundaries are intact AND cytoplasm is bright/active OR organelles are visible → PREDICT ALIVE (1) unless there is a clear sign of membrane rupture or extreme granularity that overrides the brightness.
+   - If boundaries are broken/absent → PREDICT DEAD (0).
+4. Prioritize the combination of features: 'bright cytoplasm' + 'distinct organelles' = alive; 'dark nucleus' + 'granular cytoplasm' + 'no boundaries' = dead (but verify against ground truth anomalies). The agent needs to be more cautious about 'dark nuclei' and 'granular cytoplasm' as they appear to be unreliable indicators in this dataset.
 1. Check for structural integrity: Is there an intact cell membrane or defined boundary?
 2. Check for metabolic activity: Is there bright cytoplasm, distinct organelles, or refractile structures?
 3. Decision logic:

```

## Iteration 2
- action: patch 'require_metabolic_evidence'
- val balanced accuracy: 0.632
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -12,7 +12,18 @@
 - When observation explicitly states 'no visible cell structure' or 'complete lysis'
 - When internal features clearly indicate death (dark/condensed nucleus, granular/indistinct cytoplasm)
 
-## Instructions
+1. Check for structural integrity: Is there an intact cell membrane or defined boundary?
+2. Check for metabolic activity: Is there bright cytoplasm, distinct organelles, or refractile structures?
+3. Decision logic (Consensus of Evidence):
+   - **Predict DEAD (0) ONLY if there is a CONSENSUS of strong death indicators**:
+     - (Broken/absent boundaries) AND (dark/condensed nucleus) AND (granular/indistinct cytoplasm) OR
+     - (Intact boundaries) AND (dark/condensed nucleus) AND (granular/indistinct cytoplasm) AND (loss of refractile structures OR membrane blebbing/rupture).
+     - **Do NOT predict DEAD** based solely on 'dark nucleus' or 'granular cytoplasm' unless supported by additional signs (e.g., membrane issues, loss of refractility).
+   - **Predict ALIVE (1) ONLY if there is a CONSENSUS of strong life indicators**:
+     - (Intact boundaries) AND (bright/refractile cytoplasm) AND (distinct organelles) AND (no signs of membrane rupture or extreme granularity).
+     - **Do NOT predict ALIVE** based solely on 'bright cytoplasm' or 'visible organelles' if there are conflicting signs (e.g., dark nucleus, granular cytoplasm, membrane issues).
+   - **Ambiguous cases**: If only one or two features are present (e.g., 'dark nucleus' alone, or 'bright cytoplasm' alone), default to 'alive' unless there is strong corroborating evidence of death (e.g., granular cytoplasm + membrane issues).
+4. Prioritize the combination of features: 'bright refractile cytoplasm' + 'distinct organelles' = strong life signal; 'dark nucleus' + 'granular cytoplasm' + 'membrane issues' = strong death signal. Avoid relying on single features (e.g., 'dark nucleus' alone, 'bright cytoplasm' alone) as definitive indicators.
 1. Check for structural integrity: Is there an intact cell membrane or defined boundary?
 2. Check for metabolic activity: Is there bright cytoplasm, distinct organelles, or refractile structures?
 3. Decision logic:

```

## Iteration 3
- action: patch 'require_metabolic_evidence'
- val balanced accuracy: 0.632
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -12,7 +12,18 @@
 - When observation explicitly states 'no visible cell structure' or 'complete lysis'
 - When internal features clearly indicate death (dark/condensed nucleus, granular/indistinct cytoplasm)
 
-## Instructions
+1. Check for structural integrity: Is there an intact cell membrane or defined boundary?
+2. Check for metabolic activity: Is there bright cytoplasm, distinct organelles, or refractile structures?
+3. Decision logic (Consensus of Evidence):
+   - **Predict DEAD (0) ONLY if there is a CONSENSUS of strong death indicators**:
+     - (Broken/absent boundaries) AND (dark/condensed nucleus) AND (granular/indistinct cytoplasm) OR
+     - (Intact boundaries) AND (dark/condensed nucleus) AND (granular/indistinct cytoplasm) AND (loss of refractile structures OR membrane blebbing/rupture).
+     - **Do NOT predict DEAD** based solely on 'dark nucleus' or 'granular cytoplasm' unless supported by additional signs (e.g., membrane issues, loss of refractility).
+   - **Predict ALIVE (1) ONLY if there is a CONSENSUS of strong life indicators**:
+     - (Intact boundaries) AND (bright/refractile cytoplasm) AND (distinct organelles) AND (no signs of membrane rupture or extreme granularity).
+     - **Do NOT predict ALIVE** based solely on 'bright cytoplasm' or 'visible organelles' if there are conflicting signs (e.g., dark nucleus, granular cytoplasm, membrane issues).
+   - **Ambiguous cases**: If only one or two features are present (e.g., 'dark nucleus' alone, or 'bright cytoplasm' alone), default to 'alive' unless there is strong corroborating evidence of death (e.g., granular cytoplasm + membrane issues).
+4. Prioritize the combination of features: 'bright refractile cytoplasm' + 'distinct organelles' = strong life signal; 'dark nucleus' + 'granular cytoplasm' + 'membrane issues' = strong death signal. Avoid relying on single features (e.g., 'dark nucleus' alone, 'bright cytoplasm' alone) as definitive indicators.
 1. Check for structural integrity: Is there an intact cell membrane or defined boundary?
 2. Check for metabolic activity: Is there bright cytoplasm, distinct organelles, or refractile structures?
 3. Decision logic:

```

## Iteration 4
- action: patch 'require_metabolic_evidence'
- val balanced accuracy: 0.643
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -12,7 +12,17 @@
 - When observation explicitly states 'no visible cell structure' or 'complete lysis'
 - When internal features clearly indicate death (dark/condensed nucleus, granular/indistinct cytoplasm)
 
-## Instructions
+1. Check for structural integrity: Is there an intact cell membrane or defined boundary?
+2. Check for metabolic activity: Is there bright cytoplasm, distinct organelles, or refractile structures?
+3. Decision logic:
+   - **Predict DEAD (0) ONLY if there is overwhelming evidence of death**:
+     - (Broken/absent boundaries) AND (dark/condensed nucleus) AND (granular/indistinct cytoplasm) AND (loss of refractile structures OR membrane blebbing/rupture).
+     - **Do NOT predict DEAD** based solely on 'dark nucleus' or 'granular cytoplasm' unless accompanied by structural collapse (broken boundaries) and loss of refractility.
+   - **Predict ALIVE (1) by default unless there is overwhelming evidence of death**:
+     - If boundaries are intact AND cytoplasm is bright/active OR organelles are visible → PREDICT ALIVE (1).
+     - **Do NOT predict ALIVE** based solely on 'bright cytoplasm' or 'visible organelles' if there is clear structural collapse (broken boundaries) AND loss of refractility.
+     - **Ambiguous cases**: If only one or two features are present (e.g., 'dark nucleus' alone, or 'bright cytoplasm' alone), default to 'alive' unless there is strong corroborating evidence of death (e.g., granular cytoplasm + membrane issues + loss of refractility).
+4. Prioritize the combination of features: 'bright refractile cytoplasm' + 'distinct organelles' = strong life signal; 'dark nucleus' + 'granular cytoplasm' + 'no boundaries' + 'loss of refractility' = strong death signal. Avoid relying on single features (e.g., 'dark nucleus' alone, 'bright cytoplasm' alone) as definitive indicators. When in doubt, default to 'alive'.
 1. Check for structural integrity: Is there an intact cell membrane or defined boundary?
 2. Check for metabolic activity: Is there bright cytoplasm, distinct organelles, or refractile structures?
 3. Decision logic:

```

## Iteration 5
- action: patch 'require_metabolic_evidence'
- val balanced accuracy: 0.625
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -12,7 +12,17 @@
 - When observation explicitly states 'no visible cell structure' or 'complete lysis'
 - When internal features clearly indicate death (dark/condensed nucleus, granular/indistinct cytoplasm)
 
-## Instructions
+1. Check for structural integrity: Is there an intact cell membrane or defined boundary?
+2. Check for metabolic activity: Is there bright cytoplasm, distinct organelles, or refractile structures?
+3. Decision logic (Consensus Required):
+   - **Predict DEAD (0) ONLY if there is a CONSENSUS of strong death indicators**:
+     - (Broken/absent boundaries) AND (dark/condensed nucleus) AND (granular/indistinct cytoplasm) AND (loss of refractile structures OR membrane blebbing/rupture).
+     - **Do NOT predict DEAD** based solely on 'dark nucleus' or 'granular cytoplasm' unless accompanied by structural collapse (broken boundaries) and loss of refractility.
+   - **Predict ALIVE (1) ONLY if there is a CONSENSUS of strong life indicators**:
+     - (Intact boundaries) AND (bright/refractile cytoplasm) AND (distinct organelles) AND (no signs of membrane rupture or extreme granularity).
+     - **Do NOT predict ALIVE** based solely on 'bright cytoplasm' or 'visible organelles' if there are conflicting signs of death (e.g., dark nucleus, granular cytoplasm, loss of refractility).
+   - **Ambiguous cases**: If only one or two features are present (e.g., 'dark nucleus' alone, or 'bright cytoplasm' alone), default to 'alive' unless there is strong corroborating evidence of death (e.g., granular cytoplasm + membrane issues + loss of refractility).
+4. Prioritize the combination of features: 'bright refractile cytoplasm' + 'distinct organelles' = strong life signal; 'dark nucleus' + 'granular cytoplasm' + 'no boundaries' + 'loss of refractility' = strong death signal. Avoid relying on single features (e.g., 'dark nucleus' alone, 'bright cytoplasm' alone) as definitive indicators. When in doubt, require multiple strong indicators before predicting 'dead'.
 1. Check for structural integrity: Is there an intact cell membrane or defined boundary?
 2. Check for metabolic activity: Is there bright cytoplasm, distinct organelles, or refractile structures?
 3. Decision logic:

```

## Iteration 6
- action: patch 'require_metabolic_evidence'
- val balanced accuracy: 0.621
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -12,7 +12,17 @@
 - When observation explicitly states 'no visible cell structure' or 'complete lysis'
 - When internal features clearly indicate death (dark/condensed nucleus, granular/indistinct cytoplasm)
 
-## Instructions
+1. Check for structural integrity: Is there an intact cell membrane or defined boundary?
+2. Check for metabolic activity: Is there bright cytoplasm, distinct organelles, or refractile structures?
+3. Decision logic (Strict Consensus Required):
+   - **Predict DEAD (0) ONLY if there is a CONSENSUS of strong death indicators**:
+     - (Broken/absent boundaries) AND (dark/condensed nucleus) AND (granular/indistinct cytoplasm) AND (loss of refractile structures OR membrane blebbing/rupture).
+     - **CRITICAL**: Do NOT predict DEAD based solely on 'dark nucleus' or 'granular cytoplasm' unless accompanied by structural collapse (broken boundaries) and loss of refractility. These features are unreliable indicators in this dataset.
+   - **Predict ALIVE (1) ONLY if there is a CONSENSUS of strong life indicators**:
+     - (Intact boundaries) AND (bright/refractile cytoplasm) AND (distinct organelles) AND (no signs of membrane rupture or extreme granularity).
+     - **CRITICAL**: Do NOT predict ALIVE based solely on 'bright cytoplasm' or 'visible organelles' if there are ANY signs of death (even if not explicitly mentioned in the observation). The agent must be cautious about over-trusting 'bright cytoplasm' + 'organelles' when the ground truth is dead.
+   - **Ambiguous cases**: If only one or two features are present (e.g., 'dark nucleus' alone, or 'bright cytoplasm' alone), default to 'alive' unless there is strong corroborating evidence of death (e.g., granular cytoplasm + membrane issues + loss of refractility).
+4. Prioritize the combination of features: 'bright refractile cytoplasm' + 'distinct organelles' = strong life signal; 'dark nucleus' + 'granular cytoplasm' + 'no boundaries' + 'loss of refractility' = strong death signal. Avoid relying on single features (e.g., 'dark nucleus' alone, 'bright cytoplasm' alone) as definitive indicators. When in doubt, require multiple strong indicators before predicting 'dead'. Default to 'alive' if there is no clear consensus of death indicators.
 1. Check for structural integrity: Is there an intact cell membrane or defined boundary?
 2. Check for metabolic activity: Is there bright cytoplasm, distinct organelles, or refractile structures?
 3. Decision logic:

```

## Iteration 7
- action: patch 'require_metabolic_evidence'
- val balanced accuracy: 0.662
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -19,4 +19,5 @@
    - If boundaries are intact BUT cytoplasm is dark/indistinct/granular OR nucleus is dark/condensed → PREDICT DEAD (0)
    - If boundaries are intact AND cytoplasm is bright/active OR organelles are visible → PREDICT ALIVE (1)
    - If boundaries are broken/absent → PREDICT DEAD (0)
-4. Prioritize internal texture over boundary continuity when determining viability+4. Prioritize internal texture over boundary continuity when determining viability
+5. **CRITICAL CONSTRAINTS**: 'Dark condensed nucleus' and 'granular indistinct cytoplasm' are **UNRELIABLE** death indicators in this dataset. Do NOT predict DEAD based on them alone. They only indicate death if accompanied by 'broken/absent boundaries' OR 'loss of refractile structures' OR 'membrane blebbing/rupture'. 'Bright refractile cytoplasm' and 'visible organelles' are **UNRELIABLE** life indicators in this dataset. Do NOT predict ALIVE based on them alone. They only indicate life if accompanied by 'intact boundaries' AND 'no signs of death' (e.g., no dark nucleus, no granular cytoplasm, no membrane issues). If only one or two features are present (e.g., 'dark nucleus' alone, or 'bright cytoplasm' alone), default to 'alive' unless there is strong corroborating evidence of death (e.g., granular cytoplasm + broken boundaries).

```
