# Skill Impact Tracker

## Iteration 0
- action: create 'cell_viability_structural_integrity_check'
- val balanced accuracy: 0.621
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,20 @@
+### cell_viability_structural_integrity_check/SKILL.md
+---
+name: cell_viability_structural_integrity_check
+description: Evaluates bright-field microscopy patches for true cell viability by verifying structural integrity and metabolic indicators, distinguishing viable cells from debris, artifacts, or non-canonical shapes.
+
+## When to Apply
+- Predicting 'Alive' (1) but observing ambiguous structures (debris, fragments, single dark bodies, shrunken cells) that could be artifacts or dead cells.
+- Predicting 'Dead' (0) but observing potential viable cells with non-canonical shapes, shadows, or localized dark regions.
+- When the agent relies solely on 'bright refractile bodies' or 'distinct boundaries' without confirming internal complexity or population integrity.
+
+## When NOT to Apply
+- When clear, abundant populations of healthy, organized cells are visible with no ambiguity.
+- When the patch is entirely empty, featureless, or contains only confirmed debris with no viable cell candidates.
+
+## Instructions
+1. **Verify Population Integrity**: Confirm presence of multiple distinct, organized cells. A single structure or amorphous mass is insufficient for 'Alive'.
+2. **Check Internal Complexity**: Look for evidence of internal structure beyond boundaries (e.g., cytoplasmic texture, organelles, granular cytoplasm). Simple boundaries without internal detail may indicate dead cells or artifacts.
+3. **Distinguish Artifacts from Cells**: Differentiate between 'dark irregular bodies' (could be shadows/debris) and 'shrunken cells' (could be viable in specific stages). If the overall patch shows organized structure, do not flag as 'Dead' solely based on local dark regions.
+4. **Require Metabolic Indicators**: Bright refractility alone is not enough; look for texture/contrast consistent with active metabolism. If structures are 'featureless' or 'homogeneous', lean towards 'Dead' unless other strong evidence exists.
+5. **Final Decision**: Only predict 'Alive' if multiple cells show clear organization, internal complexity, and no global signs of disintegration. Otherwise, predict 'Dead' or 'Ambiguous' (if supported by other logic).
```

## Iteration 1
- action: patch 'cell_viability_structural_integrity_check'
- val balanced accuracy: 0.606
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -17,4 +17,7 @@
 2. **Check Internal Complexity**: Look for evidence of internal structure beyond boundaries (e.g., cytoplasmic texture, organelles, granular cytoplasm). Simple boundaries without internal detail may indicate dead cells or artifacts.
 3. **Distinguish Artifacts from Cells**: Differentiate between 'dark irregular bodies' (could be shadows/debris) and 'shrunken cells' (could be viable in specific stages). If the overall patch shows organized structure, do not flag as 'Dead' solely based on local dark regions.
 4. **Require Metabolic Indicators**: Bright refractility alone is not enough; look for texture/contrast consistent with active metabolism. If structures are 'featureless' or 'homogeneous', lean towards 'Dead' unless other strong evidence exists.
-5. **Final Decision**: Only predict 'Alive' if multiple cells show clear organization, internal complexity, and no global signs of disintegration. Otherwise, predict 'Dead' or 'Ambiguous' (if supported by other logic).+5. **Final Decision**: Only predict 'Alive' if multiple cells show clear organization, internal complexity, and no global signs of disintegration. Otherwise, predict 'Dead' or 'Ambiguous' (if supported by other logic).
+6. **Explicit Structural Continuity Check**: Before concluding 'Alive', the agent must explicitly confirm that observed structures exhibit **continuous, unbroken boundaries** and **organized spatial arrangement** (e.g., clustering, alignment). Fragmented, scattered, or amorphous structures, even with internal texture, should be flagged as potential artifacts or dead cells unless population context strongly supports otherwise.
+7. **Metabolic Context Verification**: The agent must distinguish between 'texture' and 'metabolic contrast'. Granular cytoplasm or refractile bodies alone are insufficient if they lack **organized distribution** or **population-level consistency**. If texture is present but structures are isolated, fragmented, or lack clear metabolic context (e.g., no organelle-like organization), default to 'Dead' or 'Ambiguous'.
+8. **Default to Dead on Ambiguity**: If the agent cannot confirm **all three** conditions (Population Context, Metabolic Contrast, Structural Continuity) with high confidence, the prediction must default to 'Dead' (0) rather than 'Alive' (1).

```

