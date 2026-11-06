# Strongest Statement Meta-Bias

## Description
When questions present multiple plausible-looking technical statements (often labeled A through E) where one option claims a stronger, broader, or more precise result than the others, agents frequently default to picking intermediate or weaker options (such as A, B, or C) due to caution, or conversely fail when the extreme/maximal option is a distractor.

## Root Cause
In advanced mathematical benchmarks, questions are often constructed so that the "strongest" logically valid theorem (often incorporating exact constants, optimal exponents, or full generality) is the correct answer. When agents lack full derivations for specialized graduate-level research topics, they tend to guess middle-tier options or misidentify which option corresponds to the most complete theorem.

## Evidence
- Iteration 0, Task train_011: Agent predicted C, ground truth D.
- Iteration 0, Task train_006: Agent predicted C, ground truth A.
- Iteration 0, Task train_015: Agent predicted A, ground truth E.
- Iteration 0, Task train_008: Agent predicted B, ground truth C.

## Concrete Fixes
- Rigorously check whether auxiliary parameters, exact constants, or stronger hypotheses are proven in modern literature before selecting an intermediate bounds option.
- Pay close attention to whether "One of the remaining options is correct, but a stronger result can be proven" (typically option A) is the intended answer when precise optimality is at stake.

- Iteration 1, Task train_032: Agent predicted C, ground truth B.
- Iteration 1, Task train_022: Agent predicted D, ground truth B.
- Iteration 1, Task train_014: Agent predicted C, ground truth A.

- Iteration 2, Task train_032: Agent predicted C, ground truth B.
- Iteration 2, Task train_002: Agent predicted A, ground truth D.
- Iteration 2, Task train_025: Agent predicted C, ground truth A.
- Iteration 2, Task train_016: Agent predicted C, ground truth E.

- Iteration 3, Task train_003: Agent predicted A, ground_truth=B.
- Iteration 3, Task train_031: Agent predicted A, ground_truth=B.
- Iteration 3, Task train_026: Agent predicted D, ground_truth=E.
- Iteration 3, Task train_020: Agent predicted A, ground_truth=B.

- Iteration 4, Task train_026: Agent predicted A, ground_truth=E.
- Iteration 4, Task train_015: Agent predicted A, ground_truth=E.
- Iteration 4, Task train_024: Agent predicted D, ground_truth=E.
- Iteration 4, Task train_025: Agent predicted C, ground_truth=A.
- Iteration 4, Task train_027: Agent predicted E, ground_truth=A.

- Iteration 5, Task train_016: Agent predicted B, ground_truth=E.
- Iteration 5, Task train_025: Agent predicted C, ground_truth=A.
- Iteration 5, Task train_018: Agent predicted C, ground_truth=B.
- Iteration 5, Task train_003: Agent predicted C, ground_truth=B.
- Iteration 5, Task train_024: Agent predicted D, ground_truth=E.

- Iteration 6, Task train_008: Agent predicted B, ground_truth=C.
- Iteration 6, Task train_012: Agent predicted D, ground_truth=A.
- Iteration 6, Task train_031: Agent predicted A, ground_truth=B.
- Iteration 6, Task train_016: Agent predicted C, ground_truth=E.
- Iteration 6, Task train_017: Agent predicted B, ground_truth=A.
