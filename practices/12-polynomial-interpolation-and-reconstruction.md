# 12 - Polynomial Interpolation and Reconstruction

> Summary of exercise sheet 12 of Applications of Discrete Models. Not official material.

This class turns interpolation into code over a prime field $`\mathbb{F}_p`$: evaluate a polynomial, interpolate a single value, rebuild all coefficients, and flag samples that do not fit. The running example is over $`\mathbb{F}_{11}`$ with the samples $(1,6), (2,0), (3,7)$.

## Prime-field helpers
Division by $d \ne 0$ means multiplying by $d^{-1}$, found with the EEA ($du + pv = 1 \Rightarrow d^{-1} = u \bmod p$). The helpers reject a non-prime modulus and repeated $x$-coordinates.

> **Example.** In $`\mathbb{F}_{11}`$: $2^{-1} = 6$ since $2\cdot6 = 12 \equiv 1$. Over a composite modulus, e.g. 15, the element 5 has no inverse, so interpolation can break.

## Evaluation
**Asked:** `evaluate_polynomial(coefficients, x, p)` with constant-first coefficients, Horner's arrangement, empty input rejected, result in $0..p-1$.

> **Method (Horner).** Start with the last coefficient; for each earlier one: value $\leftarrow$ $\text{value}\cdot x$ + coefficient, reduced mod $p$.

> **Example.** $[3, 2, 1] = 3 + 2x + x^2$ at $x = 4$ in $`\mathbb{F}_{11}`$: $1 \to 6 \to 27 \equiv 5$.

> **Mistake.** Reading the list highest-degree first gives $3x^2 + 2x + 1$, a different polynomial with different values.

## Value at one target
**Asked:** `lagrange_weights(points, target, p)` (weights in point order) and `lagrange_value(points, target, p)` $= \sum y_i \lambda_i$.

> **Formula.** $\lambda_i(a) = \prod_{j \ne i} (a - x_j)\cdot\left(\prod_{j \ne i}(x_i - x_j)\right)^{-1}$ and $f(a) = \sum_i y_i\lambda_i(a)$.

> **Example.** Target 0: $\lambda_1 = \frac{(-2)(-3)}{(-1)(-2)} = 3$, $\lambda_2 = \frac{(-1)(-3)}{(1)(-1)} = -3 \equiv 8$, $\lambda_3 = \frac{(-1)(-2)}{(2)(1)} = 1$. Sum $12 \equiv 1$ (sanity check). $f(0) = 6\cdot3 + 0 + 7\cdot1 = 25 \equiv 3$.

The weights depend only on the $x_i$, the target and $p$, so they can be reused for other $y$-data; at a sample coordinate they are a unit vector.

## Reconstruct all coefficients
**Asked:** `interpolate_coefficients(points, p)` returning the constant-first list of the unique polynomial of degree $\le k - 1$.

> **Method.** For each $i$: multiply out $\prod_{j \ne i}(x - x_j)$ as a coefficient list, scale it by $y_i$ times the inverse of $\prod_{j \ne i}(x_i - x_j)$, and add everything mod $p$. Strip leading zeros, then re-evaluate at every sample.

> **Example.** $L_1 = 6(x-2)(x-3) = 6x^2 + 3x + 3$, $L_3 = 6(x-1)(x-2) = 6x^2 + 4x + 1$ (both mod 11), $L_2$ is multiplied by $y_2 = 0$. Then $6L_1 + 7L_3 = 78x^2 + 46x + 25 \equiv x^2 + 2x + 3$, i.e. $[3, 2, 1]$. Check: $f(1) = 6$, $f(2) = 11 \equiv 0$, $f(3) = 18 \equiv 7$.

> **Theorem (why it is the answer).** Two polynomials of degree $\le k-1$ agreeing at $k$ distinct points are equal (their difference would have too many roots).

## Consistency check
**Asked:** `reconstruction_report(model_points, check_points, p)` returning the coefficients and a list of mismatches `(x, supplied_y, predicted_y)`, all reduced mod $p$.

> **Method.** Interpolate from the model points only, evaluate at each check point and record every disagreement.

> **Example.** With the model above, $f(4) = 27 \equiv 5$. A check point $(4, 5)$ fits; $(4, 6)$ is reported as $(4, 6, 5)$.

Any $k$ points fit some polynomial of degree $\le k-1$, so only extra points can expose data that do not follow a lower-degree rule.

## Final checklist
A complete report names the prime, the coefficient order (constant first), the degree bound, the reconstructed coefficients or target value, the check of every sample, and any mismatching extra samples. The method is exact interpolation; it is not a best-fit for noisy measurements. SageMath's `lagrange_polynomial` over `GF(p)` can confirm the result.

## Methods
- Inverses in $`\mathbb{F}_p`$ via the EEA; reject composite moduli and repeated $x$.
- Horner evaluation with constant-first coefficients, reducing mod $p$.
- Lagrange weights $\lambda_i(a)$ for a single value; weights sum to 1.
- Full reconstruction by summing scaled basis polynomials $y_i L_i$.
- Verify by re-evaluating; extra samples detect inconsistency.