## Iteration 2
- action: patch 'cell_viability_structural_integrity_check'
- val balanced accuracy: 0.584
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -3,7 +3,10 @@
 name: cell_viability_structural_integrity_check
 description: Evaluates bright-field microscopy patches for true cell viability by verifying structural integrity and metabolic indicators, distinguishing viable cells from debris, artifacts, or non-canonical shapes.
 
-## When to Apply
+- Predicting 'Alive' (1) but observing ambiguous structures (debris, fragments, single dark bodies, shrunken cells) that could be artifacts or dead cells.
+- Predicting 'Dead' (0) but observing potential viable cells with non-canonical shapes, shadows, or localized dark regions.
+- When the agent relies solely on 'bright refractile bodies' or 'distinct boundaries' without confirming internal complexity or population integrity.
+- **Crucial**: When observing 'distinct bodies' or 'refractile inclusions', explicitly verify if they represent metabolic activity (granular cytoplasm, organelles) vs. mere refractile artifacts that can exist in dead cells.
 - Predicting 'Alive' (1) but observing ambiguous structures (debris, fragments, single dark bodies, shrunken cells) that could be artifacts or dead cells.
 - Predicting 'Dead' (0) but observing potential viable cells with non-canonical shapes, shadows, or localized dark regions.
 - When the agent relies solely on 'bright refractile bodies' or 'distinct boundaries' without confirming internal complexity or population integrity.
@@ -12,7 +15,11 @@
 - When clear, abundant populations of healthy, organized cells are visible with no ambiguity.
 - When the patch is entirely empty, featureless, or contains only confirmed debris with no viable cell candidates.
 
-## Instructions
+1. **Verify Population Context**: Confirm presence of multiple distinct, organized cells OR a single entity with clear population markers. A single structure or amorphous mass is insufficient for 'Alive' unless it shows clear signs of viability.
+2. **Check Internal Complexity**: Look for evidence of internal structure beyond boundaries (e.g., cytoplasmic texture, organelles, granular cytoplasm). **Distinguish metabolic texture from refractile inclusions**: Simple boundaries without internal detail may indicate dead cells or artifacts. Refractile bodies alone (even with a membrane) are not sufficient evidence of life.
+3. **Distinguish Artifacts from Cells**: Differentiate between 'dark irregular bodies' (could be shadows/debris) and 'shrunken cells' (could be viable in specific stages). If the overall patch shows organized structure, do not flag as 'Dead' solely based on local dark regions.
+4. **Require Metabolic Indicators**: Bright refractility alone is not enough; look for texture/contrast consistent with active metabolism (granular cytoplasm, organelles). If structures are 'featureless' or 'homogeneous', lean towards 'Dead' unless other strong evidence exists.
+5. **Final Decision**: Only predict 'Alive' if multiple cells show clear organization, internal complexity, and no global signs of disintegration. Otherwise, predict 'Dead'. If structures are distinct but lack metabolic contrast (e.g., only refractile bodies), default to 'Dead'.
 1. **Verify Population Integrity**: Confirm presence of multiple distinct, organized cells. A single structure or amorphous mass is insufficient for 'Alive'.
 2. **Check Internal Complexity**: Look for evidence of internal structure beyond boundaries (e.g., cytoplasmic texture, organelles, granular cytoplasm). Simple boundaries without internal detail may indicate dead cells or artifacts.
 3. **Distinguish Artifacts from Cells**: Differentiate between 'dark irregular bodies' (could be shadows/debris) and 'shrunken cells' (could be viable in specific stages). If the overall patch shows organized structure, do not flag as 'Dead' solely based on local dark regions.

