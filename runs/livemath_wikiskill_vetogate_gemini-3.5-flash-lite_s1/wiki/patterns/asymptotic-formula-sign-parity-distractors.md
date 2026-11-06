# Asymptotic Formula and Number Theory Sign/Parity Distractors

## Description
In advanced number theory and modular forms multiple-choice questions (e.g., involving Fourier coefficients of newforms, products of Dirichlet series, or asymptotic sums with trigonometric terms), distractors are frequently crafted by altering signs (e.g., $(-1)^{(n-1)/2}$ vs. all positive terms), parity restrictions, or exact constant factors (positive vs. nonzero real).

## Root Cause
The agent often performs partial symbolic manipulation or asymptotic expansion without rigorously verifying absolute convergence, signs of specific summation indices, or strict non-negativity constraints (such as $f/g > 0$ rather than $f/g 
eq 0$). Consequently, plausible-looking formulas that differ only by a sign or parity condition trap the agent.

## Evidence
- Task train_012 (FAIL, pred=D, true=A)
- Task train_030 (FAIL, pred=B, true=D)

## Fix
When evaluating asymptotic limits or equivalence conditions involving Fourier coefficients and infinite series:
1. Explicitly check whether individual terms can alternate in sign or if symmetry/positivity forces all terms to have the same sign.
2. Do not accept "nonzero real constant" when positivity ($>0$) is required by non-vanishing conditions of cusp form coefficients.
3. Verify if a "stronger result / catch-all" option is present when multiple specific formulas are given with slight sign variations.
