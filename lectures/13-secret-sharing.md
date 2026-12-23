# 13 - Secret Sharing

> Summary of lecture 13 of Applications of Discrete Models. Not official material.

## The policy we want
Say a recovery code should be recoverable by any 3 out of 5 people, while any 2 together learn nothing. Giving everyone a full copy fails the privacy side; cutting the code into pieces leaks parts and needs every piece. A threshold scheme does both.

> **Definition ($(k,n)$ threshold scheme).** Each of $n$ holders gets one share. *Correctness:* any $k$ genuine shares from the same sharing determine the secret. *Privacy:* for any fixed group of fewer than $k$ holders, the distribution of their shares is the same whatever the secret is.

So up to $n - k$ holders may be missing, and groups of up to $k - 1$ learn nothing. Raising $k$ (for fixed $n$) protects against bigger coalitions but tolerates fewer absences. The construction below (Shamir's scheme) rests on last week's result: $k$ points with distinct $x$ fix one polynomial of degree $\le k - 1$.

## Field and identifiers
Work in $`\mathbb{F}_p`$, $p$ prime, with $1 \le k \le n < p$ and the secret $`s \in \mathbb{F}_p`$.

- Choose $p$ larger than every allowed secret; reducing a big secret mod $p$ loses information (0 and 17 coincide in $`\mathbb{F}_{17}`$).
- Holder $i$ gets a public identifier $x_i$: distinct, nonzero field elements, usually $x_i = i$. Distinct means distinct *mod p* (2 and 19 clash mod 17).
- Share values may coincide; only identifiers must differ.

> **Rule (inverse).** For $d \ne 0$ in $`\mathbb{F}_p`$, the EEA gives $du + pv = 1$, so $d^{-1} = u \bmod p$. Example: $3^{-1} = 6$ in $`\mathbb{F}_{17}`$.

Over a composite modulus a nonzero denominator may have no inverse ($5$ mod 15), which is why the field matters.

## Dealing the shares
> **Rule (share generation).** Set $a_0 = s$, draw $a_1,\dots,a_{k-1}$ independently and uniformly from $`\mathbb{F}_p`$, let $f(x) = s + \sum_{j=1}^{k-1} a_j x^j$, and give holder $i$ the pair $(x_i, f(x_i))$.

For a fixed secret there are $p^{k-1}$ coefficient lists, each with probability $p^{-(k-1)}$, independent of $s$.

- Identifier 0 is forbidden: $f(0) = s$ would hand out the secret.
- Zero is fine as a share value or as a coefficient, including the top one, so $\deg f$ may be below $k - 1$. Forcing $a_{k-1} \ne 0$ breaks privacy (see below).
- Evaluate with Horner: start $v = 0$, go through $a_{k-1}, \dots, a_0$ doing $v \leftarrow (xv + a) \bmod p$.

> **Example.** $p = 17$, $k = 3$, $n = 5$, $s = 5$, sampled $a_1 = 4$, $a_2 = 2$: $f = 5 + 4x + 2x^2$. Horner at 4: $0 \to 2 \to 12 \to 53 \equiv 2$. Shares for $x = 1..5$: $11, 4, 1, 2, 7$.

## Recovery
Any $k$ shares give $f$ by Lagrange interpolation; only $f(0)$ is needed:

> **Formula.** $s = f(0) = \sum_{i \in I} y_i \lambda_i$, with $\lambda_i = \prod_{j \in I, j \ne i} \frac{-x_j}{x_i - x_j} = \prod_{j \ne i} \frac{x_j}{x_j - x_i}$.

> **Example.** Shares at $1, 2, 4$ from above: weights at 0 are $14, 15, 6$; $11\cdot14 + 4\cdot15 + 2\cdot6 = 226 \equiv 5 = s$.

## Why fewer than $k$ shares reveal nothing
> **Theorem (perfect privacy).** For any set $J$ of $r < k$ holders, any candidate secret $t$ and any observed values $v$: $\Pr(V_J = v \mid S = t) = p^{-r}$.

Proof by counting: fixing $f(0) = t$ and the $r$ observed values pins $r + 1$ points. Pick $k - 1 - r$ further identifiers and assign them arbitrary values; each assignment gives exactly one polynomial of degree $\le k-1$ and vice versa. That is $p^{k-1-r}$ compatible lists out of $p^{k-1}$ equally likely ones, so the probability is $p^{-r}$ regardless of $t$. By total probability $\Pr(V_J = v) = p^{-r}$ too, and Bayes gives posterior = prior.

> **Warning.** "Several secrets remain possible" is not enough for privacy; each candidate must make the observation *equally likely*. Perfect privacy keeps the prior unchanged - it does not make the secret uniform.

> **Example.** $`\mathbb{F}_7`$, $k = 3$, shares $(1,2), (2,5)$. For each $t$ there is exactly one $(a,b)$: $b = 4(1+t)$, $a = 5 + 2t$; so every $t$ has likelihood $1/49$. For $t = 6$ we get $b = 0$, so banning $b = 0$ would rule out $t = 6$.

> **Pitfall.** Over the integers this fails: from $g(1) = 18$, $g(3) = 36$ one finds $s = 9 + 3b$, so $s$ must be a multiple of 3. Integers also admit no uniform distribution.

## Validation and extra shares
Before working: $p$ prime, $1 \le k \le n < p$, $0 \le s < p$, each pair has $1 \le x_i < p$ and $0 \le y_i < p$, no repeated identifiers, at least $k$ pairs (and identifiers from the issued list, if known). Check all pairs, including extra ones. These checks test form only, not that shares are genuine.

With more than $k$ shares, interpolate a reference set of $k$ and predict the others. A mismatch proves the set is not on one degree-$`(k-1)`$ polynomial, but does not say which share is wrong; agreement shows consistency, not authenticity. With exactly $k$ shares a changed value is undetectable.

> **Example.** Replace share $(4,2)$ by $(4,3)$. Using $`\{1,2,4\}`$, the secret shifts by $1\cdot 6$ to $11$. Using $`\{1,2,3\}`$ as reference, the prediction at 4 is 2, not 3: inconsistency detected.

Out of scope of the math: authenticating dealer and shares, secure delivery and storage, who may see the recovered secret.

## In one minute
- $(k,n)$ scheme: any $k$ shares recover, any $k-1$ learn nothing; tolerates $n-k$ absences.
- Secret = constant term of a random polynomial of degree $\le k-1$ over $`\mathbb{F}_p`$; shares are its values at distinct nonzero $x_i$.
- Recovery: Lagrange weights at 0, $s = \sum y_i\lambda_i$.
- Privacy proof: count $p^{k-1-r}$ compatible polynomials, likelihood $p^{-r}$ for every candidate.
- Coefficients (even the top one) must be uniform including 0; identifier 0 is never used.
- Finite field is essential: integers leak (e.g. divisibility) and have no uniform sampling.
- Extra shares check consistency, not authenticity; $k$ shares alone cannot reveal tampering.