```

## Iteration 3
- action: patch 'cell_viability_structural_integrity_check'
- val balanced accuracy: 0.584
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -4,6 +4,10 @@
 description: Evaluates bright-field microscopy patches for true cell viability by verifying structural integrity and metabolic indicators, distinguishing viable cells from debris, artifacts, or non-canonical shapes.
 
 ## When to Apply
+- Predicting 'Alive' (1) but observing ambiguous structures (debris, fragments, single dark bodies, shrunken cells) that could be artifacts or dead cells.
+- Predicting 'Dead' (0) but observing potential viable cells with non-canonical shapes, shadows, or localized dark regions.
+- When the agent relies solely on 'bright refractile bodies' or 'distinct boundaries' without confirming internal complexity or population integrity.
+- **CRITICAL**: When the agent observes 'distinct bodies' or 'texture' but the overall context suggests necrosis, fragmentation, or lack of population diversity. The agent must explicitly verify **structural continuity** (intact, continuous, organized boundaries) before concluding 'Alive'. If structures are 'fragmented', 'scattered', or 'homogenized', default to 'Dead' even if texture is present.
 - Predicting 'Alive' (1) but observing ambiguous structures (debris, fragments, single dark bodies, shrunken cells) that could be artifacts or dead cells.
 - Predicting 'Dead' (0) but observing potential viable cells with non-canonical shapes, shadows, or localized dark regions.
 - When the agent relies solely on 'bright refractile bodies' or 'distinct boundaries' without confirming internal complexity or population integrity.
@@ -17,4 +21,7 @@
 2. **Check Internal Complexity**: Look for evidence of internal structure beyond boundaries (e.g., cytoplasmic texture, organelles, granular cytoplasm). Simple boundaries without internal detail may indicate dead cells or artifacts.
 3. **Distinguish Artifacts from Cells**: Differentiate between 'dark irregular bodies' (could be shadows/debris) and 'shrunken cells' (could be viable in specific stages). If the overall patch shows organized structure, do not flag as 'Dead' solely based on local dark regions.
 4. **Require Metabolic Indicators**: Bright refractility alone is not enough; look for texture/contrast consistent with active metabolism. If structures are 'featureless' or 'homogeneous', lean towards 'Dead' unless other strong evidence exists.
-5. **Final Decision**: Only predict 'Alive' if multiple cells show clear organization, internal complexity, and no global signs of disintegration. Otherwise, predict 'Dead' or 'Ambiguous' (if supported by other logic).+5. **Final Decision**: Only predict 'Alive' if multiple cells show clear organization, internal complexity, and no global signs of disintegration. Otherwise, predict 'Dead' or 'Ambiguous' (if supported by other logic).
+6. **Explicit Structural Continuity Check**: Before concluding 'Alive', the agent must explicitly state: 'These structures are distinct, but are they metabolically active?' If the agent observes 'distinct bodies' or 'texture' but the arrangement is 'fragmented', 'scattered', or 'homogenized', or if the structures lack 'continuous cell membranes', the prediction must default to 'Dead'. The presence of texture alone is insufficient if the overall structure is disorganized or amorphous.
+
+7. **Nuanced Population Integrity**: Do not require 'multiple distinct, organized cells' as a strict prerequisite. A single entity with clear metabolic contrast and structural continuity may be 'Alive'. However, if the 'population' consists of 'amorphous' regions, 'dark irregular bodies' without clear boundaries, or 'homogeneous' textures, default to 'Dead' unless other strong evidence exists.

```

## Iteration 4
- action: patch 'cell_viability_structural_integrity_check'
- val balanced accuracy: 0.632
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -12,7 +12,11 @@
 - When clear, abundant populations of healthy, organized cells are visible with no ambiguity.
 - When the patch is entirely empty, featureless, or contains only confirmed debris with no viable cell candidates.
 
