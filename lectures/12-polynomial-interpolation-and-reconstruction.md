# 12 - Polynomial Interpolation and Reconstruction

> Summary of lecture 12 of Applications of Discrete Models. Not official material.

## The task
We know exact pairs $(x_1,y_1),\dots,(x_k,y_k)$ produced by some unknown polynomial rule $y = f(x)$ and want $f$ back (or just one new value of it). Four questions guide the method: when is the answer unique, how do we compute it, how do we get a single value fast, and how do we check the result?

## Working in a prime field
Over $`\mathbb{F}_p = \{0,\dots,p-1\}`$ with $p$ prime, we add, subtract and multiply mod $p$, and every nonzero $a$ has an inverse.

> **Rule (division).** $b/a = b\cdot a^{-1}$ in $`\mathbb{F}_p`$; if the EEA gives $au + pv = 1$, then $a^{-1} \equiv u \pmod p$.

> **Example.** In $`\mathbb{F}_{17}`$: $17 = 5\cdot3 + 2$, $3 = 1\cdot2 + 1$, so $1 = 6\cdot 3 - 17$ and $3^{-1} = 6$. Then $7/3 = 7\cdot 6 = 42 \equiv 8$.

Interpolation divides by differences $x_i - x_j$; distinct coordinates make them nonzero, and a prime modulus makes them invertible.

> **Warning.** Over a composite modulus this breaks: $5 \ne 0$ mod 15 but has no inverse there, so a denominator of 5 is fatal.

## Polynomials and evaluation
We store coefficients lowest first: $a_0 + a_1x + \dots + a_dx^d \leftrightarrow [a_0, a_1, \dots, a_d]$.

> **Definition (degree).** For $f \ne 0$: the highest power of $x$ that carries a nonzero coefficient. The zero polynomial gets no finite degree.

> **Rule (Horner).** $`f(x) = a_0 + x(a_1 + x(a_2 + \dots + x\,a_d))`$ - evaluate from the inside out, one multiply and one add per coefficient.

> **Example.** $f = [5,4,2]$ over $`\mathbb{F}_{17}`$: $f(4) = 5 + 4(4 + 4\cdot 2) = 53 \equiv 2$.

> **Mistake.** Reading a constant-first list as highest-degree-first gives a different polynomial and wrong values.

## Uniqueness
> **Definition (interpolation problem).** Given $k$ points with distinct $x_i$, find $`f \in \mathbb{F}_p[x]`$ with $\deg f \le k - 1$ and $f(x_i) = y_i$ for all $i$.

> **Theorem.** Two polynomials of degree $\le k - 1$ that agree at $k$ distinct points are equal.

Why: their difference has degree $\le k-1$ but $k$ roots, which only the zero polynomial can have over a field. Without the degree bound there are infinitely many fits (add any multiple of $`\prod (x - x_i)`$).

## Lagrange interpolation
> **Formula (basis polynomials).** $L_i(x) = \prod_{j \ne i} \frac{x - x_j}{x_i - x_j}$, so $L_i(x_i) = 1$ and $L_i(x_j) = 0$ for $j \ne i$.

> **Theorem (Lagrange).** $f(x) = \sum_{i=1}^{k} y_i L_i(x)$ is the unique polynomial of degree $\le k-1$ through the points.

Each $L_i$ has degree $k-1$; at $x_j$ every term except the $j$-th vanishes, leaving $y_j$. Uniqueness does the rest.

> **Example.** Points $(1,11), (2,4), (4,2)$ in $`\mathbb{F}_{17}`$. Denominators: $(1-2)(1-4) = 3$, $(2-1)(2-4) = 15$, $(4-1)(4-2) = 6$, with inverses $6, 8, 3$.

So $L_1 = 6(x-2)(x-4)$, $L_2 = 8(x-1)(x-4)$, $L_3 = 3(x-1)(x-2)$, and $f = 11L_1 + 4L_2 + 2L_3$ expands to $5 + 4x + 2x^2$. Check: $f(1) = 11$, $f(2) = 21 \equiv 4$, $f(4) = 53 \equiv 2$.

## Evaluating at one target
If only $f(a)$ is needed, skip the expansion:

> **Formula.** $f(a) = \sum_i y_i \lambda_i(a)$ with weights $\lambda_i(a) = \prod_{j \ne i} \frac{a - x_j}{x_i - x_j}$.

> **Example.** Same points, $a = 0$: weights $14, 15, 6$, so $f(0) = 154 + 60 + 12 = 226 \equiv 5$, matching the constant term.

The weights depend only on the $x_i$, $a$ and $p$, so they can be reused for many data sets on the same coordinates. They always sum to 1 (interpolating the constant 1).

## Exact data and consistency checks
Assumptions: $p$ prime, $x_i$ distinct mod $p$, and the claimed degree is at most (number of points used) minus 1. Any $k$ distinct points fit *some* degree-$`(k-1)`$ polynomial, so an extra point is what tests a lower-degree claim.

> **Example.** $(1,10), (2,4), (3,2)$ give $g = 3 + 5x + 2x^2$ over $`\mathbb{F}_{17}`$. Then $g(4) = 55 \equiv 4$: the point $(4,4)$ fits the quadratic, $(4,5)$ does not.

## Implementation checklist
1. Keep coefficients constant-first and reduce all inputs mod $p$.
2. Reject a non-prime modulus and repeated $x$-coordinates (mod $p$) before any division.
3. Get inverses with the EEA.
4. Build the coefficients and strip leading zeros.
5. Re-evaluate every given point; offer direct evaluation at a target; compare with an independent tool if possible.

## In one minute
- Work in $`\mathbb{F}_p`$, $p$ prime, so every nonzero difference has an inverse (via EEA).
- $k$ points with distinct $x$ determine exactly one polynomial of degree $\le k-1$.
- Lagrange basis $L_i$ is 1 at $x_i$ and 0 at the other nodes; $f = \sum y_i L_i$.
- For a single value use the weights $\lambda_i(a)$; no expansion needed.
- Horner evaluates in $d$ multiply-add steps.
- An extra sample checks whether the data really follow a lower-degree model.
- Always verify by re-evaluating at all given points.
