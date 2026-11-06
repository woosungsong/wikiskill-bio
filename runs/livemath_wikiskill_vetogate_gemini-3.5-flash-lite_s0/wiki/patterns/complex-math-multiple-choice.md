# Complex Advanced Mathematics Multiple-Choice Selection

## Description
Advanced mathematics questions in differential geometry, topological low-dimensional structures, and singular SPDEs often have subtle distinctions between options involving precise technical hypotheses (e.g. boundary conditions, domain of infimum/supremum, or equivalence relations).

## Root Cause
The LLM relies on high-level semantic matching of mathematical terms rather than rigorously checking the exact domain of quantifiers, function spaces, and specific indices (such as whether infimum is taken over $\Omega$ or $K$, or exact logical equivalences vs implications).

## Evidence
- Task train_018: Confused escaping sequence definition (Option C vs B/D).
- Task train_002: Missed exact Hölder exponent and compatibility condition formulation.
- Task train_014: Confused domain of infimum/supremum in uniform estimates (Option C vs A).

## Fix
Carefully parse every quantifier, set domain ($\Omega$ vs $K$), and logical connective in each option rather than accepting the option that matches the most keywords.

- Task train_025: Confused whether the converse condition ('every such divisor occurs') was part of the canonical description.
- Task train_020: Missed the full Wick renormalization terms and exact counterterm limits in singular SPDEs.
- Task train_030: Confused equivalence on Fourier coefficient sign conditions with full newform proportionality.
- Task train_026: Confused denominators $1-Q_p$ in quantum $K$-theory of symplectic flag manifolds.

- Task train_018: Failed to recognize the exact uniform neighborhood definition of geometrically infinite actions (Option B/C vs C).
- Task train_006: Confused exact two-sided exponential moment bounds with prefactor constants versus generic asymptotic statements.

- Task train_018: Failed to recognize the exact uniform neighborhood condition for escaping sequences in geometrically infinite actions (Option B/C vs C).
- Task train_025: Missed the exact explicit converse condition in the classification theorem for base sizes of permutation groups (Option C vs A).
- Task train_027: Overlooked exact constant factors $(n-1)! / (24^g g!)$ in explicit topological intersection number evaluations (Option E vs A).

- Task train_034: Failed to identify the precise base-change requirement in log Calabi--Yau degenerations (Option C vs E).
- Task train_015: Confused the exact Hölder continuity exponent form and constant dependency in quasi-periodic Schrödinger operators (Option A vs E).
- Task train_030: Missed the exact equivalence between coefficient sign positivity and strict proportionality constant constraints in newforms (Option B vs D).
- Task train_026: Confused denominators $1-Q_p$ versus $1-Q_{p-1}$ in quantum $K$-theory relations (Option D vs E).
- Task train_025: Missed explicit converse conditions in permutation group base size classifications (Option C vs A).

- Task train_006: Confused exact prefactor growth bounds and exponential moment formulations versus generic constants (Option E vs A).
- Task train_031: Confused existential minimal embedding dimension $N(p,q)$ with explicit low-dimensional constructions (Option A vs B).

- Task train_034: Failed to identify precise base-change requirements in log Calabi--Yau degenerations (Option C vs E).
- Task train_032: Confused apartment containment and Euclidean flat embedding closures in Euclidean buildings (Option C vs B).
- Task train_031: Confused general existential embedding dimensions $N(p,q)$ with specific sharp codimension bounds (Option A vs B).