-## Instructions
+1. **Verify Population Integrity**: Confirm presence of multiple distinct, organized cells. A single structure or amorphous mass is insufficient for 'Alive' unless it shows clear population markers (e.g., distinct boundaries, internal complexity).
+2. **Check Internal Complexity**: Look for evidence of internal structure beyond boundaries (e.g., cytoplasmic texture, organelles, granular cytoplasm). **Crucially**: Distinguish between 'no texture' and 'texture obscured by noise'. If structures are 'featureless' or 'homogeneous', do NOT automatically lean towards 'Dead' unless there is also a lack of structural continuity or population context. Viable cells can appear amorphous in certain focal planes.
+3. **Distinguish Artifacts from Cells**: Differentiate between 'dark irregular bodies' (could be shadows/debris) and 'shrunken cells' (could be viable in specific stages). If the overall patch shows organized structure, do not flag as 'Dead' solely based on local dark regions.
+4. **Require Metabolic Indicators**: Bright refractility alone is not enough; look for texture/contrast consistent with active metabolism. **However**, if 'texture' is present but the structures lack clear metabolic context (e.g., refractile bodies in a dead cell), do not assume viability. **Explicitly verify**: 'Are these structures metabolically active?' before concluding 'Alive'. If ambiguous, default to 'Dead' unless other strong evidence exists.
+5. **Final Decision**: Only predict 'Alive' if multiple cells show clear organization, internal complexity, and no global signs of disintegration. Otherwise, predict 'Dead'. If the agent observes distinct structures but is unsure about metabolic activity, it must explicitly state: 'These structures are distinct, but are they metabolically active?' before concluding 'Alive'. If this question cannot be answered affirmatively, default to 'Dead'.
 1. **Verify Population Integrity**: Confirm presence of multiple distinct, organized cells. A single structure or amorphous mass is insufficient for 'Alive'.
 2. **Check Internal Complexity**: Look for evidence of internal structure beyond boundaries (e.g., cytoplasmic texture, organelles, granular cytoplasm). Simple boundaries without internal detail may indicate dead cells or artifacts.
 3. **Distinguish Artifacts from Cells**: Differentiate between 'dark irregular bodies' (could be shadows/debris) and 'shrunken cells' (could be viable in specific stages). If the overall patch shows organized structure, do not flag as 'Dead' solely based on local dark regions.

```

## Iteration 5
- action: patch 'cell_viability_structural_integrity_check'
- val balanced accuracy: 0.562
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -7,8 +7,15 @@
 - Predicting 'Alive' (1) but observing ambiguous structures (debris, fragments, single dark bodies, shrunken cells) that could be artifacts or dead cells.
 - Predicting 'Dead' (0) but observing potential viable cells with non-canonical shapes, shadows, or localized dark regions.
 - When the agent relies solely on 'bright refractile bodies' or 'distinct boundaries' without confirming internal complexity or population integrity.
+- **CRITICAL**: When the agent observes 'texture' or 'granular cytoplasm' but cannot confirm if it implies metabolic activity (e.g., distinguishing dead cells with refractile inclusions from alive cells with organelles).
+- Predicting 'Alive' (1) but observing ambiguous structures (debris, fragments, single dark bodies, shrunken cells) that could be artifacts or dead cells.
+- Predicting 'Dead' (0) but observing potential viable cells with non-canonical shapes, shadows, or localized dark regions.
+- When the agent relies solely on 'bright refractile bodies' or 'distinct boundaries' without confirming internal complexity or population integrity.
 
 ## When NOT to Apply
+- When clear, abundant populations of healthy, organized cells are visible with no ambiguity.
+- When the patch is entirely empty, featureless, or contains only confirmed debris with no viable cell candidates.
+- **CRITICAL**: When the agent observes 'amorphous' or 'featureless' regions that could be viable cells in specific focal planes (do not default to Dead solely based on lack of obvious texture).
 - When clear, abundant populations of healthy, organized cells are visible with no ambiguity.
 - When the patch is entirely empty, featureless, or contains only confirmed debris with no viable cell candidates.
 
@@ -21,4 +28,7 @@
 2. **Check Internal Complexity**: Look for evidence of internal structure beyond boundaries (e.g., cytoplasmic texture, organelles, granular cytoplasm). Simple boundaries without internal detail may indicate dead cells or artifacts.
 3. **Distinguish Artifacts from Cells**: Differentiate between 'dark irregular bodies' (could be shadows/debris) and 'shrunken cells' (could be viable in specific stages). If the overall patch shows organized structure, do not flag as 'Dead' solely based on local dark regions.
 4. **Require Metabolic Indicators**: Bright refractility alone is not enough; look for texture/contrast consistent with active metabolism. If structures are 'featureless' or 'homogeneous', lean towards 'Dead' unless other strong evidence exists.
-5. **Final Decision**: Only predict 'Alive' if multiple cells show clear organization, internal complexity, and no global signs of disintegration. Otherwise, predict 'Dead' or 'Ambiguous' (if supported by other logic).+5. **Final Decision**: Only predict 'Alive' if multiple cells show clear organization, internal complexity, and no global signs of disintegration. Otherwise, predict 'Dead' or 'Ambiguous' (if supported by other logic).
+2. **Verify Metabolic Context**: Texture alone is insufficient. Look for evidence of metabolic activity (e.g., granular cytoplasm, organelles, refractile bodies with contrast). **Crucially**: Distinguish between 'texture' (structural feature) and 'metabolic texture' (implies life). If texture is present but context is ambiguous (e.g., could be debris or dead cell inclusions), do NOT conclude 'Alive'. Default to 'Dead' unless other strong evidence exists.
+3. **Verify Structural Continuity**: Confirm intact boundaries without signs of disintegration, fusion, or amorphous aggregation. Fragmented or scattered structures, even with texture, indicate 'Dead' or 'Ambiguous'.
+4. **Final Decision**: Only predict 'Alive' if multiple cells show clear organization, metabolic context, and structural continuity. Otherwise, predict 'Dead'. If the agent observes distinct structures but is unsure about metabolic activity, it must explicitly state: 'These structures are distinct, but are they metabolically active?' before concluding 'Alive'. If this question cannot be answered affirmatively, default to 'Dead'.

```

