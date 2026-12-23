# 03 - GCD, Bezout Coefficients and the Extended Euclidean Algorithm

> Summary of lecture 03 of Applications of Discrete Models. Not official material.

## Why the gcd matters
If a system can only add $a$ units or take away $b$ units, every reachable net change looks like $ax + by$ with $x, y \in \mathbb{Z}$. The set of these values is exactly the set of multiples of $\gcd(a,b)$. Example: with steps 50 and 22, every multiple of 2 is reachable, since $2 = 4\cdot 50 - 9\cdot 22$. The pair $(4,-9)$ is a certificate anyone can check by multiplying out.

## GCD and LCM
> **Definition (gcd).** $d = \gcd(a,b) \ge 0$ divides both $a$ and $b$, and every common divisor of $a,b$ divides $d$.

> **Definition (lcm).** $m = \mathrm{lcm}(a,b) \ge 0$ is a multiple of both $a$ and $b$, and divides every common multiple.

"Greatest" is meant in the divisibility sense; for positive numbers it coincides with the largest common divisor. Example: the common divisors of 12 and 20 are 1, 2, 4, so $\gcd = 4$ and $\mathrm{lcm} = 60$.

> **Rule (signs and zero).** $\gcd(a,b) = \gcd(|a|,|b|)$, $\gcd(a,0) = |a|$, $\gcd(0,0) = 0$, $\mathrm{lcm}(a,0) = 0$.

> **Property.** $\gcd(a,b) = \gcd(a - qb, b)$ for every integer $q$, and $\gcd(a,b)\cdot\mathrm{lcm}(a,b) = |ab|$.

Why the first one holds: anything dividing $a$ and $b$ divides $a - qb$, and anything dividing $a - qb$ and $b$ divides $a$ again. So both pairs share the same common divisors.

## Coprimality
> **Definition.** $a,b$ are coprime if $\gcd(a,b) = 1$. A list is coprime together if the gcd of all entries is 1, and pairwise coprime if every pair has gcd 1.

Neighbours $n, n+1$ are always coprime: a common divisor would divide their difference 1. For several numbers use $\gcd(a_1,\dots,a_n) = \gcd(a_1, \gcd(a_2,\dots,a_n))$.

> **Example.** $8, 10, 15$: the gcd of all three is 1, but $\gcd(8,10)=2$, so they are not pairwise coprime.

## From prime factorizations
Write both numbers over the same primes, $a = \prod p_i^{\alpha_i}$, $b = \prod p_i^{\beta_i}$.

> **Formula.** $\gcd(a,b) = \prod p_i^{\min(\alpha_i,\beta_i)}$, $\mathrm{lcm}(a,b) = \prod p_i^{\max(\alpha_i,\beta_i)}$.

> **Example.** $200 = 2^3 5^2$, $120 = 2^3 \cdot 3 \cdot 5$, so $\gcd = 2^3\cdot 5 = 40$ and $\mathrm{lcm} = 2^3\cdot 3\cdot 5^2 = 600$.

Only useful when factorizations are already known: factoring large numbers is far harder than computing a gcd.

## The Euclidean algorithm
**Subtraction form:** keep replacing the larger value by larger minus smaller. Correct, but slow if one number is much bigger.

**Remainder form:** do all those subtractions at once with division, $a = qb + r$.

> **Rule.** If $a = qb + r$ then $\gcd(a,b) = \gcd(b,r)$. Stop at $(d,0)$; then $d$ is the gcd.

> **Example.** $\gcd(700,300)$: $700 = 2\cdot 300 + 100$, $300 = 3\cdot 100 + 0$, so the gcd is 100.

It terminates because the second entry is a non-negative integer that strictly shrinks. The number of steps is $O(\log \min(|a|,|b|))$; consecutive Fibonacci numbers are close to the worst case (quotients are mostly 1).

> **Formula (lcm without factoring).** $`\mathrm{lcm}(a,b) = \left|\frac{a}{\gcd(a,b)}\, b\right|`$ - divide first to avoid overflow with fixed-width integers.

## Bezout's identity
> **Theorem (Bezout).** For all integers $a,b$ there are integers $x,y$ with $ax + by = \gcd(a,b)$.

The coefficients are not unique. The triple $(d, x, y)$ serves as a certificate: check $ax + by = d$ and that $d$ divides both inputs.

## Extended Euclidean algorithm (EEA)
Each row stores a remainder $r_i$ plus coefficients with the invariant $r_i = a x_i + b y_i$.

> **Rule (EEA update).** Start with $(a,1,0)$ and $(b,0,1)$. With $q = \lfloor r_i / r_{i+1} \rfloor$, the next row is $(r_i - q r_{i+1},\ x_i - q x_{i+1},\ y_i - q y_{i+1})$.

Since a new row is an old row minus $q$ times another valid row, the invariant is kept automatically. The last nonzero remainder is the gcd and its row holds the Bezout coefficients.

> **Example (50, 22).** Rows $(r,x,y)$: $(50,1,0)$, $(22,0,1)$, $(6,1,-2)$, $(4,-3,7)$, $(2,4,-9)$, $(0,-11,25)$. So $2 = 4\cdot 50 - 9\cdot 22$.

## Linear Diophantine equations
> **Theorem.** $ax + by = c$ has integer solutions iff $\gcd(a,b) \mid c$.

Proof idea: $d$ divides the left side, so it must divide $c$; conversely scale the Bezout identity by $c/d$.

> **Formula (all solutions).** With $d = a x_g + b y_g$ from the EEA: $x_0 = x_g \frac{c}{d}$, $y_0 = y_g \frac{c}{d}$, and in general $x = x_0 + k\frac{b}{d}$, $y = y_0 - k\frac{a}{d}$, $k \in \mathbb{Z}$.

> **Example.** $200x + 120y = 4000$: $40 = -1\cdot 200 + 2\cdot 120$, times 100 gives $(-100, 200)$; general solution $x = -100 + 3k$, $y = 200 - 5k$; $k = 34$ gives $(2, 30)$.

For non-negative solutions, solve $x \ge 0$ and $y \ge 0$ for $k$: $\lceil -x_0 d / b \rceil \le k \le \lfloor y_0 d / a \rfloor$. Only finitely many $k$ remain. Example: $7x + 12y = 100$ with $x,y \ge 0$ has the single solution $(4,6)$.

## Outlook: modular inverses
If $\gcd(a,m) = 1$, Bezout gives $ax + my = 1$, i.e. $ax \equiv 1 \pmod m$. So the EEA computes inverses modulo $m$, a key step in RSA.

> **Mistake.** Forgetting that the general solution steps by $b/d$ and $a/d$, not by $b$ and $a$; and forgetting to check $d \mid c$ before solving.

## In one minute
- $\gcd$ and $\mathrm{lcm}$ are defined via divisibility; $\gcd \cdot \mathrm{lcm} = |ab|$.
- $\gcd(a,b) = \gcd(b, a \bmod b)$ is the engine of the Euclidean algorithm, $O(\log)$ steps.
- Factorization gives gcd/lcm via min/max exponents, but only if factors are known.
- Bezout: $ax + by = \gcd(a,b)$ always has an integer solution; the EEA finds it.
- EEA invariant $r_i = a x_i + b y_i$ is preserved by the row update.
- $ax + by = c$ is solvable iff $\gcd(a,b) \mid c$; solutions differ by multiples of $(b/d, -a/d)$.
- Coprime $a, m$ give an inverse of $a$ modulo $m$ through Bezout.
