# Skill Impact Tracker

## Iteration 0
- action: create 'cell_viability_dead_indicators'
- val balanced accuracy: 0.579
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,24 @@
+### cell_viability_dead_indicators/SKILL.md
+---
+name: cell_viability_dead_indicators
+description: Explicitly identify signs of cell death in bright-field microscopy images.
+
+## When to Apply
+- When the agent predicts 'alive' (1) but the image shows subtle signs of death (pyknosis, fragmentation, membrane irregularity).
+- When the agent relies on generic structural presence (intact nucleus, defined boundaries) without specific viability markers.
+- When the ground truth is 'dead' (0) but the agent predicts 'alive' (1) based on generic structural integrity.
+
+## When NOT to Apply
+- When the image clearly shows lysis, complete structural collapse, or obvious cell death markers.
+- When the agent has already identified specific death markers (condensed nucleus, fragmented cytoplasm, irregular membrane).
+
+## Instructions
+1. **Do not default to 'alive' based on generic structural presence** (e.g., intact nucleus, defined boundaries, consistent texture).
+2. **Explicitly look for negative indicators of death**:
+   - Condensed or pyknotic nucleus (dark, shrunken, irregular shape).
+   - Fragmented cytoplasm or membrane (irregular boundaries, loss of continuity).
+   - Loss of internal contrast or texture degradation.
+   - Membrane rupture or lysis.
+3. **If no specific death markers are found**, default to 'dead' (0) rather than 'alive' (1).
+4. **If specific death markers are found**, predict 'dead' (0) regardless of generic structural presence.
+5. **Justify the prediction** by explicitly referencing the observed death markers or lack thereof.
```

## Iteration 1
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 2
- action: create 'cell_death_marker_detection'
- val balanced accuracy: 0.598
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,28 @@
+### cell_death_marker_detection/SKILL.md
+---
+name: cell_death_marker_detection
+description: Explicitly identify signs of cell death in bright-field microscopy images by looking for specific viability markers.
+
+## When to Apply
+- When the agent predicts 'alive' (1) but the image shows subtle signs of death (pyknosis, fragmentation, membrane irregularity).
+- When the agent relies on generic structural presence (intact nucleus, defined boundaries) without specific viability markers.
+- When the ground truth is 'dead' (0) but the agent predicts 'alive' (1) based on generic structural integrity.
+- When the agent observes 'bright, refractile nucleus' or 'intact cell membrane' but the cell is actually dead.
+
+## When NOT to Apply
+- When the image clearly shows lysis, complete structural collapse, or obvious cell death markers.
+- When the agent has already identified specific death markers (condensed nucleus, fragmented cytoplasm, irregular membrane).
+
+## Instructions
+1. **Do not default to 'alive' based on generic structural presence** (e.g., intact nucleus, defined boundaries, consistent texture).
+2. **Explicitly look for negative indicators of death**:
+   - Condensed or pyknotic nucleus (dark, shrunken, irregular shape).
+   - Fragmented cytoplasm or membrane (irregular boundaries, loss of continuity).
+   - Loss of internal contrast or texture degradation.
+   - Membrane rupture or lysis.
+3. **If no specific death markers are found**, default to 'dead' (0) rather than 'alive' (1).
+4. **If specific death markers are found**, predict 'dead' (0) regardless of generic structural presence.
+5. **Justify the prediction** by explicitly referencing the observed death markers or lack thereof.
+6. **CRITICAL DEFAULT RULE**: If you cannot confirm specific death markers (pyknosis, fragmentation, membrane rupture, loss of internal contrast), you MUST predict 'dead' (0). Do not default to 'alive' based on generic structural presence.
+7. **Explicitly state the absence of death markers** if the cell appears structurally intact but is dead (e.g., 'No pyknosis or fragmentation observed, but cell is dead based on ground truth').
+8. **Justify the prediction** by explicitly referencing the observed death markers OR the absence of expected viability markers.
```