## Iteration 6
- action: patch 'cell_viability_structural_integrity_check'
- val balanced accuracy: 0.644
- decision: **ACCEPTED**
- diff:
```diff
--- before
+++ after
@@ -1,7 +1,7 @@
 ### cell_viability_structural_integrity_check/SKILL.md
 ---
 name: cell_viability_structural_integrity_check
-description: Evaluates bright-field microscopy patches for true cell viability by verifying structural integrity and metabolic indicators, distinguishing viable cells from debris, artifacts, or non-canonical shapes.
+Evaluates bright-field microscopy patches for true cell viability by verifying structural continuity and metabolic contrast, distinguishing viable cells from debris, artifacts, or non-canonical shapes. Requires explicit confirmation of metabolic activity, not just morphological distinctness.: Evaluates bright-field microscopy patches for true cell viability by verifying structural integrity and metabolic indicators, distinguishing viable cells from debris, artifacts, or non-canonical shapes.
 
 ## When to Apply
 - Predicting 'Alive' (1) but observing ambiguous structures (debris, fragments, single dark bodies, shrunken cells) that could be artifacts or dead cells.
@@ -21,4 +21,14 @@
 2. **Check Internal Complexity**: Look for evidence of internal structure beyond boundaries (e.g., cytoplasmic texture, organelles, granular cytoplasm). Simple boundaries without internal detail may indicate dead cells or artifacts.
 3. **Distinguish Artifacts from Cells**: Differentiate between 'dark irregular bodies' (could be shadows/debris) and 'shrunken cells' (could be viable in specific stages). If the overall patch shows organized structure, do not flag as 'Dead' solely based on local dark regions.
 4. **Require Metabolic Indicators**: Bright refractility alone is not enough; look for texture/contrast consistent with active metabolism. If structures are 'featureless' or 'homogeneous', lean towards 'Dead' unless other strong evidence exists.
-5. **Final Decision**: Only predict 'Alive' if multiple cells show clear organization, internal complexity, and no global signs of disintegration. Otherwise, predict 'Dead' or 'Ambiguous' (if supported by other logic).+5. **Final Decision**: Only predict 'Alive' if multiple cells show clear organization, internal complexity, and no global signs of disintegration. Otherwise, predict 'Dead' or 'Ambiguous' (if supported by other logic).
+- Predicting 'Alive' (1) but observing ambiguous structures (debris, fragments, single dark bodies, shrunken cells) that could be artifacts or dead cells.
+- Predicting 'Dead' (0) but observing potential viable cells with non-canonical shapes, shadows, or localized dark regions.
+- When the agent relies solely on 'bright refractile bodies' or 'distinct boundaries' without confirming internal complexity or population integrity.
+- When clear, abundant populations of healthy, organized cells are visible with no ambiguity.
+- When the patch is entirely empty, featureless, or contains only confirmed debris with no viable cell candidates.
+1. **Verify Population Context**: Confirm presence of multiple distinct, organized cells OR a single entity with clear population markers. A single structure or amorphous mass is insufficient for 'Alive' unless it shows clear population markers.
+2. **Check Structural Continuity**: Look for evidence of intact boundaries without signs of disintegration, fusion, or amorphous aggregation. Simple boundaries without internal detail may indicate dead cells or artifacts.
+3. **Distinguish Metabolic vs. Structural Texture**: Differentiate between 'metabolic texture' (granular cytoplasm, organelles, active contrast) and 'structural texture' (refractile bodies, dark inclusions, homogeneous regions that lack metabolic contrast). **Crucially**: Distinguish between 'no texture' and 'texture obscured by noise'. If structures are 'featureless' or 'homogeneous', do NOT automatically lean towards 'Dead' unless there is also a lack of structural continuity or population context. Viable cells can appear amorphous in certain focal planes.
+4. **Require Metabolic Indicators**: Bright refractility alone is not enough; look for texture/contrast consistent with active metabolism. If structures are 'distinct' but lack clear metabolic context (e.g., refractile bodies in a dead cell), do not assume viability. **Explicitly verify**: 'Are these structures metabolically active?' before concluding 'Alive'. If this question cannot be answered affirmatively, default to 'Dead'.
+5. **Final Decision**: Only predict 'Alive' if multiple cells show clear organization, internal complexity, and no global signs of disintegration. Otherwise, predict 'Dead'. If the agent observes distinct structures but is unsure about metabolic activity, it must explicitly state: 'These structures are distinct, but are they metabolically active?' before concluding 'Alive'. If this question cannot be answered affirmatively, default to 'Dead'.

```

