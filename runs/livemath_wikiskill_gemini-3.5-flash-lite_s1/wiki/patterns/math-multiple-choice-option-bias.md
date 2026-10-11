# Math Multiple Choice Option Bias

- **Problem:** When answering difficult graduate-level mathematics questions with five options where (E) is often "One of the remaining options is correct, but a stronger result can be proven" or similar catch-alls, the agent disproportionately guesses (A) or (C).
- **Root Cause:** Faced with highly technical and unfamiliar advanced theorems (e.g., quantum $K$-theory, nonlinear Dirac equations, or log Calabi-Yau geometry), the agent experiences uncertainty and selects the first plausible-looking explicit formula rather than rigorously proving whether a stronger statement (option E) is achievable.
- **Fix:** Treat option (E) (or similar "stronger statement / none of the above" choices) as a serious candidate when dealing with cutting-edge research-level statements, and do not default to selecting explicit formulas (A-D) without absolute proof of their completeness.