## Iteration 3
- action: create 'strict_dead_default_rule'
- val balanced accuracy: 0.545
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,24 @@
+### strict_dead_default_rule/SKILL.md
+---
+name: strict_dead_default_rule
+description: Enforce a strict default to 'dead' when specific viability markers are absent.
+
+## When to Apply
+- When the agent predicts 'alive' (1) but observes only generic structural features (intact nucleus, defined boundaries) without specific death markers.
+- When the ground truth is 'dead' (0) but the agent relies on 'structural presence' priors.
+- When the image shows 'bright, refractile nucleus' or 'intact membrane' but the cell is actually dead.
+
+## When NOT to Apply
+- When the image clearly shows lysis, complete structural collapse, or obvious death markers (condensed nucleus, fragmentation).
+- When the agent has already identified specific death markers.
+
+## Instructions
+1. **DO NOT default to 'alive' based on generic structural presence** (e.g., intact nucleus, defined boundaries, consistent texture).
+2. **Explicitly require specific death markers** to classify as 'alive' (1):
+   - Condensed or pyknotic nucleus (dark, shrunken, irregular).
+   - Fragmented cytoplasm or membrane (irregular boundaries, loss of continuity).
+   - Loss of internal contrast or texture degradation.
+   - Membrane rupture or lysis.
+3. **CRITICAL DEFAULT RULE**: If NO specific death markers are found, **MUST predict 'dead' (0)**. Do not default to 'alive' based on generic structural integrity.
+4. **If specific death markers are found**, predict 'dead' (0) regardless of generic structural presence.
+5. **Justify the prediction** by explicitly referencing the observed death markers OR the absence of expected viability markers.
```

## Iteration 4
- action: create 'nucleus_cytoplasm_distinction'
- val balanced accuracy: 0.605
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,26 @@
+### nucleus_cytoplasm_distinction/SKILL.md
+---
+name: nucleus_cytoplasm_distinction
+description: Distinguish between subtle death signs (pyknosis, lysis) and generic structural features (condensed, granular) in bright-field microscopy images.
+
+## When to Apply
+- When the agent observes 'condensed' or 'granular' features but cannot confirm they are pathological (pyknotic, lytic).
+- When the agent observes 'dark' or 'irregular' features but cannot confirm they are death markers.
+- When the agent is uncertain about the distinction between 'condensed' and 'pyknotic' or 'granular' and 'lytic'.
+- When the ground truth is 'dead' (0) but the agent relies on generic structural presence (intact nucleus, defined boundaries) without specific death markers.
+
+## When NOT to Apply
+- When the image clearly shows lysis, complete structural collapse, or obvious cell death markers (condensed nucleus, fragmentation).
+- When the agent has already identified specific death markers (pyknotic nucleus, fragmented cytoplasm, irregular membrane).
+
+## Instructions
+1. **DO NOT default to 'alive' based on generic structural presence** (e.g., intact nucleus, defined boundaries, consistent texture).
+2. **Explicitly distinguish between 'condensed' and 'pyknotic' nuclei**:
+   - 'Condensed' nucleus: Dark, shrunken, irregular shape, but may still be viable.
+   - 'Pyknotic' nucleus: Hyperchromatic, extremely condensed, irregular shape, indicating cell death.
+3. **Explicitly distinguish between 'granular' and 'lytic' cytoplasm**:
+   - 'Granular' cytoplasm: Consistent granularity, typical of viable cells.
+   - 'Lytic' cytoplasm: Loss of internal contrast, texture degradation, indicating cell death.
+4. **If no specific death markers are found** (pyknosis, fragmentation, membrane rupture, loss of internal contrast), **default to 'alive' (1)** unless there is strong evidence of death.
+5. **If specific death markers are found** (pyknotic nucleus, fragmented cytoplasm, irregular membrane), **predict 'dead' (0)** regardless of generic structural presence.
+6. **Justify the prediction** by explicitly referencing the observed death markers or lack thereof, and distinguishing between 'condensed' and 'pyknotic' or 'granular' and 'lytic'.
```

## Iteration 5
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 6
- action: no_action ''
- val balanced accuracy: n/a
- decision: **no_change**
- diff:
```diff

```

## Iteration 7
- action: create 'strict_dead_default_rule'
- val balanced accuracy: 0.545
- decision: **REJECTED**
- diff:
```diff
--- before
+++ after
@@ -0,0 +1,24 @@
+### strict_dead_default_rule/SKILL.md
+---
+name: strict_dead_default_rule
+description: Enforce a strict default to 'dead' when specific viability markers are absent.
+
+## When to Apply
+- When the agent predicts 'alive' (1) but the image shows only generic structural features (intact nucleus, defined boundaries) without specific death markers.
+- When the ground truth is 'dead' (0) but the agent relies on 'structural presence' priors.
+- When the image shows 'bright, refractile nucleus' or 'intact membrane' but the cell is actually dead.
+
+## When NOT to Apply
+- When the image clearly shows lysis, complete structural collapse, or obvious death markers (condensed nucleus, fragmentation).
+- When the agent has already identified specific death markers (pyknotic nucleus, fragmented cytoplasm, irregular membrane).
+
+## Instructions
+1. **DO NOT default to 'alive' based on generic structural presence** (e.g., intact nucleus, defined boundaries, consistent texture).
+2. **Explicitly require specific death markers** to classify as 'alive' (1):
+   - Condensed or pyknotic nucleus (dark, shrunken, irregular shape indicating death).
+   - Fragmented cytoplasm or membrane (irregular boundaries, loss of continuity).
+   - Loss of internal contrast or texture degradation.
+   - Membrane rupture or lysis.
+3. **CRITICAL DEFAULT RULE**: If NO specific death markers are found, **MUST predict 'dead' (0)**. Do not default to 'alive' based on generic structural integrity.
+4. **If specific death markers are found**, predict 'dead' (0) regardless of generic structural presence.
+5. **Justify the prediction** by explicitly referencing the observed death markers OR the absence of expected viability markers.
```