## Iteration 7
- action: patch 'cell_viability_structural_integrity_check'
- val balanced accuracy: 0.585
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -32,3 +32,5 @@
 3. **Distinguish Metabolic vs. Structural Texture**: Differentiate between 'metabolic texture' (granular cytoplasm, organelles, active contrast) and 'structural texture' (refractile bodies, dark inclusions, homogeneous regions that lack metabolic contrast). **Crucially**: Distinguish between 'no texture' and 'texture obscured by noise'. If structures are 'featureless' or 'homogeneous', do NOT automatically lean towards 'Dead' unless there is also a lack of structural continuity or population context. Viable cells can appear amorphous in certain focal planes.
 4. **Require Metabolic Indicators**: Bright refractility alone is not enough; look for texture/contrast consistent with active metabolism. If structures are 'distinct' but lack clear metabolic context (e.g., refractile bodies in a dead cell), do not assume viability. **Explicitly verify**: 'Are these structures metabolically active?' before concluding 'Alive'. If this question cannot be answered affirmatively, default to 'Dead'.
 5. **Final Decision**: Only predict 'Alive' if multiple cells show clear organization, internal complexity, and no global signs of disintegration. Otherwise, predict 'Dead'. If the agent observes distinct structures but is unsure about metabolic activity, it must explicitly state: 'These structures are distinct, but are they metabolically active?' before concluding 'Alive'. If this question cannot be answered affirmatively, default to 'Dead'.
+- When the agent observes 'amorphous' or 'featureless' structures but there is *any* evidence of structural continuity or population context (e.g., multiple distinct boundaries, organized arrangement). **Crucial**: Do NOT default to 'Dead' in this case. Viable cells can appear amorphous in certain focal planes. Only default to 'Dead' if there is clear evidence of disintegration, fusion, or lack of structural continuity.
+- When the agent observes 'granular texture', 'refractile bodies', or 'non-canonical shapes' but cannot explicitly verify metabolic activity. **Crucial**: Do NOT default to 'Alive' in this case. These features can appear in dead cells (e.g., shrunken, folded dead cells, debris). Only default to 'Alive' if the agent can explicitly state: 'These structures are distinct, and they are metabolically active.' If this verification cannot be performed, default to 'Dead'.

```
