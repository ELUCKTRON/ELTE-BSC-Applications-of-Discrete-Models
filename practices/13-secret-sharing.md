# 13 - Secret Sharing

> Summary of exercise sheet 13 of Applications of Discrete Models. Not official material.

This class implements a $(k,n)$ threshold scheme over $`\mathbb{F}_p`$ - share generation, recovery by Lagrange interpolation at 0, a consistency check for extra shares and an exact privacy count - and answers the main questions about the scheme with these tools. Running example: $p = 13$, $k = 2$, $n = 4$, secret $s = 7$.

## Parameters and validation
Before anything else: $p$ prime, $1 \le k \le n < p$, $0 \le s < p$. Identifiers are distinct, nonzero mod $p$ (normally $1..n$); share values may be anything in $0..p-1$, including 0. Received pairs are checked the same way (range, no repeated identifier, at least $k$ of them).

> **Example (written questions).** $(p,k,n) = (7,3,7)$ is invalid since $n < p$ fails; identifier 0 is forbidden ($f(0) = s$); identifiers 2 and 15 clash modulo 13.

To choose $k$: tolerate $n - k$ missing holders and keep groups of up to $k - 1$ blind; e.g. 6 holders, 2 may be absent, any 3 must learn nothing: $k = 4$ is the only choice.

## Exercise 1: generate shares
**Asked:** `make_shares(secret, k, n, p)`: validate, draw $k-1$ coefficients with separate `secrets.randbelow(p)` calls, and return $(x, f(x))$ for $x = 1..n$ in order.

> **Method.** Coefficients $[s, a_1, \dots, a_{k-1}]$ with each $a_j$ uniform in $0..p-1$ (zero allowed, so degree is *at most* $k-1$); evaluate by Horner mod $p$ at each identifier.

> **Example.** Draw $a_1 = 5$: $f = 7 + 5x$ over $`\mathbb{F}_{13}`$. Shares $(1,12)$, $(2, 17 \equiv 4)$, $(3, 22 \equiv 9)$, $(4, 27 \equiv 1)$.

## Exercise 2: recover the secret
**Asked:** `interpolate_at(points, target, p)` using modular inverses, and `recover_secret(shares, k, p)` that validates all pairs, takes the first $k$ and evaluates at 0.

> **Formula.** $s = \sum_i y_i w_i$ with $w_i = \prod_{j \ne i} \frac{0 - x_j}{x_i - x_j}$; the weights depend only on the identifiers and sum to 1.

> **Example.** From $(2,4)$ and $(4,1)$: $w_2 = \frac{-4}{-2} = 2$, $w_4 = \frac{-2}{2} = -1 \equiv 12$; $s = 4\cdot2 + 1\cdot12 = 20 \equiv 7$. Any other pair of genuine shares gives 7 as well.

## Exercise 3: check extra shares
**Asked:** `inconsistent_shares(shares, k, p)`: validate, take the first $k$ as reference, predict every extra share with `interpolate_at` at its identifier, and return the extras that disagree (in order).

> **Example.** Reference $(2,4), (4,1)$; at target 1 the weights are $\frac{1-4}{2-4} = 3\cdot2^{-1} = 8$ and $\frac{1-2}{4-2} = -2^{-1} = 6$, so the prediction is $32 + 6 = 38 \equiv 12$. A received $(1,12)$ fits; $(1,11)$ would be returned.

> **Warning.** A mismatch only says the points are not on one polynomial of degree $\le k-1$, not which share is wrong. With exactly $k$ shares nothing can be checked: changing $(4,1)$ to $(4,2)$ silently gives $8 + 24 = 32 \equiv 6$ instead of 7. Nothing here authenticates dealer or shares.

## Exercise 4: privacy by exact counting
**Asked:** for $p = 7$, $k = 3$ and each candidate secret, enumerate all 49 coefficient pairs $(a, b)$, evaluate $[s, a, b]$ at 1 and 2, and return a `Counter` of the observed pairs $(f(1), f(2))$; interpret the count for one observation and what happens if $b \ne 0$ is required.

> **Method.** Two values plus the secret fix all three coefficients, so for every candidate each observation pair occurs exactly once: the histogram is flat and identical for all secrets.

> **Theorem (privacy).** With $r < k$ observed shares, $p^{k-1-r}$ of the $p^{k-1}$ equally likely polynomials fit any candidate secret, so the likelihood is $p^{-r}$ for every candidate and the posterior equals the prior.

> **Example.** Written case $(p,k,n) = (11,4,6)$ with two observed shares: $11^{1}$ fitting coefficient lists out of $11^3$, likelihood $1/121$; a candidate with prior $1/5$ keeps posterior $1/5$.

> **Pitfall.** Forcing $b \ne 0$ removes the polynomial that matches one candidate secret, which then gets count 0 - the observation would rule it out and privacy breaks.

## Written questions in short
Compare $k = 1$ (no privacy, tolerates $n-1$ absences) with $k = n$ (any $n-1$ blind, no absence tolerated); generate and recover shares by hand mod 11; recover from two different share sets and see they agree; for $k = 2$, one share alone is consistent with a line through $(0,t)$ for every $t$; a larger recovery over $`\mathbb{F}_{89}`$ uses only the weights at 0. SageMath's `GF(p)` polynomial ring can confirm the results.

## Methods
- Validate $p$ prime, $1 \le k \le n < p$, identifiers distinct and nonzero.
- Shares: random polynomial with constant term $s$, coefficients uniform including 0, evaluated by Horner.
- Recovery: Lagrange weights at 0, $s = \sum y_i w_i$.
- Consistency: interpolate $k$ reference shares, predict the extras, report mismatches.
- Privacy: count compatible polynomials ($p^{k-1-r}$), likelihood $p^{-r}$, Bayes.
