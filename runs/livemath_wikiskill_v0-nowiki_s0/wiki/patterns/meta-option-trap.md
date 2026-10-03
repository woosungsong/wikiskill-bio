# Meta-Option Trap in Advanced Mathematical Questions

## Description
When facing complex graduate-level mathematics questions containing meta-options such as "One of the remaining options is correct, but a stronger result can be proven" (e.g., Option D or E), the agent frequently selects the meta-option under the assumption of hidden rigorous extensions.

## Root Cause
The agent overinterprets specialized hypotheses (e.g., specific level conditions on modular forms) as indicators of deep, non-standard theorems where standard options are insufficient, leading to false positives for the meta-option.

## Evidence
- Iteration 4/5, Task train_006: Selected exact formula (C) incorrectly (ground truth A).
- Iteration 4/5, Task train_030: Selected meta-option (D) incorrectly (ground truth D).

## Fix
Do not default to meta-options unless there is explicit textual evidence in standard literature that the available explicit choices are strictly weaker or flawed. Prioritize concrete mathematical statements over meta-choices.