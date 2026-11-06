# PURPOSE: strongest_statement_meta_bias_handler

## Origin
Created to counteract the persistent failure mode where the agent selects explicit formulas or intermediate bounds (often option A) instead of the correct meta-option '(B) One of the remaining options is correct, but a stronger result can be proven' or maximal generality statements in advanced graduate-level mathematics questions.

## Patterns Addressed
- strong-statement-meta-bias

## Evolution History
- Initial creation based on analysis of failed training traces train_003, train_020, train_026, and train_031.